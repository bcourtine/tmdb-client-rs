# \TrendingApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**trending_all**](TrendingApi.md#trending_all) | **GET** /3/trending/all/{time_window} | All
[**trending_movies**](TrendingApi.md#trending_movies) | **GET** /3/trending/movie/{time_window} | Movies
[**trending_people**](TrendingApi.md#trending_people) | **GET** /3/trending/person/{time_window} | People
[**trending_tv**](TrendingApi.md#trending_tv) | **GET** /3/trending/tv/{time_window} | TV



## trending_all

> models::MediaPage trending_all(time_window, language)
All

Get the trending movies, TV shows and people.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**time_window** | **String** |  | [required] |
**language** | Option<**String**> | `ISO-639-1`-`ISO-3166-1` code |  |

### Return type

[**models::MediaPage**](MediaPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## trending_movies

> models::MoviePage trending_movies(time_window, language)
Movies

Get the trending movies on TMDB.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**time_window** | **String** |  | [required] |
**language** | Option<**String**> | `ISO-639-1`-`ISO-3166-1` code |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## trending_people

> models::PersonPage trending_people(time_window, language)
People

Get the trending people on TMDB.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**time_window** | **String** |  | [required] |
**language** | Option<**String**> | `ISO-639-1`-`ISO-3166-1` code |  |

### Return type

[**models::PersonPage**](PersonPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## trending_tv

> models::TvPage trending_tv(time_window, language)
TV

Get the trending TV shows on TMDB.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**time_window** | **String** |  | [required] |
**language** | Option<**String**> | `ISO-639-1`-`ISO-3166-1` code |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

