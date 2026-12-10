# \ChangesApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**changes_movie_list**](ChangesApi.md#changes_movie_list) | **GET** /3/movie/changes | Movie List
[**changes_people_list**](ChangesApi.md#changes_people_list) | **GET** /3/person/changes | People List
[**changes_tv_list**](ChangesApi.md#changes_tv_list) | **GET** /3/tv/changes | TV List



## changes_movie_list

> models::ChangesPage changes_movie_list(end_date, page, start_date)
Movie List

Get a list of all of the movie ids that have been changed in the past 24 hours.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**end_date** | Option<**chrono::NaiveDate**> |  |  |
**page** | Option<**i32**> |  |  |
**start_date** | Option<**chrono::NaiveDate**> |  |  |

### Return type

[**models::ChangesPage**](ChangesPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## changes_people_list

> models::ChangesPage changes_people_list(end_date, page, start_date)
People List



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**end_date** | Option<**chrono::NaiveDate**> |  |  |
**page** | Option<**i32**> |  |  |
**start_date** | Option<**chrono::NaiveDate**> |  |  |

### Return type

[**models::ChangesPage**](ChangesPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## changes_tv_list

> models::ChangesPage changes_tv_list(end_date, page, start_date)
TV List



### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**end_date** | Option<**chrono::NaiveDate**> |  |  |
**page** | Option<**i32**> |  |  |
**start_date** | Option<**chrono::NaiveDate**> |  |  |

### Return type

[**models::ChangesPage**](ChangesPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

