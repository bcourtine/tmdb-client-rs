#!/usr/bin/env python3
"""Patch the official TMDB OpenAPI spec so that openapi-generator produces a usable Rust client.

The official spec (https://developer.themoviedb.org/openapi/tmdb-api.json) is exported from
ReadMe: every schema is inline and inferred from response examples. As is, the generated
client has ~850 anonymous models (`MovieDetails200Response...`), a single `default_api`
module and wrong types (`revenue` overflowing an i32, `vote_average` typed as integer...).

This script is deterministic: same input, same output. It:

1. fixes metadata, servers and security (v3 `api_key` query parameter + v4 bearer token);
2. fixes broken operation ids and adds tags, so that each TMDB category gets its own module;
3. fixes parameter types and replaces the `RAW_BODY` request bodies with real schemas;
4. normalises response schemas (strips examples, types `null` examples, fixes numeric types,
   turns "one property per country" objects into maps);
5. extracts named, shared models (`MovieListItem`, `Genre`, `Image`, `Video`, `Cast`...)
   by matching object shapes, and names every response after its operation id;
6. adds the `append_to_response` fields to details models.

Usage: patch_spec.py <official.json> <patched.json>
"""

import copy
import json
import re
import sys

# --------------------------------------------------------------------------------------
# Operations
# --------------------------------------------------------------------------------------

# Broken or inconsistent operation ids in the official spec.
OPERATION_ID_FIXES = {
    "details-copy": "network-alternative-names",
    "alternative-names-copy": "network-images",
    "lists-copy": "tv-series-lists",
    "translations": "person-translations",
    "certifications-tv-list": "certification-tv-list",
    "watch-provider-tv-list": "watch-providers-tv-list",
    "account-get-favorites": "account-favorite-movies",
}

# Operation id prefix -> tag (one generated API module per tag). Order matters.
TAGS = [
    ("account-", "Account"),
    ("authentication-", "Authentication"),
    ("certification-", "Certifications"),
    ("changes-", "Changes"),
    ("collection-", "Collections"),
    ("company-", "Companies"),
    ("configuration-", "Configuration"),
    ("credit-", "Credits"),
    ("discover-", "Discover"),
    ("find-", "Find"),
    ("genre-", "Genres"),
    ("guest-session-", "GuestSessions"),
    ("keyword-", "Keywords"),
    ("list-", "Lists"),
    ("movie-", "Movies"),
    ("network-", "Networks"),
    ("person-", "People"),
    ("review-", "Reviews"),
    ("search-", "Search"),
    ("trending-", "Trending"),
    ("tv-series-", "TvSeries"),
    ("tv-season-", "TvSeasons"),
    ("tv-episode-group-", "TvEpisodeGroups"),
    ("tv-episode-", "TvEpisodes"),
    ("watch-providers-", "WatchProviders"),
]

# Path parameters that are strings. Every other `*_id` / `*_number` path parameter is an int32.
STRING_PATH_PARAMS = {"credit_id", "external_id", "guest_session_id", "review_id", "tv_episode_group_id", "time_window"}

# Query parameter type fixes.
QUERY_PARAM_TYPES = {
    "year": {"type": "integer", "format": "int32"},
    "primary_release_year": {"type": "integer", "format": "int32"},
    "first_air_date_year": {"type": "integer", "format": "int32"},
    "with_networks": {"type": "string"},  # comma or pipe separated list of ids
    "vote_count.gte": {"type": "integer", "format": "int32"},
    "vote_count.lte": {"type": "integer", "format": "int32"},
    "start_date": {"type": "string", "format": "date"},
    "end_date": {"type": "string", "format": "date"},
}

