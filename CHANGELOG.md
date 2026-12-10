# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.1.0] - 2026-12-10

### Added

- **TMDB API v4** support, in `tmdb_client::v4` (`models`, blocking `apis`, `async_apis`), generated from the
  [official v4 specification](https://developer.themoviedb.org/v4/openapi/tmdb-api.json):
  - auth: `auth_create_request_token`, `auth_create_access_token`, `auth_logout`;
  - account: `account_lists`, `account_favorite_movies`, `account_favorite_tv`, `account_rated_movies`,
    `account_rated_tv`, `account_movie_watchlist`, `account_tv_watchlist`, `account_movie_recommendations`,
    `account_tv_recommendations`;
  - lists: `list_details`, `list_create`, `list_update`, `list_delete`, `list_add_items`, `list_update_items`,
    `list_remove_items`, `list_clear`, `list_item_status`.
- `TMDB_ACCESS_TOKEN` environment variable (`tmdb_client::ACCESS_TOKEN_ENV_VAR`).
- Nix flake (`flake.nix`): pinned Rust toolchain and openapi-generator, `nix run .#generate` to regenerate the client,
  `nix flake check` (feature builds, clippy, rustdoc, generated code up to date). `Cargo.lock` is now committed.

### Changed

- `Configuration::from_env()` uses the bearer token of `TMDB_ACCESS_TOKEN` when it is set, and falls back to the v3
  API key of `TMDB_API_KEY` as before.

### Fixed

- Repository documentation: 5 files of `docs/` had a wrong case in git (e.g. `TVSeasonsApi.md` instead of
  `TvSeasonsApi.md`), breaking the README links on case-sensitive systems.

## [2.0.0] - 2026-12-10

The client is now generated from the [official TMDB OpenAPI specification](https://developer.themoviedb.org/openapi/tmdb-api.json)
instead of a hand-maintained one. The public API is completely different: see the breaking changes below and the
[migration tables](#migrating-from-1x-to-20).

### ⚠️ Breaking changes

#### API style

- **The `APIClient` facade, the `XxxApi` traits and the `XxxApiClient` structs are removed.** Each endpoint is now a free
  function taking a `&Configuration` and a parameter struct, in a module per TMDB category:

  ```rust
  // 1.x
  let client = APIClient::new_from_env();
  let movie = client.movies_api().get_movie_details(550, None, None, Some("credits"))?;

  // 2.0
  use tmdb_client::apis::configuration::Configuration;
  use tmdb_client::apis::movies_api::{movie_details, MovieDetailsParams};

  let configuration = Configuration::from_env();
  let movie = movie_details(&configuration, MovieDetailsParams {
      movie_id: 550,
      append_to_response: Some("credits".to_string()),
      ..Default::default()
  })?;
  ```

- **Function names follow the official operation ids** (`get_movie_details` → `movies_api::movie_details`,
  `get_search_movie_paginated` → `search_api::search_movie`...). See the [function table](#functions).
- **API traits become modules**: `MoviesApi` → `movies_api`, `TVApi` → `tv_series_api`, `TVSeasonsApi` →
  `tv_seasons_api`, `TVEpisodesApi` → `tv_episodes_api`... `tv_episode_groups_api` is now reachable, and
  `watch_providers_api` is new.
- **Parameters are passed in a `XxxParams` struct** (implementing `Default`) instead of positional arguments.

#### Configuration and authentication

- `APIClient::new(configuration)`, `APIClient::new_with_api_key(key)` and `APIClient::new_from_env()` are replaced by
  `Configuration::default()`, `Configuration::with_api_key(key)` and `Configuration::from_env()`.
- `Configuration::api_key` is now an `Option<ApiKey>` (`ApiKey { prefix, key }`) instead of an `Option<String>`.
- `Configuration::base_path` is now `https://api.themoviedb.org` (operation paths include the `/3` prefix). A custom
  `base_path` must drop its `/3` suffix.
- The default user agent is now `tmdb_client-rs/<version>`.

#### Errors

- API functions return `tmdb_client::apis::Error<OperationError>` (or `tmdb_client::async_apis::Error<...>`) instead of
  `tmdb_client::Error`:
  - an HTTP error status is an `Error::ResponseError(ResponseContent { status, content, entity })`, no longer a
    `reqwest::Error`;
  - a deserialization error is an `Error::SerdePathToError`, giving the JSON path of the faulty field.
- `tmdb_client::Error` remains, only for the `files` (daily exports) helpers.

#### Models

- **Most models are renamed** (`MoviePaginated` → `MoviePage`, `TvDetails` → `TvSeriesDetails`, `Credit` →
  `CreditDetails`...). See the [model table](#models).
- **Shared models replace per-endpoint ones**: `Credits`, `Images`, `Videos`, `Translations`, `ExternalIds`, `Changes`,
  `AccountStates`, `StatusResponse`...
- **Numeric types changed**: `vote_average`, `popularity` and other floating point fields are `f64` (were `f32`).
- List ids are `i32` (were `String`) in `ListDetails` and `ListSummary` (formerly `ListObject`), as returned by the API.
- **Enums are removed** (`MediaType`, `MovieMediaType`, `PersonMediaType`, `TvMediaType`, `TimeWindow`, `VideoType`):
  the corresponding fields and parameters are `String`s.
- `AccountStates::rated` is a `serde_json::Value` (`false`, or `{"value": 8.5}`).
- Date parameters (`discover_*`, `changes_*`) are `chrono::NaiveDate` instead of `String`.

#### Endpoints

- **Removed** (removed from the TMDB API):
  - `get_movies_by_genre_paginated` (`/genre/{id}/movies`): use `discover_api::discover_movie` with `with_genres`.
  - `get_company_movies_paginated` (`/company/{id}/movies`): use `discover_api::discover_movie` with `with_companies`.
- `get_current_account_details` (`GET /account`) is replaced by `account_api::account_details` (`GET /account/{account_id}`).
- `get_new_authentication_session` and `get_validate_authentication_token_with_login` now send a `POST` request with a
  JSON body (`RequestTokenBody`, `LoginBody`), as the TMDB API requires.
- `get_trending_paginated(media_type, time_window)` is split into `trending_all`, `trending_movies`, `trending_tv` and
  `trending_people`.
- Some parameters that TMDB ignores are removed, following the official specification (e.g. `language` on
  `*_latest_*`, `*_external_ids`, `*_translations`; `include_image_language` on details endpoints; `region` on
  `search_multi` and `search_person`).

#### Features and dependencies

- `reqwest` is upgraded to 0.13 (`Configuration::client` is a `reqwest` 0.13 client).
- The `daily-exports` feature now enables the `blocking` feature (the exports are downloaded with the blocking client).
- `rustls-tls` now enables `reqwest/rustls` (reqwest 0.13 naming).
- Minimum versions of all dependencies raised to their latest release (`chrono` 0.4.45, `serde` 1.0.230,
  `serde_json` 1.0.157, `serde_with` 3.25, `thiserror` 2.0.21...).
- The `url` dependency is removed (no longer used).

### Added

- **Async client** (`async` feature), in `tmdb_client::async_apis`, with the same functions as the blocking one.
  Bring your own runtime (e.g. tokio).
- New endpoints:
  - API key validation (`authentication_validate_key`);
  - watch providers: `movie_watch_providers`, `tv_series_watch_providers`, `tv_season_watch_providers`,
    `watch_providers_movie_list`, `watch_providers_tv_list`, `watch_providers_available_regions`;
  - `tv_series_aggregate_credits`, `tv_season_aggregate_credits`;
  - `tv_series_reviews`, `tv_series_lists`, `tv_season_translations`;
  - `company_alternative_names`.
- New parameters:
  - `page` on account, guest session, keyword movies and list details endpoints (only the first page was available);
  - `discover_movie`: `certification_gte`, `with_origin_country`, `with_watch_providers`, `watch_region`,
    `with_watch_monetization_types`, `without_companies`, `without_watch_providers`;
  - `discover_tv`: `include_adult`, `screened_theatrically`, `vote_average_lte`, `vote_count_lte`, `with_companies`,
    `with_keywords`, `with_origin_country`, `with_status`, `with_type`, watch provider filters;
  - `timezone` on `tv_series_airing_today_list` and `tv_series_on_the_air_list`; `include_video_language` on TV videos;
  - `include_adult` and `year` on `search_tv`; `include_adult` and `region` on `search_collection`.
- `append_to_response` fields: `watch_providers`, `aggregate_credits`, `episode_groups`, `screened_theatrically`...
- Authentication with a v4 API read access token: `Configuration::with_bearer_token`.
- Markdown documentation of every endpoint and model in `docs/`.
- Code generation pipeline (`openapi/generate.sh`, `openapi/patch_spec.py`), and integration tests calling every
  public endpoint.

## [1.8.0] - 2025-10-30

### Added

- TLS backend choice: `native-tls` (default) or `rustls-tls` features.

### Changed

- Daily exports helpers are behind the optional `daily-exports` feature.

## [1.7.0] - 2025-09-01

### Changed

- Error type based on `thiserror`, implementing `std::error::Error` (#4).
- Dependencies upgraded (`reqwest` in particular, keeping a blocking client).

### Fixed

- Fields returned either as a string or as an integer by TMDB (#3).

## [1.6.0] - 2020-02-24

### Removed

- Rate limiter (TMDB no longer limits request rate).

## [1.5.4] - 2020-02-14

### Fixed

- Movie and TV alternative titles have different structures (#1).

## [1.5.3] - 2019-11-12

### Fixed

- Enums are exported.

## [1.5.2] - 2019-11-08

### Changed

- Rate limiter optimization.

## [1.5.1] - 2019-11-06

### Removed

- Development debug code.

## [1.5.0] - 2019-11-05

### Added

- Download and parsing of TMDB daily ID exports.

## [1.4.2] - 2019-10-29

### Added

- "Behind the Scenes" and "Bloopers" video types.

## [1.4.1] - 2019-10-17

### Fixed

- Compilation and clippy warnings.

## [1.4.0] - 2019-07-31

### Added

- Trending API, and all remaining API endpoints and models.
- `include_image_language` parameter on image endpoints.
- All `append_to_response` fields on movie, TV, season, episode and person details.

## [1.3.0] - 2019-07-23

### Added

- Translations, company images, network alternative names and images, movie external ids endpoints; list deletion.
- `append_to_response` fields `translations`, `reviews`, `keywords` and `external_ids` on movie details.

### Changed

- Named status response and request body models.

## [1.2.0] - 2019-07-15

### Added

- Missing configuration endpoints, `release_dates` on movie details.

## [1.1.0] - 2019-07-05

### Added

- Configurable rate limiter.

### Changed

- Jobs and timezones endpoints moved to the configuration API.
- Simplified client configuration (unused authentication methods removed).

## [1.0.0] - 2019-07-04

### Fixed

- Image paths are strings; missing fields added.

## [0.2.2] - 2019-06-27

### Added

- `append_to_response` support on movie details.

## [0.2.1] - 2019-06-26

### Fixed

- Jobs API field `job_list` renamed `jobs`.

## [0.2.0] - 2019-06-25

### Changed

- Optional API parameters are `Option`s.

## [0.1.1] - 2019-06-25

### Added

- Client creation helpers and first integration tests.

## [0.1.0] - 2019-06-25

- First version.

## Migrating from 1.x to 2.0

### Functions

1.x trait methods (grouped by trait) and the 2.0 functions replacing them, in `tmdb_client::apis` (blocking) or
`tmdb_client::async_apis` (async).

<details>
<summary>Function table</summary>

**Account**

| 1.x | 2.0 |
|---|---|
| `get_account_favorite_movies_paginated` | `account_api::account_favorite_movies` |
| `get_account_favorite_tv_paginated` | `account_api::account_favorite_tv` |
| `get_account_rated_movies_paginated` | `account_api::account_rated_movies` |
| `get_account_rated_tv_episodes_paginated` | `account_api::account_rated_tv_episodes` |
| `get_account_rated_tv_paginated` | `account_api::account_rated_tv` |
| `get_account_watchlist_movies_paginated` | `account_api::account_watchlist_movies` |
| `get_account_watchlist_tv_paginated` | `account_api::account_watchlist_tv` |
| `get_current_account_details` | `account_api::account_details` |
| `get_current_account_lists_paginated` | `account_api::account_lists` |
| `post_account_favorite` | `account_api::account_add_favorite` |
| `post_account_watchlist` | `account_api::account_add_to_watchlist` |

**Authentication**

| 1.x | 2.0 |
|---|---|
| `delete_authentication_session` | `authentication_api::authentication_delete_session` |
| `get_new_authentication_guest_session` | `authentication_api::authentication_create_guest_session` |
| `get_new_authentication_session` | `authentication_api::authentication_create_session` |
| `get_new_authentication_token` | `authentication_api::authentication_create_request_token` |
| `get_validate_authentication_token_with_login` | `authentication_api::authentication_create_session_from_login` |
| `post_authentication_session_convert4` | `authentication_api::authentication_create_session_from_v4_token` |

**Certifications**

| 1.x | 2.0 |
|---|---|
| `get_movie_certifications_list` | `certifications_api::certification_movie_list` |
| `get_tv_certifications_list` | `certifications_api::certification_tv_list` |

**Changes**

| 1.x | 2.0 |
|---|---|
| `get_movie_changes_paginated` | `changes_api::changes_movie_list` |
| `get_person_changes_paginated` | `changes_api::changes_people_list` |
| `get_tv_changes_paginated` | `changes_api::changes_tv_list` |

**Collections**

| 1.x | 2.0 |
|---|---|
| `get_collection_details` | `collections_api::collection_details` |
| `get_collection_images_list` | `collections_api::collection_images` |
| `get_collection_translations_list` | `collections_api::collection_translations` |

**Companies**

| 1.x | 2.0 |
|---|---|
| `get_company_details` | `companies_api::company_details` |
| `get_company_images` | `companies_api::company_images` |
| `get_company_movies_paginated` | *removed* |

**Configuration**

| 1.x | 2.0 |
|---|---|
| `get_configuration` | `configuration_api::configuration_details` |
| `get_countries_list` | `configuration_api::configuration_countries` |
| `get_jobs_list` | `configuration_api::configuration_jobs` |
| `get_languages_list` | `configuration_api::configuration_languages` |
| `get_primary_translations_list` | `configuration_api::configuration_primary_translations` |
| `get_timezones_list` | `configuration_api::configuration_timezones` |

**Credits**

| 1.x | 2.0 |
|---|---|
| `get_credit_details` | `credits_api::credit_details` |

**Discover**

| 1.x | 2.0 |
|---|---|
| `get_discover_movie_paginated` | `discover_api::discover_movie` |
| `get_discover_tv_paginated` | `discover_api::discover_tv` |

**Find**

| 1.x | 2.0 |
|---|---|
| `get_find_external_id` | `find_api::find_by_id` |

**Genres**

| 1.x | 2.0 |
|---|---|
| `get_all_movie_genres_list` | `genres_api::genre_movie_list` |
| `get_all_tv_genres_list` | `genres_api::genre_tv_list` |
| `get_movies_by_genre_paginated` | *removed* |

**Guest Sessions**

| 1.x | 2.0 |
|---|---|
| `get_guest_session_rated_movies_paginated` | `guest_sessions_api::guest_session_rated_movies` |
| `get_guest_session_rated_tv_episodes_paginated` | `guest_sessions_api::guest_session_rated_tv_episodes` |
| `get_guest_session_rated_tv_paginated` | `guest_sessions_api::guest_session_rated_tv` |

**Keywords**

| 1.x | 2.0 |
|---|---|
| `get_keyword_details` | `keywords_api::keyword_details` |
| `get_movies_by_keyword_paginated` | `keywords_api::keyword_movies` |

**Lists**

| 1.x | 2.0 |
|---|---|
| `delete_list` | `lists_api::list_delete` |
| `get_list_details` | `lists_api::list_details` |
| `get_list_item_status` | `lists_api::list_check_item_status` |
| `post_list` | `lists_api::list_create` |
| `post_list_add_item` | `lists_api::list_add_movie` |
| `post_list_clear` | `lists_api::list_clear` |
| `post_list_remove_item` | `lists_api::list_remove_movie` |

**Movies**

| 1.x | 2.0 |
|---|---|
| `delete_movie_rating` | `movies_api::movie_delete_rating` |
| `get_movie_account_states` | `movies_api::movie_account_states` |
| `get_movie_alternative_titles_list` | `movies_api::movie_alternative_titles` |
| `get_movie_changes_list` | `movies_api::movie_changes` |
| `get_movie_credits` | `movies_api::movie_credits` |
| `get_movie_details` | `movies_api::movie_details` |
| `get_movie_external_ids` | `movies_api::movie_external_ids` |
| `get_movie_images` | `movies_api::movie_images` |
| `get_movie_keywords_list` | `movies_api::movie_keywords` |
| `get_movie_latest_details` | `movies_api::movie_latest_id` |
| `get_movie_lists_paginated` | `movies_api::movie_lists` |
| `get_movie_now_playing_paginated` | `movies_api::movie_now_playing_list` |
| `get_movie_popular_paginated` | `movies_api::movie_popular_list` |
| `get_movie_recommendations_paginated` | `movies_api::movie_recommendations` |
| `get_movie_release_dates` | `movies_api::movie_release_dates` |
| `get_movie_reviews_paginated` | `movies_api::movie_reviews` |
| `get_movie_similar_paginated` | `movies_api::movie_similar` |
| `get_movie_top_rated_paginated` | `movies_api::movie_top_rated_list` |
| `get_movie_translations` | `movies_api::movie_translations` |
| `get_movie_upcoming_paginated` | `movies_api::movie_upcoming_list` |
| `get_movie_videos_list` | `movies_api::movie_videos` |
| `post_movie_rating` | `movies_api::movie_add_rating` |

**Networks**

| 1.x | 2.0 |
|---|---|
| `get_network_alternative_names_list` | `networks_api::network_alternative_names` |
| `get_network_details` | `networks_api::network_details` |
| `get_network_images` | `networks_api::network_images` |

**People**

| 1.x | 2.0 |
|---|---|
| `get_person_external_ids` | `people_api::person_external_ids` |
| `get_person_changes` | `people_api::person_changes` |
| `get_person_combined_credits` | `people_api::person_combined_credits` |
| `get_person_details` | `people_api::person_details` |
| `get_person_images` | `people_api::person_images` |
| `get_person_latest_details` | `people_api::person_latest_id` |
| `get_person_movie_credits` | `people_api::person_movie_credits` |
| `get_person_popular_paginated` | `people_api::person_popular_list` |
| `get_person_tagged_images_paginated` | `people_api::person_tagged_images` |
| `get_person_translations_list` | `people_api::person_translations` |
| `get_person_tv_credits` | `people_api::person_tv_credits` |

**Reviews**

| 1.x | 2.0 |
|---|---|
| `get_review_details` | `reviews_api::review_details` |

**Search**

| 1.x | 2.0 |
|---|---|
| `get_search_collection_paginated` | `search_api::search_collection` |
| `get_search_company_paginated` | `search_api::search_company` |
| `get_search_keyword_paginated` | `search_api::search_keyword` |
| `get_search_movie_paginated` | `search_api::search_movie` |
| `get_search_multi_paginated` | `search_api::search_multi` |
| `get_search_person_paginated` | `search_api::search_person` |
| `get_search_tv_paginated` | `search_api::search_tv` |

**TV (`TVApi`)**

| 1.x | 2.0 |
|---|---|
| `delete_tv_rating` | `tv_series_api::tv_series_delete_rating` |
| `get_tv_account_states` | `tv_series_api::tv_series_account_states` |
| `get_tv_airing_today_paginated` | `tv_series_api::tv_series_airing_today_list` |
| `get_tv_alternative_titles_list` | `tv_series_api::tv_series_alternative_titles` |
| `get_tv_changes` | `tv_series_api::tv_series_changes` |
| `get_tv_content_ratings_list` | `tv_series_api::tv_series_content_ratings` |
| `get_tv_credits` | `tv_series_api::tv_series_credits` |
| `get_tv_details` | `tv_series_api::tv_series_details` |
| `get_tv_episode_groups` | `tv_series_api::tv_series_episode_groups` |
| `get_tv_external_ids` | `tv_series_api::tv_series_external_ids` |
| `get_tv_images` | `tv_series_api::tv_series_images` |
| `get_tv_keywords_list` | `tv_series_api::tv_series_keywords` |
| `get_tv_latest_details` | `tv_series_api::tv_series_latest_id` |
| `get_tv_on_the_air_paginated` | `tv_series_api::tv_series_on_the_air_list` |
| `get_tv_popular_paginated` | `tv_series_api::tv_series_popular_list` |
| `get_tv_recommendations_paginated` | `tv_series_api::tv_series_recommendations` |
| `get_tv_screened_theatrically` | `tv_series_api::tv_series_screened_theatrically` |
| `get_tv_similar_paginated` | `tv_series_api::tv_series_similar` |
| `get_tv_top_rated_paginated` | `tv_series_api::tv_series_top_rated_list` |
| `get_tv_translations` | `tv_series_api::tv_series_translations` |
| `get_tv_videos_list` | `tv_series_api::tv_series_videos` |
| `post_tv_rating` | `tv_series_api::tv_series_add_rating` |

**TV Episode Groups**

| 1.x | 2.0 |
|---|---|
| `get_episode_group_details` | `tv_episode_groups_api::tv_episode_group_details` |

**TV Episodes**

| 1.x | 2.0 |
|---|---|
| `delete_tv_season_episode_rating` | `tv_episodes_api::tv_episode_delete_rating` |
| `get_tv_episode_changes` | `tv_episodes_api::tv_episode_changes_by_id` |
| `get_tv_season_episode_account_states` | `tv_episodes_api::tv_episode_account_states` |
| `get_tv_season_episode_credits` | `tv_episodes_api::tv_episode_credits` |
| `get_tv_season_episode_details` | `tv_episodes_api::tv_episode_details` |
| `get_tv_season_episode_external_ids` | `tv_episodes_api::tv_episode_external_ids` |
| `get_tv_season_episode_images` | `tv_episodes_api::tv_episode_images` |
| `get_tv_season_episode_translations_list` | `tv_episodes_api::tv_episode_translations` |
| `get_tv_season_episode_videos_list` | `tv_episodes_api::tv_episode_videos` |
| `post_tv_season_episode_rating` | `tv_episodes_api::tv_episode_add_rating` |

**TV Seasons**

| 1.x | 2.0 |
|---|---|
| `get_tv_season_account_states` | `tv_seasons_api::tv_season_account_states` |
| `get_tv_season_changes` | `tv_seasons_api::tv_season_changes_by_id` |
| `get_tv_season_credits` | `tv_seasons_api::tv_season_credits` |
| `get_tv_season_details` | `tv_seasons_api::tv_season_details` |
| `get_tv_season_external_ids` | `tv_seasons_api::tv_season_external_ids` |
| `get_tv_season_images` | `tv_seasons_api::tv_season_images` |
| `get_tv_season_videos` | `tv_seasons_api::tv_season_videos` |

**Trending**

| 1.x | 2.0 |
|---|---|
| `get_trending_paginated` | `trending_all`, `trending_movies`, `trending_tv`, `trending_people` |

</details>

### Models

Response models of the 1.x functions and the 2.0 models replacing them. Several 2.0 models are listed when a 1.x model
was used by several endpoints.

<details>
<summary>Model table</summary>

| 1.x | 2.0 |
|---|---|
| `AlternativeNamesList` | `AlternativeNames` |
| `ChangeDetails` | `Changes` |
| `ChangesPaginated` | `ChangesPage` |
| `CollectionObject` | `CollectionDetails` |
| `CollectionPaginated` | `CollectionPage` |
| `CompanyPaginated` | `CompanyPage` |
| `Configuration` | `ApiConfiguration` |
| `Credit` | `CreditDetails` |
| `EpisodeDetails` | `TvEpisodeDetails` |
| `EpisodeGroupDetails` | `TvEpisodeGroupDetails` |
| `EpisodeGroupList` | `TvSeriesEpisodeGroups` |
| `EpisodeRatingList` | `AccountStates`, `TvSeasonAccountStates` |
| `FindByExternalIdResults` | `FindResults` |
| `GenresList` | `GenreList` |
| `GuestSessionResponse` | `AuthenticationCreateGuestSession` |
| `ItemStatus` | `ListCheckItemStatus` |
| `Keyword` | `KeywordDetails` |
| `KeywordPaginated` | `KeywordPage` |
| `KeywordsList` | `MovieKeywords`, `TvSeriesKeywords` |
| `ListsPaginated` | `ListPage` |
| `MovieAlternativeTitlesList` | `MovieAlternativeTitles` |
| `MoviePaginated` | `MoviePage` |
| `Network` | `NetworkDetails` |
| `PersonCredits` | `PersonCombinedCredits`, `PersonMovieCredits`, `PersonTvCredits` |
| `PersonPaginated` | `PersonPage` |
| `PersonTaggedImagesPaginated` | `TaggedImagePage` |
| `RatingsList` | `TvSeriesContentRatings` |
| `ReleaseDatesList` | `MovieReleaseDates` |
| `Review` | `ReviewDetails` |
| `ReviewsPaginated` | `ReviewPage` |
| `SearchMultiResultsPaginated` | `MediaPage` |
| `SeasonDetails` | `TvSeasonDetails` |
| `SeasonEpisodeList` | `TvSeriesScreenedTheatrically` |
| `SessionResponse` | `AuthenticationCreateSession`, `AuthenticationCreateSessionFromV4Token` |
| `SuccessResponse` | `StatusResponse` |
| `TokenResponse` | `AuthenticationCreateSessionFromLogin` |
| `TokenResponseWithExpiration` | `AuthenticationCreateRequestToken` |
| `TranslationsList` | `Translations` |
| `TvAlternativeTitlesList` | `TvSeriesAlternativeTitles` |
| `TvDetails` | `TvSeriesDetails` |
| `TvEpisodesPaginated` | `EpisodePage` |
| `TvPaginated` | `TvPage` |
| `Vec<Jobs>` | `Vec<Department>` |
| `Vec<Timezones>` | `Vec<Timezone>` |
| `Vec<Translation>` | `Vec<Country>`, `Vec<Language>` |
| `VideosList` | `Videos` |

</details>

[Unreleased]: https://github.com/bcourtine/tmdb-client-rs/compare/2.1.0...HEAD
[2.1.0]: https://github.com/bcourtine/tmdb-client-rs/compare/2.0.0...2.1.0
[2.0.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.8.0...2.0.0
[1.8.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.7.0...1.8.0
[1.7.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.6.0...1.7.0
[1.6.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.5.4...1.6.0
[1.5.4]: https://github.com/bcourtine/tmdb-client-rs/compare/1.5.3...1.5.4
[1.5.3]: https://github.com/bcourtine/tmdb-client-rs/compare/1.5.2...1.5.3
[1.5.2]: https://github.com/bcourtine/tmdb-client-rs/compare/1.5.1...1.5.2
[1.5.1]: https://github.com/bcourtine/tmdb-client-rs/compare/1.5.0...1.5.1
[1.5.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.4.2...1.5.0
[1.4.2]: https://github.com/bcourtine/tmdb-client-rs/compare/1.4.1...1.4.2
[1.4.1]: https://github.com/bcourtine/tmdb-client-rs/compare/1.4.0...1.4.1
[1.4.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.3.0...1.4.0
[1.3.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.2.0...1.3.0
[1.2.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.1.0...1.2.0
[1.1.0]: https://github.com/bcourtine/tmdb-client-rs/compare/1.0.0...1.1.0
[1.0.0]: https://github.com/bcourtine/tmdb-client-rs/compare/0.2.2...1.0.0
[0.2.2]: https://github.com/bcourtine/tmdb-client-rs/compare/0.2.1...0.2.2
[0.2.1]: https://github.com/bcourtine/tmdb-client-rs/compare/0.2.0...0.2.1
[0.2.0]: https://github.com/bcourtine/tmdb-client-rs/compare/0.1.1...0.2.0
[0.1.1]: https://github.com/bcourtine/tmdb-client-rs/compare/0.1.0...0.1.1
[0.1.0]: https://github.com/bcourtine/tmdb-client-rs/releases/tag/0.1.0
