# \TvSeasonsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**tv_season_account_states**](TvSeasonsApi.md#tv_season_account_states) | **GET** /3/tv/{series_id}/season/{season_number}/account_states | Account States
[**tv_season_aggregate_credits**](TvSeasonsApi.md#tv_season_aggregate_credits) | **GET** /3/tv/{series_id}/season/{season_number}/aggregate_credits | Aggregate Credits
[**tv_season_changes_by_id**](TvSeasonsApi.md#tv_season_changes_by_id) | **GET** /3/tv/season/{season_id}/changes | Changes
[**tv_season_credits**](TvSeasonsApi.md#tv_season_credits) | **GET** /3/tv/{series_id}/season/{season_number}/credits | Credits
[**tv_season_details**](TvSeasonsApi.md#tv_season_details) | **GET** /3/tv/{series_id}/season/{season_number} | Details
[**tv_season_external_ids**](TvSeasonsApi.md#tv_season_external_ids) | **GET** /3/tv/{series_id}/season/{season_number}/external_ids | External IDs
[**tv_season_images**](TvSeasonsApi.md#tv_season_images) | **GET** /3/tv/{series_id}/season/{season_number}/images | Images
[**tv_season_translations**](TvSeasonsApi.md#tv_season_translations) | **GET** /3/tv/{series_id}/season/{season_number}/translations | Translations
[**tv_season_videos**](TvSeasonsApi.md#tv_season_videos) | **GET** /3/tv/{series_id}/season/{season_number}/videos | Videos
[**tv_season_watch_providers**](TvSeasonsApi.md#tv_season_watch_providers) | **GET** /3/tv/{series_id}/season/{season_number}/watch/providers | Watch Providers



## tv_season_account_states

> models::TvSeasonAccountStates tv_season_account_states(series_id, season_number, session_id, guest_session_id)
Account States

Get the rating, watchlist and favourite status.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**session_id** | Option<**String**> |  |  |
**guest_session_id** | Option<**String**> |  |  |

### Return type

[**models::TvSeasonAccountStates**](TvSeasonAccountStates.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_aggregate_credits

> models::AggregateCredits tv_season_aggregate_credits(series_id, season_number, language)
Aggregate Credits

Get the aggregate credits (cast and crew) that have been added to a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::AggregateCredits**](AggregateCredits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_changes_by_id

> models::Changes tv_season_changes_by_id(season_id, end_date, page, start_date)
Changes

Get the recent changes for a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**season_id** | **i32** |  | [required] |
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


## tv_season_credits

> models::Credits tv_season_credits(series_id, season_number, language)
Credits



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::Credits**](Credits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_details

> models::TvSeasonDetails tv_season_details(series_id, season_number, append_to_response, language, include_image_language)
Details

Query the details of a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**append_to_response** | Option<**String**> | comma separated list of endpoints within this namespace, 20 items max |  |
**language** | Option<**String**> |  |  |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |

### Return type

[**models::TvSeasonDetails**](TvSeasonDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_external_ids

> models::ExternalIds tv_season_external_ids(series_id, season_number)
External IDs

Get a list of external IDs that have been added to a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |

### Return type

[**models::ExternalIds**](ExternalIds.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_images

> models::Images tv_season_images(series_id, season_number, include_image_language, language)
Images

Get the images that belong to a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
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


## tv_season_translations

> models::Translations tv_season_translations(series_id, season_number)
Translations

Get the translations for a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_season_videos

> models::Videos tv_season_videos(series_id, season_number, include_video_language, language)
Videos

Get the videos that belong to a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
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


## tv_season_watch_providers

> models::WatchProviderResults tv_season_watch_providers(series_id, season_number, language)
Watch Providers

Get the list of streaming providers we have for a TV season.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::WatchProviderResults**](WatchProviderResults.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

