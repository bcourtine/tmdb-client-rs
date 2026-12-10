# \AuthenticationApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**authentication_create_guest_session**](AuthenticationApi.md#authentication_create_guest_session) | **GET** /3/authentication/guest_session/new | Create Guest Session
[**authentication_create_request_token**](AuthenticationApi.md#authentication_create_request_token) | **GET** /3/authentication/token/new | Create Request Token
[**authentication_create_session**](AuthenticationApi.md#authentication_create_session) | **POST** /3/authentication/session/new | Create Session
[**authentication_create_session_from_login**](AuthenticationApi.md#authentication_create_session_from_login) | **POST** /3/authentication/token/validate_with_login | Create Session (with login)
[**authentication_create_session_from_v4_token**](AuthenticationApi.md#authentication_create_session_from_v4_token) | **POST** /3/authentication/session/convert/4 | Create Session (from v4 token)
[**authentication_delete_session**](AuthenticationApi.md#authentication_delete_session) | **DELETE** /3/authentication/session | Delete Session
[**authentication_validate_key**](AuthenticationApi.md#authentication_validate_key) | **GET** /3/authentication | Validate Key



## authentication_create_guest_session

> models::AuthenticationCreateGuestSession authentication_create_guest_session()
Create Guest Session



### Parameters

This endpoint does not need any parameter.

### Return type

[**models::AuthenticationCreateGuestSession**](AuthenticationCreateGuestSession.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_create_request_token

> models::AuthenticationCreateRequestToken authentication_create_request_token()
Create Request Token



### Parameters

This endpoint does not need any parameter.

### Return type

[**models::AuthenticationCreateRequestToken**](AuthenticationCreateRequestToken.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_create_session

> models::AuthenticationCreateSession authentication_create_session(request_token_body)
Create Session



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**request_token_body** | [**RequestTokenBody**](RequestTokenBody.md) |  | [required] |

### Return type

[**models::AuthenticationCreateSession**](AuthenticationCreateSession.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_create_session_from_login

> models::AuthenticationCreateSessionFromLogin authentication_create_session_from_login(login_body)
Create Session (with login)

This method allows an application to validate a request token by entering a username and password.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**login_body** | [**LoginBody**](LoginBody.md) |  | [required] |

### Return type

[**models::AuthenticationCreateSessionFromLogin**](AuthenticationCreateSessionFromLogin.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_create_session_from_v4_token

> models::AuthenticationCreateSessionFromV4Token authentication_create_session_from_v4_token(access_token_body)
Create Session (from v4 token)



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**access_token_body** | [**AccessTokenBody**](AccessTokenBody.md) |  | [required] |

### Return type

[**models::AuthenticationCreateSessionFromV4Token**](AuthenticationCreateSessionFromV4Token.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_delete_session

> models::StatusResponse authentication_delete_session(session_body)
Delete Session



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**session_body** | [**SessionBody**](SessionBody.md) |  | [required] |

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## authentication_validate_key

> models::StatusResponse authentication_validate_key()
Validate Key

Test your API Key to see if it's valid.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::StatusResponse**](StatusResponse.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