# Request bodies: the official spec only has an opaque `RAW_BODY` string.
_RATING_BODY = {"type": "object", "required": ["value"], "properties": {"value": {"type": "number", "format": "float"}}}
_MEDIA_ID_BODY = {"type": "object", "required": ["media_id"], "properties": {"media_id": {"type": "integer", "format": "int32"}}}
REQUEST_BODIES = {
    "account-add-favorite": ("FavoriteBody", {
        "type": "object", "required": ["media_type", "media_id", "favorite"],
        "properties": {"media_type": {"type": "string", "enum": ["movie", "tv"]},
                       "media_id": {"type": "integer", "format": "int32"},
                       "favorite": {"type": "boolean"}}}),
    "account-add-to-watchlist": ("WatchlistBody", {
        "type": "object", "required": ["media_type", "media_id", "watchlist"],
        "properties": {"media_type": {"type": "string", "enum": ["movie", "tv"]},
                       "media_id": {"type": "integer", "format": "int32"},
                       "watchlist": {"type": "boolean"}}}),
    "authentication-create-session": ("RequestTokenBody", {
        "type": "object", "required": ["request_token"], "properties": {"request_token": {"type": "string"}}}),
    "authentication-create-session-from-v4-token": ("AccessTokenBody", {
        "type": "object", "required": ["access_token"], "properties": {"access_token": {"type": "string"}}}),
    "authentication-create-session-from-login": ("LoginBody", {
        "type": "object", "required": ["username", "password", "request_token"],
        "properties": {"username": {"type": "string"}, "password": {"type": "string"},
                       "request_token": {"type": "string"}}}),
    "authentication-delete-session": ("SessionBody", {
        "type": "object", "required": ["session_id"], "properties": {"session_id": {"type": "string"}}}),
    "list-add-movie": ("MediaIdBody", _MEDIA_ID_BODY),
    "list-remove-movie": ("MediaIdBody", _MEDIA_ID_BODY),
    "list-create": ("ListCreateBody", {
        "type": "object", "required": ["name"],
        "properties": {"name": {"type": "string"}, "description": {"type": "string"},
                       "language": {"type": "string"}}}),
    "movie-add-rating": ("RatingBody", _RATING_BODY),
    "tv-series-add-rating": ("RatingBody", _RATING_BODY),
    "tv-episode-add-rating": ("RatingBody", _RATING_BODY),
}

# Response model names, when the operation id does not give a good one.
RESPONSE_NAMES = {
    "movie-latest-id": "MovieDetails",
    "person-latest-id": "PersonDetails",
    "tv-series-latest-id": "TvSeriesDetails",
    "find-by-id": "FindResults",
    "configuration-details": "ApiConfiguration",
    "authentication-validate-key": "StatusResponse",
    "authentication-delete-session": "StatusResponse",
    "list-create": "ListCreated",
    "genre-movie-list": "GenreList",
    "genre-tv-list": "GenreList",
    "certification-movie-list": "Certifications",
    "certification-tv-list": "Certifications",
    "company-alternative-names": "AlternativeNames",
    "network-alternative-names": "AlternativeNames",
    **{f"{e}-credits": "Credits" for e in ("movie", "tv-series", "tv-season", "tv-episode")},
    **{f"{e}-aggregate-credits": "AggregateCredits" for e in ("tv-series", "tv-season")},
    **{f"{e}-images": "Images" for e in (
        "movie", "tv-series", "tv-season", "tv-episode", "person", "collection", "company", "network")},
    **{f"{e}-videos": "Videos" for e in ("movie", "tv-series", "tv-season", "tv-episode")},
    **{f"{e}-translations": "Translations" for e in (
        "movie", "tv-series", "tv-season", "tv-episode", "person", "collection")},
    **{f"{e}-external-ids": "ExternalIds" for e in ("movie", "tv-series", "tv-season", "tv-episode", "person")},
    **{f"{e}": "Changes" for e in (
        "movie-changes", "tv-series-changes", "person-changes", "tv-season-changes-by-id", "tv-episode-changes-by-id")},
    **{f"{e}-watch-providers": "WatchProviderResults" for e in ("movie", "tv-series", "tv-season")},
    **{f"{e}-account-states": "AccountStates" for e in ("movie", "tv-series", "tv-episode")},
}

# Fields of `append_to_response`: details operation -> {field: operation id giving its model}.
APPEND_TO_RESPONSE = {
    "movie-details": {
        "account_states": "movie-account-states", "alternative_titles": "movie-alternative-titles",
        "changes": "movie-changes", "credits": "movie-credits", "external_ids": "movie-external-ids",
        "images": "movie-images", "keywords": "movie-keywords", "lists": "movie-lists",
        "recommendations": "movie-recommendations", "release_dates": "movie-release-dates",
        "reviews": "movie-reviews", "similar": "movie-similar", "translations": "movie-translations",
        "videos": "movie-videos", "watch/providers": "movie-watch-providers",
    },
    "tv-series-details": {
        "account_states": "tv-series-account-states", "aggregate_credits": "tv-series-aggregate-credits",
        "alternative_titles": "tv-series-alternative-titles", "changes": "tv-series-changes",
        "content_ratings": "tv-series-content-ratings", "credits": "tv-series-credits",
        "episode_groups": "tv-series-episode-groups", "external_ids": "tv-series-external-ids",
        "images": "tv-series-images", "keywords": "tv-series-keywords", "lists": "tv-series-lists",
        "recommendations": "tv-series-recommendations", "reviews": "tv-series-reviews",
        "screened_theatrically": "tv-series-screened-theatrically", "similar": "tv-series-similar",
        "translations": "tv-series-translations", "videos": "tv-series-videos",
        "watch/providers": "tv-series-watch-providers",
    },
    "tv-season-details": {
        "account_states": "tv-season-account-states", "aggregate_credits": "tv-season-aggregate-credits",
        "credits": "tv-season-credits", "external_ids": "tv-season-external-ids",
        "images": "tv-season-images", "translations": "tv-season-translations",
        "videos": "tv-season-videos", "watch/providers": "tv-season-watch-providers",
    },
    "tv-episode-details": {
        "account_states": "tv-episode-account-states", "credits": "tv-episode-credits",
        "external_ids": "tv-episode-external-ids", "images": "tv-episode-images",
        "translations": "tv-episode-translations", "videos": "tv-episode-videos",
    },
    "person-details": {
        "changes": "person-changes", "combined_credits": "person-combined-credits",
        "external_ids": "person-external-ids", "images": "person-images",
        "movie_credits": "person-movie-credits", "tagged_images": "person-tagged-images",
        "translations": "person-translations", "tv_credits": "person-tv-credits",
    },
}

