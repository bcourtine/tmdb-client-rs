#!/usr/bin/env bash
# Regenerate the Rust client from the official TMDB OpenAPI specifications (API v3 and v4).
#
#   openapi/generate.sh           # regenerate from openapi/tmdb-official*.json
#   openapi/generate.sh --update  # first download the latest official specs
#   nix run .#generate            # same, with the tools pinned by flake.nix
#
# Pipeline, for each API version:
#   tmdb-official[-v4].json --(patch_spec.py)--> tmdb-patched[-v4].json --(openapi-generator)--> src/
#
# Generated (do not edit by hand):
#   v3: src/models, src/apis, src/async_apis, docs/*.md, tests/endpoints_{blocking,async}.rs
#   v4: src/v4/models, src/v4/apis, src/v4/async_apis, docs/v4/, tests/endpoints_v4_{blocking,async}.rs
#   README.md sections between the GENERATED DOCUMENTATION markers.
# Hand written: src/lib.rs, src/v4/mod.rs, src/files, other tests/, examples/.
set -euo pipefail

GENERATOR_VERSION="7.28.0"
SPEC_URL_V3="https://developer.themoviedb.org/openapi/tmdb-api.json"
SPEC_URL_V4="https://developer.themoviedb.org/v4/openapi/tmdb-api.json"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OPENAPI="$ROOT/openapi"
# The Nix flake provides the jar (OPENAPI_GENERATOR_JAR); otherwise it is downloaded into openapi/.generator/.
JAR="${OPENAPI_GENERATOR_JAR:-$OPENAPI/.generator/openapi-generator-cli-$GENERATOR_VERSION.jar}"
if [[ "$(basename "$JAR")" != *"openapi-generator-cli-$GENERATOR_VERSION.jar" ]]; then
    echo "$JAR is not openapi-generator $GENERATOR_VERSION (update flake.nix or GENERATOR_VERSION)" >&2
    exit 1
fi
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

if [[ "${1:-}" == "--update" ]]; then
    echo "Downloading $SPEC_URL_V3"
    curl -sSfL -o "$OPENAPI/tmdb-official.json" "$SPEC_URL_V3"
    echo "Downloading $SPEC_URL_V4"
    curl -sSfL -o "$OPENAPI/tmdb-official-v4.json" "$SPEC_URL_V4"
fi

if [[ ! -f "$JAR" ]]; then
    echo "Downloading openapi-generator $GENERATOR_VERSION"
    mkdir -p "$(dirname "$JAR")"
    curl -sSfL -o "$JAR" \
        "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/$GENERATOR_VERSION/openapi-generator-cli-$GENERATOR_VERSION.jar"
fi

PACKAGE_VERSION="$(sed -n 's/^version = "\(.*\)"/\1/p' "$ROOT/Cargo.toml" | head -1)"

run_generator() { # <patched spec> <output dir> <supportAsync>
    java -jar "$JAR" generate --skip-validate-spec \
        -i "$1" -g rust -o "$2" \
        --package-name tmdb_client \
        --name-mappings "watch/providers=watch_providers" \
        --http-user-agent "tmdb_client-rs/$PACKAGE_VERSION" \
        --additional-properties "supportAsync=$3,packageVersion=$PACKAGE_VERSION,useSingleRequestParameter=true,avoidBoxedModels=true,useSerdePathToError=true,hideGenerationTimestamp=true" \
        > "$2.log" 2>&1 || { cat "$2.log"; exit 1; }
}

# Generated code refers to `crate::apis` and `crate::models`: move them to their real module.
relocate() { # <dir> <module prefix, e.g. "" or "v4::"> <apis module name>
    find "$1" -name '*.rs' -exec perl -pi -e \
        "s/crate::\\{apis::/crate::$2\\{$3::/g; s/crate::apis\\b/crate::$2$3/g; s/crate::models\\b/crate::$2models/g" {} \;
}

