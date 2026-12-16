# \TvSeriesApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**tv_series_account_states**](TvSeriesApi.md#tv_series_account_states) | **GET** /3/tv/{series_id}/account_states | Account States
[**tv_series_add_rating**](TvSeriesApi.md#tv_series_add_rating) | **POST** /3/tv/{series_id}/rating | Add Rating
[**tv_series_aggregate_credits**](TvSeriesApi.md#tv_series_aggregate_credits) | **GET** /3/tv/{series_id}/aggregate_credits | Aggregate Credits
[**tv_series_airing_today_list**](TvSeriesApi.md#tv_series_airing_today_list) | **GET** /3/tv/airing_today | Airing Today
[**tv_series_alternative_titles**](TvSeriesApi.md#tv_series_alternative_titles) | **GET** /3/tv/{series_id}/alternative_titles | Alternative Titles
[**tv_series_changes**](TvSeriesApi.md#tv_series_changes) | **GET** /3/tv/{series_id}/changes | Changes
[**tv_series_content_ratings**](TvSeriesApi.md#tv_series_content_ratings) | **GET** /3/tv/{series_id}/content_ratings | Content Ratings
[**tv_series_credits**](TvSeriesApi.md#tv_series_credits) | **GET** /3/tv/{series_id}/credits | Credits
[**tv_series_delete_rating**](TvSeriesApi.md#tv_series_delete_rating) | **DELETE** /3/tv/{series_id}/rating | Delete Rating
[**tv_series_details**](TvSeriesApi.md#tv_series_details) | **GET** /3/tv/{series_id} | Details
[**tv_series_episode_groups**](TvSeriesApi.md#tv_series_episode_groups) | **GET** /3/tv/{series_id}/episode_groups | Episode Groups
[**tv_series_external_ids**](TvSeriesApi.md#tv_series_external_ids) | **GET** /3/tv/{series_id}/external_ids | External IDs
[**tv_series_images**](TvSeriesApi.md#tv_series_images) | **GET** /3/tv/{series_id}/images | Images
[**tv_series_keywords**](TvSeriesApi.md#tv_series_keywords) | **GET** /3/tv/{series_id}/keywords | Keywords
[**tv_series_latest_id**](TvSeriesApi.md#tv_series_latest_id) | **GET** /3/tv/latest | Latest
[**tv_series_lists**](TvSeriesApi.md#tv_series_lists) | **GET** /3/tv/{series_id}/lists | Lists
[**tv_series_on_the_air_list**](TvSeriesApi.md#tv_series_on_the_air_list) | **GET** /3/tv/on_the_air | On The Air
[**tv_series_popular_list**](TvSeriesApi.md#tv_series_popular_list) | **GET** /3/tv/popular | Popular
[**tv_series_recommendations**](TvSeriesApi.md#tv_series_recommendations) | **GET** /3/tv/{series_id}/recommendations | Recommendations
[**tv_series_reviews**](TvSeriesApi.md#tv_series_reviews) | **GET** /3/tv/{series_id}/reviews | Reviews
[**tv_series_screened_theatrically**](TvSeriesApi.md#tv_series_screened_theatrically) | **GET** /3/tv/{series_id}/screened_theatrically | Screened Theatrically
[**tv_series_similar**](TvSeriesApi.md#tv_series_similar) | **GET** /3/tv/{series_id}/similar | Similar
[**tv_series_top_rated_list**](TvSeriesApi.md#tv_series_top_rated_list) | **GET** /3/tv/top_rated | Top Rated
[**tv_series_translations**](TvSeriesApi.md#tv_series_translations) | **GET** /3/tv/{series_id}/translations | Translations
[**tv_series_videos**](TvSeriesApi.md#tv_series_videos) | **GET** /3/tv/{series_id}/videos | Videos
[**tv_series_watch_providers**](TvSeriesApi.md#tv_series_watch_providers) | **GET** /3/tv/{series_id}/watch/providers | Watch Providers



## tv_series_account_states

> models::AccountStates tv_series_account_states(series_id, session_id, guest_session_id)
Account States

Get the rating, watchlist and favourite status.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_add_rating

> models::StatusResponse tv_series_add_rating(series_id, rating_body, guest_session_id, session_id)
Add Rating

Rate a TV show and save it to your rated list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_aggregate_credits

> models::AggregateCredits tv_series_aggregate_credits(series_id, language)
Aggregate Credits

Get the aggregate credits (cast and crew) that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::AggregateCredits**](AggregateCredits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_airing_today_list

> models::TvPage tv_series_airing_today_list(language, page, timezone)
Airing Today

Get a list of TV shows airing today.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**timezone** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_alternative_titles

> models::TvSeriesAlternativeTitles tv_series_alternative_titles(series_id)
Alternative Titles

Get the alternative titles that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::TvSeriesAlternativeTitles**](TvSeriesAlternativeTitles.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_changes

> models::Changes tv_series_changes(series_id, end_date, page, start_date)
Changes

Get the recent changes for a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_content_ratings

> models::TvSeriesContentRatings tv_series_content_ratings(series_id)
Content Ratings

Get the content ratings that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::TvSeriesContentRatings**](TvSeriesContentRatings.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_credits

> models::Credits tv_series_credits(series_id, language)
Credits

Get the latest season credits of a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::Credits**](Credits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_delete_rating

> models::StatusResponse tv_series_delete_rating(series_id, guest_session_id, session_id)
Delete Rating



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_details

> models::TvSeriesDetails tv_series_details(series_id, append_to_response, language, include_image_language)
Details

Get the details of a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**append_to_response** | Option<**String**> | comma separated list of endpoints within this namespace, 20 items max |  |
**language** | Option<**String**> |  |  |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |

### Return type

[**models::TvSeriesDetails**](TvSeriesDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_episode_groups

> models::TvSeriesEpisodeGroups tv_series_episode_groups(series_id)
Episode Groups

Get the episode groups that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::TvSeriesEpisodeGroups**](TvSeriesEpisodeGroups.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_external_ids

> models::ExternalIds tv_series_external_ids(series_id)
External IDs

Get a list of external IDs that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::ExternalIds**](ExternalIds.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_images

> models::Images tv_series_images(series_id, include_image_language, language)
Images

Get the images that belong to a TV series.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_keywords

> models::TvSeriesKeywords tv_series_keywords(series_id)
Keywords

Get a list of keywords that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::TvSeriesKeywords**](TvSeriesKeywords.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_latest_id

> models::TvSeriesDetails tv_series_latest_id()
Latest

Get the newest TV show ID.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::TvSeriesDetails**](TvSeriesDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_lists

> models::ListPage tv_series_lists(series_id, language, page)
Lists

Get the lists that a TV series has been added to.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_on_the_air_list

> models::TvPage tv_series_on_the_air_list(language, page, timezone)
On The Air

Get a list of TV shows that air in the next 7 days.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**timezone** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_popular_list

> models::TvPage tv_series_popular_list(language, page)
Popular

Get a list of TV shows ordered by popularity.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_recommendations

> models::TvPage tv_series_recommendations(series_id, language, page)
Recommendations



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_reviews

> models::ReviewPage tv_series_reviews(series_id, language, page)
Reviews

Get the reviews that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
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


## tv_series_screened_theatrically

> models::TvSeriesScreenedTheatrically tv_series_screened_theatrically(series_id)
Screened Theatrically

Get the seasons and episodes that have screened theatrically.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::TvSeriesScreenedTheatrically**](TvSeriesScreenedTheatrically.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_similar

> models::TvPage tv_series_similar(series_id, language, page)
Similar

Get the similar TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_top_rated_list

> models::TvPage tv_series_top_rated_list(language, page)
Top Rated

Get a list of TV shows ordered by rating.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_translations

> models::Translations tv_series_translations(series_id)
Translations

Get the translations that have been added to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_videos

> models::Videos tv_series_videos(series_id, include_video_language, language)
Videos

Get the videos that belong to a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**include_video_language** | Option<**String**> | filter the list results by language, supports more than one value by using a comma |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::Videos**](Videos.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_series_watch_providers

> models::WatchProviderResults tv_series_watch_providers(series_id)
Watch Providers

Get the list of streaming providers we have for a TV show.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |

### Return type

[**models::WatchProviderResults**](WatchProviderResults.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

