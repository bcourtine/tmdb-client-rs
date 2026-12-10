# \ConfigurationApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**configuration_countries**](ConfigurationApi.md#configuration_countries) | **GET** /3/configuration/countries | Countries
[**configuration_details**](ConfigurationApi.md#configuration_details) | **GET** /3/configuration | Details
[**configuration_jobs**](ConfigurationApi.md#configuration_jobs) | **GET** /3/configuration/jobs | Jobs
[**configuration_languages**](ConfigurationApi.md#configuration_languages) | **GET** /3/configuration/languages | Languages
[**configuration_primary_translations**](ConfigurationApi.md#configuration_primary_translations) | **GET** /3/configuration/primary_translations | Primary Translations
[**configuration_timezones**](ConfigurationApi.md#configuration_timezones) | **GET** /3/configuration/timezones | Timezones



## configuration_countries

> Vec<models::Country> configuration_countries(language)
Countries

Get the list of countries (ISO 3166-1 tags) used throughout TMDB.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |

### Return type

[**Vec<models::Country>**](Country.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## configuration_details

> models::ApiConfiguration configuration_details()
Details

Query the API configuration details.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::ApiConfiguration**](ApiConfiguration.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## configuration_jobs

> Vec<models::Department> configuration_jobs()
Jobs

Get the list of the jobs and departments we use on TMDB.

### Parameters

This endpoint does not need any parameter.

### Return type

[**Vec<models::Department>**](Department.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## configuration_languages

> Vec<models::Language> configuration_languages()
Languages

Get the list of languages (ISO 639-1 tags) used throughout TMDB.

### Parameters

This endpoint does not need any parameter.

### Return type

[**Vec<models::Language>**](Language.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## configuration_primary_translations

> Vec<String> configuration_primary_translations()
Primary Translations

Get a list of the officially supported translations on TMDB.

### Parameters

This endpoint does not need any parameter.

### Return type

**Vec<String>**

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## configuration_timezones

> Vec<models::Timezone> configuration_timezones()
Timezones

Get the list of timezones used throughout TMDB.

### Parameters

This endpoint does not need any parameter.

### Return type

[**Vec<models::Timezone>**](Timezone.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

