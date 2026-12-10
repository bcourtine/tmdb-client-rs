# \AccountApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**account_favorite_movies**](AccountApi.md#account_favorite_movies) | **GET** /4/account/{account_object_id}/movie/favorites | Favorite Movies
[**account_favorite_tv**](AccountApi.md#account_favorite_tv) | **GET** /4/account/{account_object_id}/tv/favorites | Favorite TV Shows
[**account_lists**](AccountApi.md#account_lists) | **GET** /4/account/{account_object_id}/lists | Lists
[**account_movie_recommendations**](AccountApi.md#account_movie_recommendations) | **GET** /4/account/{account_object_id}/movie/recommendations | Recommended Movies
[**account_movie_watchlist**](AccountApi.md#account_movie_watchlist) | **GET** /4/account/{account_object_id}/movie/watchlist | Watchlist Movies
[**account_rated_movies**](AccountApi.md#account_rated_movies) | **GET** /4/account/{account_object_id}/movie/rated | Rated Movies
[**account_rated_tv**](AccountApi.md#account_rated_tv) | **GET** /4/account/{account_object_id}/tv/rated | Rated TV Shows
[**account_tv_recommendations**](AccountApi.md#account_tv_recommendations) | **GET** /4/account/{account_object_id}/tv/recommendations | Recommended TV Shows
[**account_tv_watchlist**](AccountApi.md#account_tv_watchlist) | **GET** /4/account/{account_object_id}/tv/watchlist | Watchlist TV Shows



## account_favorite_movies

> models::MoviePage account_favorite_movies(account_object_id, page, language, sort_by)
Favorite Movies

Get a users list of favourite movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_favorite_tv

> models::TvPage account_favorite_tv(account_object_id, page, language, sort_by)
Favorite TV Shows

Get a users list of favourite TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_lists

> models::ListPage account_lists(account_object_id, page)
Lists

Get the custom lists that a user has created.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |

### Return type

[**models::ListPage**](ListPage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_movie_recommendations

> models::MoviePage account_movie_recommendations(account_object_id, page, language)
Recommended Movies

Get a users list of recommended movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_movie_watchlist

> models::MoviePage account_movie_watchlist(account_object_id, page, language, sort_by)
Watchlist Movies

Get a users movie watchlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_rated_movies

> models::MoviePage account_rated_movies(account_object_id, page, language, sort_by)
Rated Movies

Get a users rated movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_rated_tv

> models::TvPage account_rated_tv(account_object_id, page, language, sort_by)
Rated TV Shows

Get a users rated TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_tv_recommendations

> models::TvPage account_tv_recommendations(account_object_id, page, language)
Recommended TV Shows

Get a users list of recommended TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## account_tv_watchlist

> models::TvPage account_tv_watchlist(account_object_id, page, language, sort_by)
Watchlist TV Shows

Get a users TV watchlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_object_id** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |
**language** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

