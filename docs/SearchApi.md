# \SearchApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**search_collection**](SearchApi.md#search_collection) | **GET** /3/search/collection | Collection
[**search_company**](SearchApi.md#search_company) | **GET** /3/search/company | Company
[**search_keyword**](SearchApi.md#search_keyword) | **GET** /3/search/keyword | Keyword
[**search_movie**](SearchApi.md#search_movie) | **GET** /3/search/movie | Movie
[**search_multi**](SearchApi.md#search_multi) | **GET** /3/search/multi | Multi
[**search_person**](SearchApi.md#search_person) | **GET** /3/search/person | Person
[**search_tv**](SearchApi.md#search_tv) | **GET** /3/search/tv | TV



## search_collection

> models::CollectionPage search_collection(query, include_adult, language, page, region)
Collection

Search for collections by their original, translated and alternative names.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> |  |  |

### Return type

[**models::CollectionPage**](CollectionPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_company

> models::CompanyPage search_company(query, page)
Company

Search for companies by their original and alternative names.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |

### Return type

[**models::CompanyPage**](CompanyPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_keyword

> models::KeywordPage search_keyword(query, page)
Keyword

Search for keywords by their name.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**page** | Option<**i32**> |  |  |

### Return type

[**models::KeywordPage**](KeywordPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_movie

> models::MoviePage search_movie(query, include_adult, language, primary_release_year, page, region, year)
Movie

Search for movies by their original, translated and alternative titles.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**primary_release_year** | Option<**i32**> |  |  |
**page** | Option<**i32**> |  |  |
**region** | Option<**String**> |  |  |
**year** | Option<**i32**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_multi

> models::MediaPage search_multi(query, include_adult, language, page)
Multi

Use multi search when you want to search for movies, TV shows and people in a single request.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::MediaPage**](MediaPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_person

> models::PersonPage search_person(query, include_adult, language, page)
Person

Search for people by their name and also known as names.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::PersonPage**](PersonPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## search_tv

> models::TvPage search_tv(query, first_air_date_year, include_adult, language, page, year)
TV

Search for TV shows by their original, translated and also known as names.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**query** | **String** |  | [required] |
**first_air_date_year** | Option<**i32**> | Search only the first air date. Valid values are: 1000..9999 |  |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**year** | Option<**i32**> | Search the first air date and all episode air dates. Valid values are: 1000..9999 |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