# --------------------------------------------------------------------------------------
# Schemas
# --------------------------------------------------------------------------------------

INT32 = {"type": "integer", "format": "int32"}
INT64 = {"type": "integer", "format": "int64"}
NUMBER = {"type": "number", "format": "double"}
STRING = {"type": "string"}
ANY = {}  # serde_json::Value

# Fields whose value can exceed an i32.
INT64_FIELDS = {"revenue", "budget"}
# Fields that are floating point numbers, even when the example value is an integer.
NUMBER_FIELDS = {"vote_average", "popularity", "aspect_ratio", "rating", "average_rating"}
# Fields whose value has a varying type: kept as raw JSON.
ANY_FIELDS = {
    "rated",          # `false`, or `{"value": 8.5}`
    "value",          # changes: the changed value can be anything
    "original_value",
}

# Types for fields whose example value is `null` (or an empty array) in the official spec.
NULL_FIELD_TYPES = {
    "poster_path": STRING, "profile_path": STRING, "backdrop_path": STRING, "still_path": STRING,
    "logo_path": STRING, "avatar_path": STRING, "file_path": STRING,
    "iso_639_1": STRING, "iso_3166_1": STRING, "imdb_id": STRING, "homepage": STRING,
    "birthday": STRING, "deathday": STRING, "place_of_birth": STRING, "known_for_department": STRING,
    "air_date": STRING, "wikidata_id": STRING, "instagram_id": STRING, "twitter_id": STRING,
    "facebook_id": STRING, "tiktok_id": STRING, "youtube_id": STRING, "freebase_mid": STRING,
    "freebase_id": STRING, "tvrage_id": INT32, "tvdb_id": INT32, "runtime": INT32,
    "next_episode_to_air": {"$ref": "#/components/schemas/Episode"},
    "last_episode_to_air": {"$ref": "#/components/schemas/Episode"},
    "belongs_to_collection": {"$ref": "#/components/schemas/CollectionSummary"},
    "parent_company": {"$ref": "#/components/schemas/CompanySummary"},
}
ARRAY_ITEM_TYPES = {
    "genres": {"$ref": "#/components/schemas/Genre"},
    "production_companies": {"$ref": "#/components/schemas/CompanySummary"},
    "networks": {"$ref": "#/components/schemas/CompanySummary"},
    "production_countries": {"$ref": "#/components/schemas/Country"},
    "spoken_languages": {"$ref": "#/components/schemas/Language"},
    "descriptors": STRING, "also_known_as": STRING, "languages": STRING, "origin_country": STRING,
    "episode_run_time": INT32, "genre_ids": INT32,
    "episodes": {"$ref": "#/components/schemas/Episode"},
    "created_by": {"$ref": "#/components/schemas/Creator"},
    "movie_results": {"$ref": "#/components/schemas/MovieListItem"},
    "person_results": {"$ref": "#/components/schemas/PersonListItem"},
    "tv_results": {"$ref": "#/components/schemas/TvListItem"},
    "tv_episode_results": {"$ref": "#/components/schemas/Episode"},
    "tv_season_results": {"$ref": "#/components/schemas/Season"},
}
# Fields that are always arrays, even if an example shows a single string.
ARRAY_FIELDS = set()

