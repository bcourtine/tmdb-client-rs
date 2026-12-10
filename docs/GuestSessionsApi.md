# \GuestSessionsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**guest_session_rated_movies**](GuestSessionsApi.md#guest_session_rated_movies) | **GET** /3/guest_session/{guest_session_id}/rated/movies | Rated Movies
[**guest_session_rated_tv**](GuestSessionsApi.md#guest_session_rated_tv) | **GET** /3/guest_session/{guest_session_id}/rated/tv | Rated TV
[**guest_session_rated_tv_episodes**](GuestSessionsApi.md#guest_session_rated_tv_episodes) | **GET** /3/guest_session/{guest_session_id}/rated/tv/episodes | Rated TV Episodes



## guest_session_rated_movies

> models::MoviePage guest_session_rated_movies(guest_session_id, language, page, sort_by)
Rated Movies

Get the rated movies for a guest session.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**guest_session_id** | **String** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## guest_session_rated_tv

> models::TvPage guest_session_rated_tv(guest_session_id, language, page, sort_by)
Rated TV

Get the rated TV shows for a guest session.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**guest_session_id** | **String** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## guest_session_rated_tv_episodes

> models::EpisodePage guest_session_rated_tv_episodes(guest_session_id, language, page, sort_by)
Rated TV Episodes

Get the rated TV episodes for a guest session.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**guest_session_id** | **String** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::EpisodePage**](EpisodePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

