# \ReviewsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**review_details**](ReviewsApi.md#review_details) | **GET** /3/review/{review_id} | Details



## review_details

> models::ReviewDetails review_details(review_id)
Details

Retrieve the details of a movie or TV show review.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**review_id** | **String** |  | [required] |

### Return type

[**models::ReviewDetails**](ReviewDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