# Field types of named models, when the official spec is wrong.
MODEL_FIELD_TYPES = {
    ("ListCheckItemStatus", "id"): STRING,
    ("ListDetails", "id"): INT32,
    # TV entries in the official multi-search example carry this field.
    ("MediaListItem", "first_air_date"): STRING,
    # The example of the official spec shows TV shows.
    ("CollectionDetails", "parts"): {"type": "array", "items": {"$ref": "#/components/schemas/MovieListItem"}},
}

# Responses whose schema is missing (or wrong) in the official spec.
RESPONSE_SCHEMAS = {
    "movie-recommendations": {"$ref": "#/components/schemas/MoviePage"},
}

# Names of the items of responses that are arrays.
RESPONSE_ITEM_NAMES = {
    "configuration-jobs": "Department",
    "configuration-timezones": "Timezone",
}

COUNTRY_KEY = re.compile(r"^[A-Z]{2}(-[A-Z]{2})?$")
# Keys of per-item maps in v4 lists (`{"movie:550": ...}`).
MEDIA_KEY = re.compile(r"^(movie|tv):[0-9]+$")


def keys(s):
    return set(s.get("properties", {})) if isinstance(s, dict) and s.get("type") == "object" else set()


def has(k, *names):
    return all(n in k for n in names)


def no(k, *names):
    return not any(n in k for n in names)


# Shared models, matched by object shape. `ctx` is (operation id, parent property name, is root).
# First match wins. A rule never matches an operation root (except paginated and status responses).
SHAPE_RULES = [
    ("WatchProvider", lambda k, c: has(k, "provider_id", "provider_name")),
    ("WatchProviders", lambda k, c: "link" in k and k <= {"link", "flatrate", "buy", "rent", "ads", "free"}),
    ("Certification", lambda k, c: has(k, "certification", "meaning", "order")),
    ("ReleaseDate", lambda k, c: has(k, "certification", "release_date", "type")),
    ("ReleaseDates", lambda k, c: has(k, "iso_3166_1", "release_dates")),
    ("Video", lambda k, c: has(k, "key", "site", "size")),
    ("Image", lambda k, c: has(k, "aspect_ratio", "file_path", "height", "width") and "media" not in k),
    ("TaggedImage", lambda k, c: has(k, "aspect_ratio", "file_path", "media")),
    ("Translation", lambda k, c: has(k, "iso_3166_1", "iso_639_1", "data")),
    ("AlternativeTitle", lambda k, c: has(k, "iso_3166_1", "title", "type") and len(k) <= 3),
    ("ContentRating", lambda k, c: has(k, "iso_3166_1", "rating")),
    ("Country", lambda k, c: has(k, "iso_3166_1") and k <= {"iso_3166_1", "name", "english_name", "native_name"}),
    ("Language", lambda k, c: has(k, "iso_639_1", "english_name") and k <= {"iso_639_1", "english_name", "name"}),
    ("Genre", lambda k, c: k == {"id", "name"} and c[1] == "genres"),
    ("AlternativeName", lambda k, c: has(k, "name", "type") and c[0].endswith("alternative-names")),
    ("DateRange", lambda k, c: k == {"maximum", "minimum"}),
    ("ImageConfiguration", lambda k, c: has(k, "base_url", "secure_base_url")),
    ("EpisodeAccountStates", lambda k, c: c[0] == "tv-season-account-states" and c[1] == "results"),
    ("EpisodeGroupPart", lambda k, c: has(k, "episodes", "order", "name") and c[0] == "tv-episode-group-details"),
    ("CreditMedia", lambda k, c: c[0] == "credit-details" and c[1] == "media"),
    ("Keyword", lambda k, c: k == {"id", "name"} and (c[1] == "keywords" or c[0] in ("tv-series-keywords", "search-keyword"))),
    ("CompanySummary", lambda k, c: has(k, "id", "logo_path", "name") and k <= {"id", "logo_path", "name", "origin_country"}),
    ("CollectionSummary", lambda k, c: has(k, "id", "name", "poster_path", "backdrop_path") and k <= {
        "id", "name", "poster_path", "backdrop_path", "adult", "original_language", "original_name", "overview"}),
    ("Creator", lambda k, c: has(k, "credit_id", "name") and c[1] == "created_by"),
    ("Review", lambda k, c: has(k, "author", "content", "author_details")),
    ("ReviewAuthor", lambda k, c: has(k, "username", "avatar_path", "rating")),
    ("ListSummary", lambda k, c: has(k, "favorite_count", "item_count", "list_type") or
     (has(k, "favorite_count", "item_count") and "items" not in k)),
    ("StatusResponse", lambda k, c: "status_message" in k and k <= {"status_code", "status_message", "success"}),
    ("AccountStates", lambda k, c: has(k, "favorite", "rated", "watchlist")),
    ("Change", lambda k, c: has(k, "key", "items")),
    ("ChangeItem", lambda k, c: has(k, "id", "action", "time")),
    ("ChangedEntity", lambda k, c: k <= {"id", "adult"} and "id" in k and c[0].startswith("changes-")),
    # Credits of a person.
    ("CombinedCredit", lambda k, c: c[0] == "person-combined-credits" and has(k, "credit_id")),
    ("MovieCredit", lambda k, c: c[0] == "person-movie-credits" and has(k, "credit_id")),
    ("TvCredit", lambda k, c: c[0] == "person-tv-credits" and has(k, "credit_id")),
    # Credits of a movie, a TV show, a season or an episode.
    ("AggregateCast", lambda k, c: has(k, "roles", "total_episode_count")),
    ("AggregateCrew", lambda k, c: has(k, "jobs", "total_episode_count")),
    ("Role", lambda k, c: has(k, "credit_id", "character", "episode_count") and "name" not in k),
    ("Job", lambda k, c: has(k, "credit_id", "job", "episode_count") and "name" not in k),
    ("Cast", lambda k, c: has(k, "credit_id", "character", "name")),
    ("Crew", lambda k, c: has(k, "credit_id", "job", "department", "name")),
    # Episodes and seasons.
    ("EpisodeGroup", lambda k, c: has(k, "episode_count", "group_count", "type")),
    ("Episode", lambda k, c: has(k, "episode_number", "season_number") and "episodes" not in k and not c[2]),
    ("Season", lambda k, c: has(k, "season_number", "episode_count") and "episodes" not in k and not c[2]),
    # List items.
    ("MediaListItem", lambda k, c: c[0] in ("search-multi", "trending-all") and c[1] == "results"),
    ("MediaListItem", lambda k, c: c[1] == "known_for"),
    ("MediaListItem", lambda k, c: c[0] in ("list-details",) and c[1] == "items"),
    ("MovieListItem", lambda k, c: has(k, "title", "original_title") and no(k, "budget", "character", "job", "runtime")),
    ("TvListItem", lambda k, c: has(k, "name", "original_name", "first_air_date") and no(k, "seasons", "character", "job")),
    ("PersonListItem", lambda k, c: has(k, "name", "known_for_department", "profile_path") and no(
        k, "biography", "character", "job", "credit_id")),
]

