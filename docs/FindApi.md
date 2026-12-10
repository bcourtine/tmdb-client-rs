# \FindApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**find_by_id**](FindApi.md#find_by_id) | **GET** /3/find/{external_id} | Find By ID



## find_by_id

> models::FindResults find_by_id(external_id, external_source, language)
Find By ID

Find data by external ID's.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_id** | **String** |  | [required] |
**external_source** | **String** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::FindResults**](FindResults.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

