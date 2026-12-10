//! API v4 endpoints needing a bearer token. Skipped (with a message) when the tokens are not set:
//!
//! - `TMDB_ACCESS_TOKEN`: API read access token of the application (auth endpoints);
//! - `TMDB_V4_USER_ACCESS_TOKEN` and `TMDB_V4_ACCOUNT_ID`: access token and account object id of a test
//!   user (account endpoints, list lifecycle). The list tests create a temporary list and delete it.
#![cfg(feature = "blocking")]

use tmdb_client::v4::apis::account_api::*;
use tmdb_client::v4::apis::auth_api::*;
use tmdb_client::v4::apis::configuration::Configuration;
use tmdb_client::v4::apis::lists_api::*;
use tmdb_client::v4::models::{
    ListCreateBody, ListItem, ListItemsBody, ListUpdateBody, MediaType, RequestTokenBody,
};

fn env(name: &str) -> Option<String> {
    std::env::var(name).ok().filter(|v| !v.is_empty())
}

fn read_access_token() -> Option<Configuration> {
    let token = env("TMDB_ACCESS_TOKEN");
    if token.is_none() {
        eprintln!("TMDB_ACCESS_TOKEN not set: test skipped");
    }
    token.map(Configuration::with_bearer_token)
}

fn user() -> Option<(Configuration, String)> {
    match (env("TMDB_V4_USER_ACCESS_TOKEN"), env("TMDB_V4_ACCOUNT_ID")) {
        (Some(token), Some(account)) => Some((Configuration::with_bearer_token(token), account)),
        _ => {
            eprintln!("TMDB_V4_USER_ACCESS_TOKEN / TMDB_V4_ACCOUNT_ID not set: test skipped");
            None
        }
    }
}

#[test]
fn request_token_can_be_created() {
    let Some(configuration) = read_access_token() else {
        return;
    };
    let token = auth_create_request_token(
        &configuration,
        AuthCreateRequestTokenParams {
            request_token_body: RequestTokenBody { redirect_to: None },
        },
    )
    .unwrap();
    assert_eq!(token.success, Some(true));
    assert!(token.request_token.is_some());
}

#[test]
fn account_endpoints_work() {
    let Some((configuration, account)) = user() else {
        return;
    };
    let id = || account.clone();
    account_lists(
        &configuration,
        AccountListsParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_favorite_movies(
        &configuration,
        AccountFavoriteMoviesParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_favorite_tv(
        &configuration,
        AccountFavoriteTvParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_rated_movies(
        &configuration,
        AccountRatedMoviesParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_rated_tv(
        &configuration,
        AccountRatedTvParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_movie_watchlist(
        &configuration,
        AccountMovieWatchlistParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_tv_watchlist(
        &configuration,
        AccountTvWatchlistParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_movie_recommendations(
        &configuration,
        AccountMovieRecommendationsParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
    account_tv_recommendations(
        &configuration,
        AccountTvRecommendationsParams {
            account_object_id: id(),
            ..Default::default()
        },
    )
    .unwrap();
}

#[test]
fn list_lifecycle() {
    let Some((configuration, _)) = user() else {
        return;
    };
    let item = |media_type: MediaType, media_id: i32| ListItem {
        media_type,
        media_id,
    };

    let created = list_create(
        &configuration,
        ListCreateParams {
            list_create_body: ListCreateBody {
                name: "tmdb_client integration test".to_string(),
                iso_639_1: "en".to_string(),
                public: Some(false),
                ..Default::default()
            },
        },
    )
    .unwrap();
    let list_id = created.id.expect("created list id");

    // Delete the list even if an assertion fails.
    struct Cleanup<'a>(&'a Configuration, i32);
    impl Drop for Cleanup<'_> {
        fn drop(&mut self) {
            let _ = list_delete(self.0, ListDeleteParams { list_id: self.1 });
        }
    }
    let _cleanup = Cleanup(&configuration, list_id);

    let items = ListItemsBody {
        items: vec![item(MediaType::Movie, 550), item(MediaType::Tv, 1399)],
    };
    let added = list_add_items(
        &configuration,
        ListAddItemsParams {
            list_id,
            list_items_body: items.clone(),
        },
    )
    .unwrap();
    assert_eq!(added.results.map(|r| r.len()), Some(2));

    list_item_status(
        &configuration,
        ListItemStatusParams {
            list_id,
            media_id: 550,
            media_type: "movie".to_string(),
        },
    )
    .unwrap();

    list_update(
        &configuration,
        ListUpdateParams {
            list_id,
            list_update_body: ListUpdateBody {
                description: Some("Updated".to_string()),
                ..Default::default()
            },
        },
    )
    .unwrap();

    let details = list_details(
        &configuration,
        ListDetailsParams {
            list_id,
            ..Default::default()
        },
    )
    .unwrap();
    assert_eq!(details.results.map(|r| r.len()), Some(2));

    list_remove_items(
        &configuration,
        ListRemoveItemsParams {
            list_id,
            list_items_body: ListItemsBody {
                items: vec![item(MediaType::Tv, 1399)],
            },
        },
    )
    .unwrap();
    list_clear(&configuration, ListClearParams { list_id }).unwrap();
}
