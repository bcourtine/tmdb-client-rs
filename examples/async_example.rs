//! Example of using the async TMDB API client.
//!
//! Run with:
//! ```bash
//! export TMDB_API_KEY="your_api_key_here"
//! cargo run --example async_example --no-default-features --features "async,native-tls"
//! ```

#[cfg(feature = "async")]
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    use tmdb_client::async_apis::configuration::Configuration;
    use tmdb_client::async_apis::movies_api::{movie_details, movie_popular_list, MovieDetailsParams, MoviePopularListParams};
    use tmdb_client::async_apis::search_api::{search_movie, SearchMovieParams};

    // Reads the TMDB_API_KEY environment variable.
    let configuration = Configuration::from_env();

    // Popular movies.
    let popular = movie_popular_list(&configuration, MoviePopularListParams { page: Some(1), ..Default::default() }).await?;
    let results = popular.results.unwrap_or_default();
    println!("{} popular movies on page 1", results.len());
    if let Some(first) = results.first() {
        println!("  Top movie: {}", first.title.as_deref().unwrap_or("Unknown"));
    }

    // Details of Fight Club, with its credits and videos in the same request.
    let movie = movie_details(
        &configuration,
        MovieDetailsParams { movie_id: 550, append_to_response: Some("credits,videos".to_string()), ..Default::default() },
    )
    .await?;
    println!("\n{} ({})", movie.title.unwrap_or_default(), movie.release_date.unwrap_or_default());
    println!("  Rating: {}", movie.vote_average.unwrap_or_default());
    let cast = movie.credits.and_then(|c| c.cast).unwrap_or_default();
    for actor in cast.iter().take(3) {
        println!("  {} as {}", actor.name.as_deref().unwrap_or("?"), actor.character.as_deref().unwrap_or("?"));
    }

    // Search.
    let search = search_movie(&configuration, SearchMovieParams { query: "Inception".to_string(), ..Default::default() }).await?;
    println!("\nSearch 'Inception':");
    for movie in search.results.unwrap_or_default().iter().take(5) {
        println!("  - {}", movie.title.as_deref().unwrap_or("Unknown"));
    }

    // Concurrent requests: Fight Club, Forrest Gump, Pulp Fiction.
    let futures = [550, 13, 680].map(|movie_id| {
        movie_details(&configuration, MovieDetailsParams { movie_id, ..Default::default() })
    });
    println!("\nFetched concurrently:");
    for movie in futures::future::join_all(futures).await {
        match movie {
            Ok(movie) => println!("  - {}", movie.title.unwrap_or_default()),
            Err(e) => println!("  - Error: {e}"),
        }
    }
    Ok(())
}

#[cfg(not(feature = "async"))]
fn main() {
    eprintln!("This example requires the 'async' feature.");
    eprintln!("Run with: cargo run --example async_example --features async");
    std::process::exit(1);
}
