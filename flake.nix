{
  description = "tmdb_client - Rust client for The Movie Database (TMDB) API v3 and v4";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
    rust-overlay = {
      url = "github:oxalica/rust-overlay";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    crane.url = "github:ipetkov/crane";
  };

  outputs = { self, nixpkgs, flake-utils, rust-overlay, crane }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs {
          inherit system;
          overlays = [ (import rust-overlay) ];
        };
        lib = pkgs.lib;

        # Rust version of every toolchain of the flake.
        rustVersion = "1.100.1";

        # OpenAPI Generator version: must match GENERATOR_VERSION in openapi/generate.sh
        # (checked by the script). nixpkgs packages another version, so the jar is fetched here.
        openapiGeneratorVersion = "7.28.0";
        openapiGeneratorJar = pkgs.fetchurl {
          url = "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/${openapiGeneratorVersion}/openapi-generator-cli-${openapiGeneratorVersion}.jar";
          hash = "sha256-V5Dpm5L7DTxCOuvlJCIvu3uDXnCIuvzE8kH5P3OEWwA=";
        };
        openapi-generator-cli = pkgs.writeShellScriptBin "openapi-generator-cli" ''
          exec ${pkgs.jre_headless}/bin/java -jar ${openapiGeneratorJar} "$@"
        '';

        rustToolchain = pkgs.rust-bin.stable.${rustVersion}.default.override {
          extensions = [ "rust-src" "rust-analyzer" ];
        };
        craneLib = (crane.mkLib pkgs).overrideToolchain rustToolchain;

        # Tools needed by openapi/generate.sh (code generation from the OpenAPI specifications).
        generationTools = [ pkgs.jre_headless pkgs.python3 pkgs.perl rustToolchain ];

        # Rust sources only: a change in the specifications, docs or README does not rebuild the crate.
        src = craneLib.cleanCargoSource ./.;

        commonArgs = {
          inherit src;
          strictDeps = true;
          # native-tls uses OpenSSL on Linux (Security.framework on macOS).
          nativeBuildInputs = lib.optionals pkgs.stdenv.hostPlatform.isLinux [ pkgs.pkg-config ];
          buildInputs = lib.optionals pkgs.stdenv.hostPlatform.isLinux [ pkgs.openssl ];
          cargoExtraArgs = "--locked --all-features";
        };

        # Dependencies only, cached between builds.
        cargoArtifacts = craneLib.buildDepsOnly commonArgs;

        # Library crate: all features are built, and the tests compiled but not run (they call the real TMDB API).
        tmdb-client = craneLib.buildPackage (commonArgs // {
          inherit cargoArtifacts;
          cargoBuildCommand = "cargo build --profile release --all-targets";
          doCheck = false;
          doNotPostBuildInstallCargoBinaries = true;
          installPhaseCommand = "mkdir -p $out";
        });

        # Builds with a subset of the features.
        featureBuild = name: features: craneLib.cargoBuild (commonArgs // {
          inherit cargoArtifacts;
          pname = "tmdb-client-${name}";
          cargoExtraArgs = "--locked --no-default-features --features ${features}";
        });
      in
      {
        packages = {
          default = tmdb-client;
          tmdb-client = tmdb-client;

          # API documentation (rustdoc), all features.
          doc = craneLib.cargoDoc (commonArgs // {
            inherit cargoArtifacts;
            cargoDocExtraArgs = "--no-deps";
          });

          inherit openapi-generator-cli;
        };

        checks = {
          build = tmdb-client;
          build-async = featureBuild "async" "async,rustls-tls";
          build-blocking-rustls = featureBuild "blocking-rustls" "blocking,rustls-tls";
          build-daily-exports = featureBuild "daily-exports" "daily-exports,native-tls";

          clippy = craneLib.cargoClippy (commonArgs // {
            inherit cargoArtifacts;
            cargoClippyExtraArgs = "--all-targets -- --deny warnings";
          });

          doc = craneLib.cargoDoc (commonArgs // {
            inherit cargoArtifacts;
            cargoDocExtraArgs = "--no-deps";
            RUSTDOCFLAGS = "--deny warnings";
          });

          # The generated code is up to date with the OpenAPI specifications and the patch scripts.
          generated-code = pkgs.runCommand "tmdb-client-generated-code" {
            nativeBuildInputs = generationTools ++ [ pkgs.diffutils ];
            OPENAPI_GENERATOR_JAR = openapiGeneratorJar;
          } ''
            cp -R ${lib.cleanSource ./.} source
            chmod -R u+w source
            cp -R source expected
            source/openapi/generate.sh
            diff -r --exclude=.generator expected source
            touch $out
          '';
        };

        # Regenerate the code: `nix run .#generate` (or `nix run .#generate -- --update`).
        apps.generate = flake-utils.lib.mkApp {
          drv = pkgs.writeShellApplication {
            name = "generate";
            runtimeInputs = generationTools ++ [ pkgs.curl pkgs.git ];
            runtimeEnv.OPENAPI_GENERATOR_JAR = openapiGeneratorJar;
            text = ''exec "$(git rev-parse --show-toplevel)/openapi/generate.sh" "$@"'';
          };
        };

        devShells.default = craneLib.devShell {
          checks = self.checks.${system};
          packages = generationTools ++ [ openapi-generator-cli pkgs.curl ];
          OPENAPI_GENERATOR_JAR = openapiGeneratorJar;
          RUST_SRC_PATH = "${rustToolchain}/lib/rustlib/src/rust/library";
        };

        formatter = pkgs.nixpkgs-fmt;
      }
    );
}
