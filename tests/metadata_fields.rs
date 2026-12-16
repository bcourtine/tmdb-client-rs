use tmdb_client::models::MediaPage;

#[test]
fn multi_search_keeps_first_air_date_for_tv_results() {
    let page: MediaPage = serde_json::from_str(
        r#"{
            "results": [
                {"media_type": "tv", "name": "Star Trek", "first_air_date": "1966-09-08"},
                {"media_type": "movie", "title": "Star Trek", "release_date": "2009-05-06"},
                {"media_type": "tv", "name": "Unaired", "first_air_date": null}
            ]
        }"#,
    )
    .unwrap();

    let results = page.results.unwrap();
    assert_eq!(results[0].first_air_date.as_deref(), Some("1966-09-08"));
    assert_eq!(results[1].first_air_date, None);
    assert_eq!(results[2].first_air_date, None);
}

#[cfg(feature = "blocking")]
#[test]
fn movie_details_forwards_the_language_filter_for_appended_images() {
    use std::collections::BTreeMap;
    use std::io::{BufRead, BufReader, Write};
    use std::net::TcpListener;
    use std::thread;
    use std::time::Duration;
    use tmdb_client::apis::configuration::{Client, Configuration};
    use tmdb_client::apis::movies_api::{movie_details, MovieDetailsParams};

    let timeout = Duration::from_secs(5);
    let listener = TcpListener::bind("127.0.0.1:0").unwrap();
    let address = listener.local_addr().unwrap();

    let server = thread::spawn(move || {
        let (mut stream, _) = listener.accept().unwrap();
        stream.set_read_timeout(Some(timeout)).unwrap();
        let mut lines = BufReader::new(&mut stream).lines();
        let request_line = lines.next().unwrap().unwrap();
        for line in lines {
            if line.unwrap().is_empty() {
                break;
            }
        }
        stream
            .write_all(
                b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: 2\r\nConnection: close\r\n\r\n{}",
            )
            .unwrap();
        request_line
    });

    let configuration = Configuration {
        base_path: format!("http://{address}"),
        client: Client::builder()
            .no_proxy()
            .timeout(timeout)
            .build()
            .unwrap(),
        ..Configuration::default()
    };
    movie_details(
        &configuration,
        MovieDetailsParams {
            movie_id: 550,
            append_to_response: Some("images".into()),
            include_image_language: Some("fr,null".into()),
            ..Default::default()
        },
    )
    .unwrap();

    let request_line = server.join().unwrap();
    let target = request_line.split_whitespace().nth(1).unwrap();
    let url = reqwest::Url::parse(&format!("http://{address}{target}")).unwrap();
    assert_eq!(url.path(), "/3/movie/550");
    let query: BTreeMap<_, _> = url.query_pairs().collect();
    assert_eq!(query["include_image_language"], "fr,null");
    assert_eq!(query["append_to_response"], "images");
}
