# \CertificationsApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**certification_movie_list**](CertificationsApi.md#certification_movie_list) | **GET** /3/certification/movie/list | Movie Certifications
[**certification_tv_list**](CertificationsApi.md#certification_tv_list) | **GET** /3/certification/tv/list | TV Certifications



## certification_movie_list

> models::Certifications certification_movie_list()
Movie Certifications

Get an up to date list of the officially supported movie certifications on TMDB.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::Certifications**](Certifications.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## certification_tv_list

> models::Certifications certification_tv_list()
TV Certifications



### Parameters

This endpoint does not need any parameter.

### Return type

[**models::Certifications**](Certifications.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

