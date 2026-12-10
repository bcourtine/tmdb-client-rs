# \NetworksApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**network_alternative_names**](NetworksApi.md#network_alternative_names) | **GET** /3/network/{network_id}/alternative_names | Alternative Names
[**network_details**](NetworksApi.md#network_details) | **GET** /3/network/{network_id} | Details
[**network_images**](NetworksApi.md#network_images) | **GET** /3/network/{network_id}/images | Images



## network_alternative_names

> models::AlternativeNames network_alternative_names(network_id)
Alternative Names

Get the alternative names of a network.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**network_id** | **i32** |  | [required] |

### Return type

[**models::AlternativeNames**](AlternativeNames.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## network_details

> models::NetworkDetails network_details(network_id)
Details



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**network_id** | **i32** |  | [required] |

### Return type

[**models::NetworkDetails**](NetworkDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## network_images

> models::Images network_images(network_id)
Images

Get the TV network logos by id.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**network_id** | **i32** |  | [required] |

### Return type

[**models::Images**](Images.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

