#!/usr/bin/env bash
# Regenerate the Rust client from the official TMDB OpenAPI specification.
#
#   openapi/generate.sh           # regenerate from openapi/tmdb-official.json
#   openapi/generate.sh --update  # first download the latest official spec
#
# Pipeline: tmdb-official.json --(patch_spec.py)--> tmdb-patched.json --(openapi-generator)--> src/
#
# Generated (do not edit by hand): src/models, src/apis, src/async_apis, docs/.
# Generated tests: tests/endpoints_blocking.rs, tests/endpoints_async.rs.
# Hand written: src/lib.rs, src/files, other tests/, examples/.
set -euo pipefail

GENERATOR_VERSION="7.28.0"
SPEC_URL="https://developer.themoviedb.org/openapi/tmdb-api.json"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OPENAPI="$ROOT/openapi"
JAR="$OPENAPI/.generator/openapi-generator-cli-$GENERATOR_VERSION.jar"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

if [[ "${1:-}" == "--update" ]]; then
    echo "Downloading $SPEC_URL"
    curl -sSfL -o "$OPENAPI/tmdb-official.json" "$SPEC_URL"
fi

if [[ ! -f "$JAR" ]]; then
    echo "Downloading openapi-generator $GENERATOR_VERSION"
    mkdir -p "$(dirname "$JAR")"
    curl -sSfL -o "$JAR" \
        "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/$GENERATOR_VERSION/openapi-generator-cli-$GENERATOR_VERSION.jar"
fi

python3 -I "$OPENAPI/patch_spec.py" "$OPENAPI/tmdb-official.json" "$OPENAPI/tmdb-patched.json"

PACKAGE_VERSION="$(sed -n 's/^version = "\(.*\)"/\1/p' "$ROOT/Cargo.toml" | head -1)"

generate() { # <output dir> <supportAsync>
    java -jar "$JAR" generate --skip-validate-spec \
        -i "$OPENAPI/tmdb-patched.json" -g rust -o "$1" \
        --package-name tmdb_client \
        --name-mappings "watch/providers=watch_providers" \
        --http-user-agent "tmdb_client-rs/$PACKAGE_VERSION" \
        --additional-properties "supportAsync=$2,packageVersion=$PACKAGE_VERSION,useSingleRequestParameter=true,avoidBoxedModels=true,useSerdePathToError=true,hideGenerationTimestamp=true" \
        > "$1.log" 2>&1 || { cat "$1.log"; exit 1; }
}

generate "$TMP/blocking" false
generate "$TMP/async" true

rm -rf "$ROOT/src/models" "$ROOT/src/apis" "$ROOT/src/async_apis" "$ROOT/docs"
cp -R "$TMP/blocking/src/models" "$ROOT/src/models"
cp -R "$TMP/blocking/src/apis" "$ROOT/src/apis"
cp -R "$TMP/async/src/apis" "$ROOT/src/async_apis"
cp -R "$TMP/blocking/docs" "$ROOT/docs"

# Both API trees are generated as `crate::apis`: the async one lives in `crate::async_apis`.
find "$ROOT/src/async_apis" -name '*.rs' -exec sed -i.bak -e 's/crate::apis/crate::async_apis/g' -e 's/crate::{apis::/crate::{async_apis::/g' {} \;
find "$ROOT/src/async_apis" -name '*.bak' -delete


# Endpoint and model tables of the generated README are copied into ours, between markers.
python3 -I - "$TMP/blocking/README.md" "$ROOT/README.md" <<'PYTHON'
import re, sys
generated, readme = open(sys.argv[1]).read(), open(sys.argv[2]).read()
tables = re.search(r"(## Documentation for API Endpoints.*?)(?=\n## Author)", generated, re.S).group(1)
tables = tables.replace("## Documentation", "### Documentation").strip()
begin, end = "<!-- BEGIN GENERATED DOCUMENTATION -->", "<!-- END GENERATED DOCUMENTATION -->"
readme = re.sub(re.escape(begin) + ".*?" + re.escape(end), lambda _: f"{begin}\n{tables}\n\n{end}", readme, flags=re.S)
open(sys.argv[2], "w").write(readme)
PYTHON

# Parameter structs get a `Default` implementation: `MovieDetailsParams { movie_id: 550, ..Default::default() }`.
find "$ROOT/src/apis" "$ROOT/src/async_apis" -name '*_api.rs' -exec \
    perl -0pi -e 's/#\[derive\(Clone, Debug\)\]\npub struct (\w+Params) /#[derive(Clone, Debug, Default)]\npub struct $1 /g' {} \;

# Integration tests calling every public endpoint.
python3 -I "$OPENAPI/gen_endpoint_tests.py" "$OPENAPI/tmdb-patched.json" \
    "$ROOT/tests/endpoints_blocking.rs" "$ROOT/tests/endpoints_async.rs"

rustfmt --edition 2021 "$ROOT/src/lib.rs" "$ROOT/tests/endpoints_blocking.rs" "$ROOT/tests/endpoints_async.rs"

echo "Generated $(ls "$ROOT/src/models" | wc -l | tr -d ' ') model files and $(ls "$ROOT/src/apis" | wc -l | tr -d ' ') API files."
