# \CreditsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**credit_details**](CreditsApi.md#credit_details) | **GET** /3/credit/{credit_id} | Details



## credit_details

> models::CreditDetails credit_details(credit_id, language)
Details

Get a movie or TV credit details by ID.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**credit_id** | **String** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::CreditDetails**](CreditDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

