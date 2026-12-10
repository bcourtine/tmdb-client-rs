# \ListsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_add_items**](ListsApi.md#list_add_items) | **POST** /4/list/{list_id}/items | Add Items
[**list_clear**](ListsApi.md#list_clear) | **GET** /4/list/{list_id}/clear | Clear
[**list_create**](ListsApi.md#list_create) | **POST** /4/list | Create
[**list_delete**](ListsApi.md#list_delete) | **DELETE** /4/list/{list_id} | Delete
[**list_details**](ListsApi.md#list_details) | **GET** /4/list/{list_id} | Details
[**list_item_status**](ListsApi.md#list_item_status) | **GET** /4/list/{list_id}/item_status | Item Status
[**list_remove_items**](ListsApi.md#list_remove_items) | **DELETE** /4/list/{list_id}/items | Remove Items
[**list_update**](ListsApi.md#list_update) | **PUT** /4/list/{list_id} | Update
[**list_update_items**](ListsApi.md#list_update_items) | **PUT** /4/list/{list_id}/items | Update Items



## list_add_items

> models::ListItemsResults list_add_items(list_id, list_items_body)
Add Items

Add items to a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**list_items_body** | [**ListItemsBody**](ListItemsBody.md) |  | [required] |

### Return type

[**models::ListItemsResults**](ListItemsResults.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_clear

> models::ListModified list_clear(list_id)
Clear

Clear all of the items on a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |

### Return type

[**models::ListModified**](ListModified.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_create

> models::ListCreate list_create(list_create_body)
Create

Create a new list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_create_body** | [**ListCreateBody**](ListCreateBody.md) |  | [required] |

### Return type

[**models::ListCreate**](ListCreate.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_delete

> models::StatusResponse list_delete(list_id)
Delete

Delete a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_details

> models::ListDetails list_details(list_id, language, page)
Details

Retrieve a list by id.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::ListDetails**](ListDetails.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_item_status

> models::ListItemStatus list_item_status(list_id, media_id, media_type)
Item Status

Check if an item is on a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**media_id** | **i32** |  | [required] |
**media_type** | **String** |  | [required] |

### Return type

[**models::ListItemStatus**](ListItemStatus.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_remove_items

> models::ListItemsResults list_remove_items(list_id, list_items_body)
Remove Items

Remove items from a list

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**list_items_body** | [**ListItemsBody**](ListItemsBody.md) |  | [required] |

### Return type

[**models::ListItemsResults**](ListItemsResults.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_update

> models::StatusResponse list_update(list_id, list_update_body)
Update

Update the details of a list.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**list_update_body** | [**ListUpdateBody**](ListUpdateBody.md) |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## list_update_items

> models::ListItemsResults list_update_items(list_id, list_item_comments_body)
Update Items

Update an individual item on a list

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**list_id** | **i32** |  | [required] |
**list_item_comments_body** | [**ListItemCommentsBody**](ListItemCommentsBody.md) |  | [required] |

### Return type

[**models::ListItemsResults**](ListItemsResults.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

