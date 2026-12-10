# \KeywordsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**keyword_details**](KeywordsApi.md#keyword_details) | **GET** /3/keyword/{keyword_id} | Details
[**keyword_movies**](KeywordsApi.md#keyword_movies) | **GET** /3/keyword/{keyword_id}/movies | Movies



## keyword_details

> models::KeywordDetails keyword_details(keyword_id)
Details



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**keyword_id** | **i32** |  | [required] |

### Return type

[**models::KeywordDetails**](KeywordDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## keyword_movies

> models::MoviePage keyword_movies(keyword_id, include_adult, language, page)
Movies



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**keyword_id** | **i32** |  | [required] |
**include_adult** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