# Generate one API version.
#   <version> <official spec> <patched spec> <src dir> <module prefix> <docs dir> <README marker> <tests prefix>
generate_api() {
    local version="$1" official="$2" patched="$3" src="$4" prefix="$5" docs="$6" marker="$7" tests="$8"
    local patch_args=()
    [[ "$version" == "4" ]] && patch_args=(--v4)

    python3 -I "$OPENAPI/patch_spec.py" ${patch_args[@]+"${patch_args[@]}"} "$official" "$patched"

    run_generator "$patched" "$TMP/v$version-blocking" false
    run_generator "$patched" "$TMP/v$version-async" true

    rm -rf "$src/models" "$src/apis" "$src/async_apis"
    mkdir -p "$src"
    cp -R "$TMP/v$version-blocking/src/models" "$src/models"
    cp -R "$TMP/v$version-blocking/src/apis" "$src/apis"
    cp -R "$TMP/v$version-async/src/apis" "$src/async_apis"
    relocate "$src/models" "$prefix" apis
    relocate "$src/apis" "$prefix" apis
    relocate "$src/async_apis" "$prefix" async_apis

    # Markdown documentation (v3 docs are at the root of docs/, next to the v4/ directory).
    if [[ "$version" == "4" ]]; then
        rm -rf "$docs"
        cp -R "$TMP/v$version-blocking/docs" "$docs"
        find "$docs" -name '*.md' -exec perl -pi -e 's#\(\.\./README\.md#(../../README.md#g' {} \;
    else
        find "$docs" -maxdepth 1 -name '*.md' -delete
        cp "$TMP/v$version-blocking/docs/"*.md "$docs/"
    fi

    # Endpoint and model tables of the generated README are copied into ours, between markers.
    python3 -I - "$TMP/v$version-blocking/README.md" "$ROOT/README.md" "$marker" "${docs#"$ROOT/"}" <<'PYTHON'
import re, sys
generated, readme, marker, docs = open(sys.argv[1]).read(), open(sys.argv[2]).read(), sys.argv[3], sys.argv[4]
tables = re.search(r"(## Documentation for API Endpoints.*?)(?=\n## Author)", generated, re.S).group(1)
tables = tables.replace("## Documentation", "#### Documentation").replace("(docs/", f"({docs}/").strip()
begin, end = f"<!-- BEGIN {marker} -->", f"<!-- END {marker} -->"
if begin not in readme:
    raise SystemExit(f"README.md: missing {begin} marker")
readme = re.sub(re.escape(begin) + ".*?" + re.escape(end), lambda _: f"{begin}\n{tables}\n\n{end}", readme, flags=re.S)
open(sys.argv[2], "w").write(readme)
PYTHON

    # Parameter structs get a `Default` implementation: `MovieDetailsParams { movie_id: 550, ..Default::default() }`.
    find "$src/apis" "$src/async_apis" -name '*_api.rs' -exec \
        perl -0pi -e 's/#\[derive\(Clone, Debug\)\]\npub struct (\w+Params) /#[derive(Clone, Debug, Default)]\npub struct $1 /g' {} \;

    # Integration tests calling every public endpoint.
    python3 -I "$OPENAPI/gen_endpoint_tests.py" "$patched" \
        "$ROOT/tests/${tests}_blocking.rs" "$ROOT/tests/${tests}_async.rs" "$prefix"
    rustfmt --edition 2021 "$ROOT/tests/${tests}_blocking.rs" "$ROOT/tests/${tests}_async.rs"

    echo "API v$version: $(ls "$src/models" | wc -l | tr -d ' ') model files, $(ls "$src/apis" | wc -l | tr -d ' ') API files."
}

mkdir -p "$ROOT/docs"
generate_api 3 "$OPENAPI/tmdb-official.json" "$OPENAPI/tmdb-patched.json" \
    "$ROOT/src" "" "$ROOT/docs" "GENERATED DOCUMENTATION" endpoints
generate_api 4 "$OPENAPI/tmdb-official-v4.json" "$OPENAPI/tmdb-patched-v4.json" \
    "$ROOT/src/v4" "v4::" "$ROOT/docs/v4" "GENERATED DOCUMENTATION V4" endpoints_v4

rustfmt --edition 2021 "$ROOT/src/lib.rs"
