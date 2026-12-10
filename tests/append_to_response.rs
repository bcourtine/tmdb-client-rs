//! Details with every `append_to_response` field, on varied entities (TMDB_API_KEY must be set).
#![cfg(feature = "blocking")]

use tmdb_client::apis::collections_api::*;
use tmdb_client::apis::configuration::Configuration;
use tmdb_client::apis::movies_api::*;
use tmdb_client::apis::people_api::*;
use tmdb_client::apis::tv_episodes_api::*;
use tmdb_client::apis::tv_seasons_api::*;
use tmdb_client::apis::tv_series_api::*;

fn configuration() -> Configuration {
    Configuration::from_env()
}

fn append(fields: &str) -> Option<String> {
    Some(fields.to_string())
}

const MOVIE_APPEND: &str = "alternative_titles,changes,credits,external_ids,images,keywords,lists,\
    recommendations,release_dates,reviews,similar,translations,videos,watch/providers";

#[test]
fn movie_details_with_all_appended_fields() {
    // Avatar (revenue > i32::MAX), Fight Club, a movie of a collection, a recent movie.
    for movie_id in [19995, 550, 11, 299534, 693134] {
        let movie = movie_details(
            &configuration(),
            MovieDetailsParams {
                movie_id,
                append_to_response: append(MOVIE_APPEND),
                ..Default::default()
            },
        )
        .unwrap_or_else(|e| panic!("movie {movie_id}: {e:?}"));
        assert_eq!(movie.id, Some(movie_id));
        assert!(movie
            .credits
            .and_then(|c| c.cast)
            .is_some_and(|c| !c.is_empty()));
        assert!(movie.videos.is_some());
        assert!(movie.watch_providers.is_some());
        assert!(movie.similar.and_then(|p| p.results).is_some());
    }
    let avatar = movie_details(
        &configuration(),
        MovieDetailsParams {
            movie_id: 19995,
            ..Default::default()
        },
    )
    .unwrap();
    assert!(avatar.revenue.unwrap() > i64::from(i32::MAX));
    assert!(avatar.belongs_to_collection.is_some());
}

const TV_APPEND: &str = "aggregate_credits,alternative_titles,changes,content_ratings,credits,episode_groups,\
    external_ids,images,keywords,lists,recommendations,reviews,screened_theatrically,similar,translations,videos,\
    watch/providers";

#[test]
fn tv_series_details_with_all_appended_fields() {
    // Game of Thrones, Breaking Bad, a running show, an anime.
    for series_id in [1399, 1396, 94997, 37854] {
        let tv = tv_series_details(
            &configuration(),
            TvSeriesDetailsParams {
                series_id,
                append_to_response: append(TV_APPEND),
                ..Default::default()
            },
        )
        .unwrap_or_else(|e| panic!("tv {series_id}: {e:?}"));
        assert_eq!(tv.id, Some(series_id));
        assert!(tv.seasons.is_some_and(|s| !s.is_empty()));
        assert!(tv
            .aggregate_credits
            .and_then(|c| c.cast)
            .is_some_and(|c| !c.is_empty()));
        assert!(tv.content_ratings.is_some());
    }
}

#[test]
fn tv_season_and_episode_details_with_all_appended_fields() {
    let season = tv_season_details(
        &configuration(),
        TvSeasonDetailsParams {
            series_id: 1399,
            season_number: 1,
            append_to_response: append(
                "aggregate_credits,credits,external_ids,images,translations,videos,watch/providers",
            ),
            ..Default::default()
        },
    )
    .unwrap();
    assert_eq!(season.episodes.map(|e| e.len()), Some(10));
    assert!(season.aggregate_credits.is_some());

    let episode = tv_episode_details(
        &configuration(),
        TvEpisodeDetailsParams {
            series_id: 1399,
            season_number: 1,
            episode_number: 1,
            append_to_response: append("credits,external_ids,images,translations,videos"),
            ..Default::default()
        },
    )
    .unwrap();
    assert_eq!(episode.episode_number, Some(1));
    assert!(episode.credits.and_then(|c| c.guest_stars).is_some());
}

#[test]
fn person_details_with_all_appended_fields() {
    // Brad Pitt, Robin Williams (deathday), Hayao Miyazaki.
    for person_id in [287, 2157, 608] {
        let person = person_details(
            &configuration(),
            PersonDetailsParams {
                person_id,
                append_to_response: append(
                    "changes,combined_credits,external_ids,images,movie_credits,tagged_images,translations,tv_credits",
                ),
                ..Default::default()
            },
        )
        .unwrap_or_else(|e| panic!("person {person_id}: {e:?}"));
        assert!(person.combined_credits.and_then(|c| c.cast).is_some());
    }
}

#[test]
fn collection_parts_are_movies() {
    let collection = collection_details(
        &configuration(),
        CollectionDetailsParams {
            collection_id: 10,
            ..Default::default()
        },
    )
    .unwrap();
    let parts = collection.parts.unwrap();
    assert!(!parts.is_empty());
    assert!(parts.iter().all(|m| m.title.is_some()));
}
