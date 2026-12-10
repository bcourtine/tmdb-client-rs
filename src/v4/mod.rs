//! TMDB API v4: user authentication, account and lists.
//!
//! The v4 API does not replace the v3 one: it only covers user authentication (access tokens),
//! the user account (favorites, ratings, watchlist, recommendations, lists) and lists (mixed movies
//! and TV shows, with comments). Everything else (movies, TV shows, people, search...) is in API v3.
//!
//! Authentication:
//! - public data (e.g. details of a public list) is available with a v3 API key or the API read access token;
//! - creating a user access token needs the API read access token (`Configuration::with_bearer_token`);
//! - account endpoints and list modifications need a user access token (`Configuration::with_bearer_token`).
//!
//! ```no_run
//! # #[cfg(feature = "blocking")]
//! # fn main() -> Result<(), Box<dyn std::error::Error>> {
//! use tmdb_client::v4::apis::configuration::Configuration;
//! use tmdb_client::v4::apis::lists_api::{list_details, ListDetailsParams};
//!
//! let configuration = Configuration::from_env(); // reads TMDB_ACCESS_TOKEN or TMDB_API_KEY
//! let list = list_details(&configuration, ListDetailsParams { list_id: 1, ..Default::default() })?;
//! println!("{:?}: {:?} items", list.name, list.item_count);
//! # Ok(())
//! # }
//! # #[cfg(not(feature = "blocking"))]
//! # fn main() {}
//! ```

// Generated modules: clippy lints are not applied to generated code.
#[allow(clippy::all)]
pub mod models;

#[cfg(feature = "blocking")]
#[allow(clippy::all)]
pub mod apis;

#[cfg(feature = "async")]
#[allow(clippy::all)]
pub mod async_apis;