# Paginated responses: item model -> page model.
PAGE_NAMES = {
    "MovieListItem": "MoviePage", "TvListItem": "TvPage", "PersonListItem": "PersonPage",
    "MediaListItem": "MediaPage", "Review": "ReviewPage", "ListSummary": "ListPage",
    "Episode": "EpisodePage", "ChangedEntity": "ChangesPage", "TaggedImage": "TaggedImagePage",
    "CompanySummary": "CompanyPage", "CollectionSummary": "CollectionPage", "Keyword": "KeywordPage",
}


# Paginated responses that are not plain pages: operation id -> model name.
PAGE_OVERRIDES = {}

# Models added as is (referenced by request bodies).
EXTRA_COMPONENTS = {}


def pascal(op_id):
    return "".join(w.capitalize() for w in re.split(r"[-_/]", op_id) if w)


# --------------------------------------------------------------------------------------
# Schema merging
# --------------------------------------------------------------------------------------

class Patcher:
    def __init__(self, spec):
        self.spec = spec
        self.components = {}
        self.warnings = []

    # Merge two schemas describing the same value (union of object properties).
    def merge(self, a, b, where):
        if not a:
            return copy.deepcopy(b)
        if not b or a == b:
            return a
        if "$ref" in a or "$ref" in b:
            if a.get("$ref") != b.get("$ref"):
                self.warnings.append(f"{where}: $ref conflict {a.get('$ref')} / {b.get('$ref')}")
            return a if "$ref" in a else b
        ta, tb = a.get("type"), b.get("type")
        if ta == tb == "object":
            out = dict(a)
            props = dict(a.get("properties", {}))
            for k, v in b.get("properties", {}).items():
                props[k] = self.merge(props.get(k, {}), v, f"{where}.{k}")
            out["properties"] = props
            if "additionalProperties" in a or "additionalProperties" in b:
                out["additionalProperties"] = self.merge(
                    a.get("additionalProperties", {}), b.get("additionalProperties", {}), where + "{}")
            return out
        if ta == tb == "array":
            return {"type": "array", "items": self.merge(a.get("items", {}), b.get("items", {}), where + "[]")}
        if {ta, tb} == {"integer", "number"}:
            return NUMBER
        if ta == tb:
            return a
        self.warnings.append(f"{where}: type conflict {ta} / {tb}")
        return ANY

    def register(self, name, schema, where):
        self.components[name] = self.merge(self.components.get(name, {}), schema, name)
        return {"$ref": f"#/components/schemas/{name}"}

    # ----------------------------------------------------------------------------------
    # Response schema normalisation (post-order traversal)
    # ----------------------------------------------------------------------------------

    def normalise(self, s, op, prop, root=False, item=False):
        if not isinstance(s, dict):
            return ANY
        if "$ref" in s:
            return s
        s = {k: v for k, v in s.items() if k not in ("example", "examples", "default", "description")}
        t = s.get("type")

        # Field level type fixes, by property name.
        if prop in ANY_FIELDS:
            return ANY
        if prop in ARRAY_FIELDS and t == "string" and not item:
            s, t = {"type": "array", "items": STRING}, "array"
        if t is None and prop in NULL_FIELD_TYPES:
            return copy.deepcopy(NULL_FIELD_TYPES[prop])
        if t in ("integer", "number"):
            if prop in INT64_FIELDS:
                return dict(INT64)
            if prop in NUMBER_FIELDS or t == "number":
                return dict(NUMBER)
            return dict(INT32)

        if t == "array":
            items = s.get("items") or {}
            if not items.get("type") and "$ref" not in items and prop in ARRAY_ITEM_TYPES:
                items = copy.deepcopy(ARRAY_ITEM_TYPES[prop])
            return {"type": "array", "items": self.normalise(items, op, prop, item=True)}

        if t != "object":
            return s

        props = s.get("properties", {})
        # One property per country (`{"US": ..., "FR": ...}`) or per media: this is a map.
        if len(props) >= 2 and (all(COUNTRY_KEY.match(k) for k in props) or all(MEDIA_KEY.match(k) for k in props)):
            value = {}
            for k, v in props.items():
                value = self.merge(value, self.normalise(v, op, prop + "{}"), f"{op}.{prop}{{}}")
            return {"type": "object", "additionalProperties": value}
        if not props and "additionalProperties" not in s:
            return {"type": "object"}

        s = {"type": "object",
             "properties": {k: self.normalise(v, op, k) for k, v in props.items()}}
        k = set(props)

        # Paginated responses.
        if has(k, "page", "results", "total_pages", "total_results"):
            item = s["properties"]["results"].get("items", {}).get("$ref", "").split("/")[-1]
            if root and op in PAGE_OVERRIDES:
                return self.register(PAGE_OVERRIDES[op], s, op)
            if item in PAGE_NAMES:
                return self.register(PAGE_NAMES[item], s, op)
            if not root:
                self.warnings.append(f"{op}.{prop}: unnamed page of {item or 'inline items'}")
            return s
        for name, rule in SHAPE_RULES:
            if rule(k, (op, prop, root)) and (not root or name in ("StatusResponse",)):
                return self.register(name, s, op)
        return s

    # ----------------------------------------------------------------------------------

    def run(self):
        spec = self.spec
        version = spec.get("info", {}).get("version", "3")
        spec["info"] = {
            "title": "TMDB API" if version == "3" else f"TMDB API v{version}",
            "version": version,
            "description": f"Rust client for The Movie Database (TMDB) API v{version}, "
                           "generated from a patched version of the official OpenAPI specification.",
        }
        spec["servers"] = [{"url": "https://api.themoviedb.org"}]
        spec["components"] = {"securitySchemes": {
            "api_key": {"type": "apiKey", "in": "query", "name": "api_key",
                        "description": "TMDB v3 API key."},
            "bearer": {"type": "http", "scheme": "bearer",
                       "description": "TMDB v4 API read access token."},
        }}
        spec["security"] = [{"api_key": []}, {"bearer": []}]
        for k in [k for k in spec if k.startswith("x-")]:
            del spec[k]

        roots = {}
        ops = []
        for path, item in spec["paths"].items():
            for method, op in item.items():
                if not isinstance(op, dict) or "operationId" not in op:
                    continue
                op_id = OPERATION_ID_FIXES.get(op["operationId"], op["operationId"])
                op["operationId"] = op_id
                ops.append((path, method, op))
                op.pop("security", None)
                op["tags"] = [next(t for p, t in TAGS if op_id.startswith(p))]
                self.fix_parameters(op)
                self.fix_request_body(op)

        self.components.update(copy.deepcopy(EXTRA_COMPONENTS))

        # Responses: only the 200 one is kept (errors are handled by the generic error type).
        for path, method, op in ops:
            op_id = op["operationId"]
            resp = op["responses"].get("200", {"description": "OK"})
            content = resp.get("content", {}).get("application/json", {})
            schema = self.normalise(content.get("schema", {}), op_id, "", root=True)
            if op_id in RESPONSE_SCHEMAS:
                schema = copy.deepcopy(RESPONSE_SCHEMAS[op_id])
            elif "$ref" not in schema and schema.get("type") in ("object", None):
                schema = self.register(RESPONSE_NAMES.get(op_id) or pascal(op_id), schema, op_id)
            elif schema.get("type") == "array":
                items = schema.get("items", {})
                if "$ref" not in items and items.get("type") == "object":
                    schema = {"type": "array", "items": self.register(
                        RESPONSE_ITEM_NAMES.get(op_id) or pascal(op_id) + "Item", items, op_id)}
            roots[op_id] = schema
            op["responses"] = {"200": {"description": resp.get("description", "OK"),
                                       "content": {"application/json": {"schema": schema}}}}

        # append_to_response fields and parameters inherited from appended operations.
        operations = {op["operationId"]: op for _, _, op in ops}
        for op_id, fields in APPEND_TO_RESPONSE.items():
            target = self.components[roots[op_id]["$ref"].split("/")[-1]]
            for field, sub in fields.items():
                target["properties"][field] = copy.deepcopy(roots[sub])
            if "images" in fields:
                params = operations[op_id]["parameters"]
                if not any(p["name"] == "include_image_language" and p["in"] == "query" for p in params):
                    params.extend(copy.deepcopy(p) for p in operations[fields["images"]]["parameters"]
                                  if p["name"] == "include_image_language" and p["in"] == "query")

        for (model, prop), schema in MODEL_FIELD_TYPES.items():
            self.components[model]["properties"][prop] = copy.deepcopy(schema)

        self.components = {k: self.components[k] for k in sorted(self.components)}
        spec["components"]["schemas"] = self.components
        self.check_refs()
        return spec

    def fix_parameters(self, op):
        params = []
        for p in op.get("parameters", []):
            if p["in"] == "header":
                continue
            name = p["name"]
            p.pop("example", None)
            schema = {k: v for k, v in p.get("schema", {}).items() if k not in ("default", "example")}
            if p["in"] == "path" and name not in STRING_PATH_PARAMS:
                schema = dict(INT32)
            elif p["in"] == "query" and name in QUERY_PARAM_TYPES:
                schema = dict(QUERY_PARAM_TYPES[name])
            p["schema"] = schema
            params.append(p)
        op["parameters"] = params

    def fix_request_body(self, op):
        if "requestBody" not in op:
            return
        if op["operationId"] not in REQUEST_BODIES:
            del op["requestBody"]  # e.g. DELETE with an empty body
            return
        name, schema = REQUEST_BODIES[op["operationId"]]
        self.components[name] = copy.deepcopy(schema)
        op["requestBody"] = {"required": True, "content": {
            "application/json": {"schema": {"$ref": f"#/components/schemas/{name}"}}}}

    def check_refs(self):
        text = json.dumps(self.spec)
        for ref in sorted(set(re.findall(r'"#/components/schemas/([^"]+)"', text))):
            if ref not in self.components:
                raise SystemExit(f"Dangling reference: {ref}")


