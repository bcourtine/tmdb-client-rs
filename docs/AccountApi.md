# \AccountApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**account_add_favorite**](AccountApi.md#account_add_favorite) | **POST** /3/account/{account_id}/favorite | Add Favorite
[**account_add_to_watchlist**](AccountApi.md#account_add_to_watchlist) | **POST** /3/account/{account_id}/watchlist | Add To Watchlist
[**account_details**](AccountApi.md#account_details) | **GET** /3/account/{account_id} | Details
[**account_favorite_movies**](AccountApi.md#account_favorite_movies) | **GET** /3/account/{account_id}/favorite/movies | Favorite Movies
[**account_favorite_tv**](AccountApi.md#account_favorite_tv) | **GET** /3/account/{account_id}/favorite/tv | Favorite TV
[**account_lists**](AccountApi.md#account_lists) | **GET** /3/account/{account_id}/lists | Lists
[**account_rated_movies**](AccountApi.md#account_rated_movies) | **GET** /3/account/{account_id}/rated/movies | Rated Movies
[**account_rated_tv**](AccountApi.md#account_rated_tv) | **GET** /3/account/{account_id}/rated/tv | Rated TV
[**account_rated_tv_episodes**](AccountApi.md#account_rated_tv_episodes) | **GET** /3/account/{account_id}/rated/tv/episodes | Rated TV Episodes
[**account_watchlist_movies**](AccountApi.md#account_watchlist_movies) | **GET** /3/account/{account_id}/watchlist/movies | Watchlist Movies
[**account_watchlist_tv**](AccountApi.md#account_watchlist_tv) | **GET** /3/account/{account_id}/watchlist/tv | Watchlist TV



## account_add_favorite

> models::StatusResponse account_add_favorite(account_id, favorite_body, session_id)
Add Favorite

Mark a movie or TV show as a favourite.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**favorite_body** | [**FavoriteBody**](FavoriteBody.md) |  | [required] |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_add_to_watchlist

> models::StatusResponse account_add_to_watchlist(account_id, watchlist_body, session_id)
Add To Watchlist

Add a movie or TV show to your watchlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**watchlist_body** | [**WatchlistBody**](WatchlistBody.md) |  | [required] |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_details

> models::AccountDetails account_details(account_id, session_id)
Details

Get the public details of an account on TMDB.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::AccountDetails**](AccountDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_favorite_movies

> models::MoviePage account_favorite_movies(account_id, language, page, session_id, sort_by)
Favorite Movies

Get a users list of favourite movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_favorite_tv

> models::TvPage account_favorite_tv(account_id, language, page, session_id, sort_by)
Favorite TV

Get a users list of favourite TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_lists

> models::ListPage account_lists(account_id, page, session_id)
Lists

Get a users list of custom lists.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |

### Return type

[**models::ListPage**](ListPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_rated_movies

> models::MoviePage account_rated_movies(account_id, language, page, session_id, sort_by)
Rated Movies

Get a users list of rated movies.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_rated_tv

> models::TvPage account_rated_tv(account_id, language, page, session_id, sort_by)
Rated TV

Get a users list of rated TV shows.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_rated_tv_episodes

> models::EpisodePage account_rated_tv_episodes(account_id, language, page, session_id, sort_by)
Rated TV Episodes

Get a users list of rated TV episodes.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::EpisodePage**](EpisodePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_watchlist_movies

> models::MoviePage account_watchlist_movies(account_id, language, page, session_id, sort_by)
Watchlist Movies

Get a list of movies added to a users watchlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## account_watchlist_tv

> models::TvPage account_watchlist_tv(account_id, language, page, session_id, sort_by)
Watchlist TV

Get a list of TV shows added to a users watchlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**account_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**session_id** | Option<**String**> |  |  |
**sort_by** | Option<**String**> |  |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

