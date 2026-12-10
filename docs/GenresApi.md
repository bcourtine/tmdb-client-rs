# \GenresApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**genre_movie_list**](GenresApi.md#genre_movie_list) | **GET** /3/genre/movie/list | Movie List
[**genre_tv_list**](GenresApi.md#genre_tv_list) | **GET** /3/genre/tv/list | TV List



## genre_movie_list

> models::GenreList genre_movie_list(language)
Movie List

Get the list of official genres for movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |

### Return type

[**models::GenreList**](GenreList.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## genre_tv_list

> models::GenreList genre_tv_list(language)
TV List

Get the list of official genres for TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |

### Return type

[**models::GenreList**](GenreList.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