# --------------------------------------------------------------------------------------
# API v4
# --------------------------------------------------------------------------------------
#
# v4 only covers user authentication, account and lists. Its official spec has the same
# defects as the v3 one, plus a few of its own (fixed in `fix_v4_paths`).

def _ref(name):
    return {"$ref": f"#/components/schemas/{name}"}


_V4_ITEMS = {"type": "array", "items": _ref("ListItem")}
_V4_ITEMS_WITH_COMMENT = {"type": "array", "items": _ref("ListItemComment")}

V4 = {
    "OPERATION_ID_FIXES": {},
    "TAGS": [("account-", "Account"), ("auth-", "Auth"), ("list-", "Lists")],
    "STRING_PATH_PARAMS": {"account_object_id"},
    "QUERY_PARAM_TYPES": {},
    "REQUEST_BODIES": {
        "auth-create-request-token": ("RequestTokenBody", {
            "type": "object", "properties": {"redirect_to": {"type": "string"}}}),
        "auth-create-access-token": ("AccessTokenBody", {
            "type": "object", "required": ["request_token"], "properties": {"request_token": {"type": "string"}}}),
        "auth-logout": ("LogoutBody", {
            "type": "object", "required": ["access_token"], "properties": {"access_token": {"type": "string"}}}),
        "list-create": ("ListCreateBody", {
            "type": "object", "required": ["name", "iso_639_1"],
            "properties": {"name": {"type": "string"}, "iso_639_1": {"type": "string"},
                           "iso_3166_1": {"type": "string"}, "description": {"type": "string"},
                           "public": {"type": "boolean"}}}),
        "list-update": ("ListUpdateBody", {
            "type": "object",
            "properties": {"name": {"type": "string"}, "description": {"type": "string"},
                           "public": {"type": "boolean"}, "sort_by": {"type": "string"}}}),
        "list-add-items": ("ListItemsBody", {
            "type": "object", "required": ["items"], "properties": {"items": _V4_ITEMS}}),
        "list-remove-items": ("ListItemsBody", {
            "type": "object", "required": ["items"], "properties": {"items": _V4_ITEMS}}),
        "list-update-items": ("ListItemCommentsBody", {
            "type": "object", "required": ["items"], "properties": {"items": _V4_ITEMS_WITH_COMMENT}}),
    },
    "RESPONSE_NAMES": {
        "auth-create-request-token": "RequestToken",
        "auth-create-access-token": "AccessToken",
        "auth-logout": "StatusResponse",
        "list-update": "StatusResponse",
        "list-delete": "StatusResponse",
        "list-clear": "ListModified",
        "list-add-items": "ListItemsResults",
        "list-remove-items": "ListItemsResults",
        "list-update-items": "ListItemsResults",
    },
    "RESPONSE_SCHEMAS": {},
    "RESPONSE_ITEM_NAMES": {},
    "APPEND_TO_RESPONSE": {},
    "EXTRA_COMPONENTS": {
        "MediaType": {"type": "string", "enum": ["movie", "tv"]},
        "ListItem": {
            "type": "object", "required": ["media_type", "media_id"],
            "properties": {"media_type": _ref("MediaType"), "media_id": {"type": "integer", "format": "int32"}}},
        "ListItemComment": {
            "type": "object", "required": ["media_type", "media_id"],
            "properties": {"media_type": _ref("MediaType"), "media_id": {"type": "integer", "format": "int32"},
                           "comment": {"type": "string"}}},
    },
    "MODEL_FIELD_TYPES": {
        # Comment of each item (`null` when there is none).
        ("ListDetails", "comments"): {"type": "object", "additionalProperties": {}},
        ("ListDetails", "object_ids"): {"type": "object", "additionalProperties": {"type": "string"}},
        ("AccountRating", "value"): NUMBER,
    },
    "PAGE_OVERRIDES": {"list-details": "ListDetails"},
    "SHAPE_RULES": [
        ("MediaListItem", lambda k, c: c[0] == "list-details" and c[1] == "results"),
        ("ListAuthor", lambda k, c: c[1] == "created_by" and "username" in k),
        ("ListSummary", lambda k, c: has(k, "number_of_items", "account_object_id")),
        ("ListItemResult", lambda k, c: k == {"media_type", "media_id", "success"}),
        ("AccountRating", lambda k, c: c[1] == "account_rating"),
    ] + SHAPE_RULES,
}


