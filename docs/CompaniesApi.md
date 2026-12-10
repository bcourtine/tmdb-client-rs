# \CompaniesApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**company_alternative_names**](CompaniesApi.md#company_alternative_names) | **GET** /3/company/{company_id}/alternative_names | Alternative Names
[**company_details**](CompaniesApi.md#company_details) | **GET** /3/company/{company_id} | Details
[**company_images**](CompaniesApi.md#company_images) | **GET** /3/company/{company_id}/images | Images



## company_alternative_names

> models::AlternativeNames company_alternative_names(company_id)
Alternative Names

Get the company details by ID.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**company_id** | **i32** |  | [required] |

### Return type

[**models::AlternativeNames**](AlternativeNames.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## company_details

> models::CompanyDetails company_details(company_id)
Details

Get the company details by ID.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**company_id** | **i32** |  | [required] |

### Return type

[**models::CompanyDetails**](CompanyDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## company_images

> models::Images company_images(company_id)
Images

Get the company logos by id.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**company_id** | **i32** |  | [required] |

### Return type

[**models::Images**](Images.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

