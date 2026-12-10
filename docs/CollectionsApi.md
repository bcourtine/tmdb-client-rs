# \CollectionsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**collection_details**](CollectionsApi.md#collection_details) | **GET** /3/collection/{collection_id} | Details
[**collection_images**](CollectionsApi.md#collection_images) | **GET** /3/collection/{collection_id}/images | Images
[**collection_translations**](CollectionsApi.md#collection_translations) | **GET** /3/collection/{collection_id}/translations | Translations



## collection_details

> models::CollectionDetails collection_details(collection_id, language)
Details

Get collection details by ID.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**collection_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::CollectionDetails**](CollectionDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## collection_images

> models::Images collection_images(collection_id, include_image_language, language)
Images

Get the images that belong to a collection.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**collection_id** | **i32** |  | [required] |
**include_image_language** | Option<**String**> | specify a comma separated list of ISO-639-1 values to query, for example: `en-US,null` |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::Images**](Images.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## collection_translations

> models::Translations collection_translations(collection_id)
Translations



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**collection_id** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