def fix_v4_paths(spec):
    paths = spec["paths"]
    # A ReadMe page exported as an operation.
    paths.pop("/", None)
    # List deletion is documented on `/4/{list_id}` instead of `/4/list/{list_id}`.
    if "/4/{list_id}" in paths:
        paths.setdefault("/4/list/{list_id}", {}).update(paths.pop("/4/{list_id}"))
    # `list_id` path parameter missing on `PUT /4/list/{list_id}/items`.
    op = paths["/4/list/{list_id}/items"]["put"]
    if not any(p["name"] == "list_id" for p in op.get("parameters", [])):
        op["parameters"] = [{"name": "list_id", "in": "path", "required": True,
                             "schema": {"type": "integer", "format": "int32"}}] + op.get("parameters", [])


def use_v4(spec):
    globals().update(V4)
    fix_v4_paths(spec)


def main():
    args = sys.argv[1:]
    v4 = "--v4" in args
    src, dst = [a for a in args if a != "--v4"]
    with open(src) as f:
        spec = json.load(f)
    if v4:
        use_v4(spec)
    patcher = Patcher(spec)
    patched = patcher.run()
    with open(dst, "w") as f:
        json.dump(patched, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for w in patcher.warnings:
        print("warning:", w, file=sys.stderr)
    print(f"{len(patcher.components)} models, "
          f"{sum(1 for p in patched['paths'].values() for o in p.values() if isinstance(o, dict))} operations",
          file=sys.stderr)


if __name__ == "__main__":
    main()
