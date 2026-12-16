# \MoviesApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**movie_account_states**](MoviesApi.md#movie_account_states) | **GET** /3/movie/{movie_id}/account_states | Account States
[**movie_add_rating**](MoviesApi.md#movie_add_rating) | **POST** /3/movie/{movie_id}/rating | Add Rating
[**movie_alternative_titles**](MoviesApi.md#movie_alternative_titles) | **GET** /3/movie/{movie_id}/alternative_titles | Alternative Titles
[**movie_changes**](MoviesApi.md#movie_changes) | **GET** /3/movie/{movie_id}/changes | Changes
[**movie_credits**](MoviesApi.md#movie_credits) | **GET** /3/movie/{movie_id}/credits | Credits
[**movie_delete_rating**](MoviesApi.md#movie_delete_rating) | **DELETE** /3/movie/{movie_id}/rating | Delete Rating
[**movie_details**](MoviesApi.md#movie_details) | **GET** /3/movie/{movie_id} | Details
[**movie_external_ids**](MoviesApi.md#movie_external_ids) | **GET** /3/movie/{movie_id}/external_ids | External IDs
[**movie_images**](MoviesApi.md#movie_images) | **GET** /3/movie/{movie_id}/images | Images
[**movie_keywords**](MoviesApi.md#movie_keywords) | **GET** /3/movie/{movie_id}/keywords | Keywords
[**movie_latest_id**](MoviesApi.md#movie_latest_id) | **GET** /3/movie/latest | Latest
[**movie_lists**](MoviesApi.md#movie_lists) | **GET** /3/movie/{movie_id}/lists | Lists
[**movie_now_playing_list**](MoviesApi.md#movie_now_playing_list) | **GET** /3/movie/now_playing | Now Playing
[**movie_popular_list**](MoviesApi.md#movie_popular_list) | **GET** /3/movie/popular | Popular
[**movie_recommendations**](MoviesApi.md#movie_recommendations) | **GET** /3/movie/{movie_id}/recommendations | Recommendations
[**movie_release_dates**](MoviesApi.md#movie_release_dates) | **GET** /3/movie/{movie_id}/release_dates | Release Dates
[**movie_reviews**](MoviesApi.md#movie_reviews) | **GET** /3/movie/{movie_id}/reviews | Reviews
[**movie_similar**](MoviesApi.md#movie_similar) | **GET** /3/movie/{movie_id}/similar | Similar
[**movie_top_rated_list**](MoviesApi.md#movie_top_rated_list) | **GET** /3/movie/top_rated | Top Rated
[**movie_translations**](MoviesApi.md#movie_translations) | **GET** /3/movie/{movie_id}/translations | Translations
[**movie_upcoming_list**](MoviesApi.md#movie_upcoming_list) | **GET** /3/movie/upcoming | Upcoming
[**movie_videos**](MoviesApi.md#movie_videos) | **GET** /3/movie/{movie_id}/videos | Videos
[**movie_watch_providers**](MoviesApi.md#movie_watch_providers) | **GET** /3/movie/{movie_id}/watch/providers | Watch Providers



## movie_account_states

> models::AccountStates movie_account_states(movie_id, session_id, guest_session_id)
Account States

Get the rating, watchlist and favourite status of an account.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**session_id** | Option<**String**> |  |  |
**guest_session_id** | Option<**String**> |  |  |

### Return type

[**models::AccountStates**](AccountStates.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_add_rating

> models::StatusResponse movie_add_rating(movie_id, rating_body, guest_session_id, session_id)
Add Rating

Rate a movie and save it to your rated list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**rating_body** | [**RatingBody**](RatingBody.md) |  | [required] |
**guest_session_id** | Option<**String**> |  |  |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_alternative_titles

> models::MovieAlternativeTitles movie_alternative_titles(movie_id, country)
Alternative Titles

Get the alternative titles for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**country** | Option<**String**> | specify a ISO-3166-1 value to filter the results |  |

### Return type

[**models::MovieAlternativeTitles**](MovieAlternativeTitles.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_changes

> models::Changes movie_changes(movie_id, end_date, page, start_date)
Changes

Get the recent changes for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**end_date** | Option<**chrono::NaiveDate**> |  |  |
**page** | Option<**i32**> |  |  |
**start_date** | Option<**chrono::NaiveDate**> |  |  |

### Return type

[**models::Changes**](Changes.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_credits

> models::Credits movie_credits(movie_id, language)
Credits



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::Credits**](Credits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_delete_rating

> models::StatusResponse movie_delete_rating(movie_id, guest_session_id, session_id)
Delete Rating

Delete a user rating.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**guest_session_id** | Option<**String**> |  |  |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_details

> models::MovieDetails movie_details(movie_id, append_to_response, language, include_image_language)
Details

Get the top level details of a movie by ID.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**append_to_response** | Option<**String**> | comma separated list of endpoints within this namespace, 20 items max |  |
**language** | Option<**String**> |  |  |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |

### Return type

[**models::MovieDetails**](MovieDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_external_ids

> models::ExternalIds movie_external_ids(movie_id)
External IDs



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |

### Return type

[**models::ExternalIds**](ExternalIds.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_images

> models::Images movie_images(movie_id, include_image_language, language)
Images

Get the images that belong to a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::Images**](Images.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_keywords

> models::MovieKeywords movie_keywords(movie_id)
Keywords



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |

### Return type

[**models::MovieKeywords**](MovieKeywords.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_latest_id

> models::MovieDetails movie_latest_id()
Latest

Get the newest movie ID.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::MovieDetails**](MovieDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_lists

> models::ListPage movie_lists(movie_id, language, page)
Lists

Get the lists that a movie has been added to.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::ListPage**](ListPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_now_playing_list

> models::MoviePage movie_now_playing_list(language, page, region)
Now Playing

Get a list of movies that are currently in theatres.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> | ISO-3166-1 code |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_popular_list

> models::MoviePage movie_popular_list(language, page, region)
Popular

Get a list of movies ordered by popularity.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> | ISO-3166-1 code |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_recommendations

> models::MoviePage movie_recommendations(movie_id, language, page)
Recommendations



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_release_dates

> models::MovieReleaseDates movie_release_dates(movie_id)
Release Dates

Get the release dates and certifications for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |

### Return type

[**models::MovieReleaseDates**](MovieReleaseDates.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_reviews

> models::ReviewPage movie_reviews(movie_id, language, page)
Reviews

Get the user reviews for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::ReviewPage**](ReviewPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_similar

> models::MoviePage movie_similar(movie_id, language, page)
Similar

Get the similar movies based on genres and keywords.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_top_rated_list

> models::MoviePage movie_top_rated_list(language, page, region)
Top Rated

Get a list of movies ordered by rating.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> | ISO-3166-1 code |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_translations

> models::Translations movie_translations(movie_id)
Translations

Get the translations for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_upcoming_list

> models::MoviePage movie_upcoming_list(language, page, region)
Upcoming

Get a list of movies that are being released soon.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> | ISO-3166-1 code |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_videos

> models::Videos movie_videos(movie_id, language)
Videos



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::Videos**](Videos.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## movie_watch_providers

> models::WatchProviderResults movie_watch_providers(movie_id)
Watch Providers

Get the list of streaming providers we have for a movie.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**movie_id** | **i32** |  | [required] |

### Return type

[**models::WatchProviderResults**](WatchProviderResults.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

