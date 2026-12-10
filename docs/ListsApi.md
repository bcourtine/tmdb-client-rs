# \ListsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_add_movie**](ListsApi.md#list_add_movie) | **POST** /3/list/{list_id}/add_item | Add Movie
[**list_check_item_status**](ListsApi.md#list_check_item_status) | **GET** /3/list/{list_id}/item_status | Check Item Status
[**list_clear**](ListsApi.md#list_clear) | **POST** /3/list/{list_id}/clear | Clear
[**list_create**](ListsApi.md#list_create) | **POST** /3/list | Create
[**list_delete**](ListsApi.md#list_delete) | **DELETE** /3/list/{list_id} | Delete
[**list_details**](ListsApi.md#list_details) | **GET** /3/list/{list_id} | Details
[**list_remove_movie**](ListsApi.md#list_remove_movie) | **POST** /3/list/{list_id}/remove_item | Remove Movie



## list_add_movie

> models::StatusResponse list_add_movie(list_id, session_id, media_id_body)
Add Movie

Add a movie to a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**session_id** | **String** |  | [required] |
**media_id_body** | [**MediaIdBody**](MediaIdBody.md) |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_check_item_status

> models::ListCheckItemStatus list_check_item_status(list_id, language, movie_id)
Check Item Status

Use this method to check if an item has already been added to the list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**movie_id** | Option<**i32**> |  |  |

### Return type

[**models::ListCheckItemStatus**](ListCheckItemStatus.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_clear

> models::StatusResponse list_clear(list_id, session_id, confirm)
Clear

Clear all items from a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**session_id** | **String** |  | [required] |
**confirm** | **bool** |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_create

> models::ListCreated list_create(session_id, list_create_body)
Create



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**session_id** | **String** |  | [required] |
**list_create_body** | [**ListCreateBody**](ListCreateBody.md) |  | [required] |

### Return type

[**models::ListCreated**](ListCreated.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_delete

> models::StatusResponse list_delete(list_id, session_id)
Delete

Delete a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**session_id** | **String** |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_details

> models::ListDetails list_details(list_id, language, page)
Details



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::ListDetails**](ListDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_remove_movie

> models::StatusResponse list_remove_movie(list_id, session_id, media_id_body)
Remove Movie

Remove a movie from a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**session_id** | **String** |  | [required] |
**media_id_body** | [**MediaIdBody**](MediaIdBody.md) |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

