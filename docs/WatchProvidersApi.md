# \WatchProvidersApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**watch_providers_available_regions**](WatchProvidersApi.md#watch_providers_available_regions) | **GET** /3/watch/providers/regions | Available Regions
[**watch_providers_movie_list**](WatchProvidersApi.md#watch_providers_movie_list) | **GET** /3/watch/providers/movie | Movie Providers
[**watch_providers_tv_list**](WatchProvidersApi.md#watch_providers_tv_list) | **GET** /3/watch/providers/tv | TV Providers



## watch_providers_available_regions

> models::WatchProvidersAvailableRegions watch_providers_available_regions(language)
Available Regions

Get the list of the countries we have watch provider (OTT/streaming) data for.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |

### Return type

[**models::WatchProvidersAvailableRegions**](WatchProvidersAvailableRegions.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## watch_providers_movie_list

> models::WatchProvidersMovieList watch_providers_movie_list(language, watch_region)
Movie Providers

Get the list of streaming providers we have for movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**watch_region** | Option<**String**> |  |  |

### Return type

[**models::WatchProvidersMovieList**](WatchProvidersMovieList.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## watch_providers_tv_list

> models::WatchProvidersTvList watch_providers_tv_list(language, watch_region)
TV Providers

Get the list of streaming providers we have for TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**watch_region** | Option<**String**> |  |  |

### Return type

[**models::WatchProvidersTvList**](WatchProvidersTvList.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

