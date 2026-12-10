# \AuthApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**auth_create_access_token**](AuthApi.md#auth_create_access_token) | **POST** /4/auth/access_token | Create Access Token
[**auth_create_request_token**](AuthApi.md#auth_create_request_token) | **POST** /4/auth/request_token | Create Request Token
[**auth_logout**](AuthApi.md#auth_logout) | **DELETE** /4/auth/access_token | Logout



## auth_create_access_token

> models::AccessToken auth_create_access_token(access_token_body)
Create Access Token



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**access_token_body** | [**AccessTokenBody**](AccessTokenBody.md) |  | [required] |

### Return type

[**models::AccessToken**](AccessToken.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## auth_create_request_token

> models::RequestToken auth_create_request_token(request_token_body)
Create Request Token



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**request_token_body** | [**RequestTokenBody**](RequestTokenBody.md) |  | [required] |

### Return type

[**models::RequestToken**](RequestToken.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)


## auth_logout

> models::StatusResponse auth_logout(logout_body)
Logout

Log out of a session.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**logout_body** | [**LogoutBody**](LogoutBody.md) |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../../README.md#api_key), [bearer](../../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

