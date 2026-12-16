# \TvEpisodesApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**tv_episode_account_states**](TvEpisodesApi.md#tv_episode_account_states) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/account_states | Account States
[**tv_episode_add_rating**](TvEpisodesApi.md#tv_episode_add_rating) | **POST** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating | Add Rating
[**tv_episode_changes_by_id**](TvEpisodesApi.md#tv_episode_changes_by_id) | **GET** /3/tv/episode/{episode_id}/changes | Changes
[**tv_episode_credits**](TvEpisodesApi.md#tv_episode_credits) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/credits | Credits
[**tv_episode_delete_rating**](TvEpisodesApi.md#tv_episode_delete_rating) | **DELETE** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating | Delete Rating
[**tv_episode_details**](TvEpisodesApi.md#tv_episode_details) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number} | Details
[**tv_episode_external_ids**](TvEpisodesApi.md#tv_episode_external_ids) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/external_ids | External IDs
[**tv_episode_images**](TvEpisodesApi.md#tv_episode_images) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/images | Images
[**tv_episode_translations**](TvEpisodesApi.md#tv_episode_translations) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/translations | Translations
[**tv_episode_videos**](TvEpisodesApi.md#tv_episode_videos) | **GET** /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/videos | Videos



## tv_episode_account_states

> models::AccountStates tv_episode_account_states(series_id, season_number, episode_number, session_id, guest_session_id)
Account States

Get the rating, watchlist and favourite status.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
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


## tv_episode_add_rating

> models::StatusResponse tv_episode_add_rating(series_id, season_number, episode_number, rating_body, guest_session_id, session_id)
Add Rating

Rate a TV episode and save it to your rated list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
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


## tv_episode_changes_by_id

> models::Changes tv_episode_changes_by_id(episode_id)
Changes

Get the recent changes for a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**episode_id** | **i32** |  | [required] |

### Return type

[**models::Changes**](Changes.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_episode_credits

> models::Credits tv_episode_credits(series_id, season_number, episode_number, language)
Credits



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::Credits**](Credits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_episode_delete_rating

> models::StatusResponse tv_episode_delete_rating(series_id, season_number, episode_number, guest_session_id, session_id)
Delete Rating

Delete your rating on a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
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


## tv_episode_details

> models::TvEpisodeDetails tv_episode_details(series_id, season_number, episode_number, append_to_response, language, include_image_language)
Details

Query the details of a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
**append_to_response** | Option<**String**> | comma separated list of endpoints within this namespace, 20 items max |  |
**language** | Option<**String**> |  |  |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |

### Return type

[**models::TvEpisodeDetails**](TvEpisodeDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_episode_external_ids

> models::ExternalIds tv_episode_external_ids(series_id, season_number, episode_number)
External IDs

Get a list of external IDs that have been added to a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |

### Return type

[**models::ExternalIds**](ExternalIds.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_episode_images

> models::Images tv_episode_images(series_id, season_number, episode_number, include_image_language, language)
Images

Get the images that belong to a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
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


## tv_episode_translations

> models::Translations tv_episode_translations(series_id, season_number, episode_number)
Translations

Get the translations that have been added to a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## tv_episode_videos

> models::Videos tv_episode_videos(series_id, season_number, episode_number, include_video_language, language)
Videos

Get the videos that belong to a TV episode.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**series_id** | **i32** |  | [required] |
**season_number** | **i32** |  | [required] |
**episode_number** | **i32** |  | [required] |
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

