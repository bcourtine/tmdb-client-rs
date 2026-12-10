# \PeopleApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**person_changes**](PeopleApi.md#person_changes) | **GET** /3/person/{person_id}/changes | Changes
[**person_combined_credits**](PeopleApi.md#person_combined_credits) | **GET** /3/person/{person_id}/combined_credits | Combined Credits
[**person_details**](PeopleApi.md#person_details) | **GET** /3/person/{person_id} | Details
[**person_external_ids**](PeopleApi.md#person_external_ids) | **GET** /3/person/{person_id}/external_ids | External IDs
[**person_images**](PeopleApi.md#person_images) | **GET** /3/person/{person_id}/images | Images
[**person_latest_id**](PeopleApi.md#person_latest_id) | **GET** /3/person/latest | Latest
[**person_movie_credits**](PeopleApi.md#person_movie_credits) | **GET** /3/person/{person_id}/movie_credits | Movie Credits
[**person_popular_list**](PeopleApi.md#person_popular_list) | **GET** /3/person/popular | Popular
[**person_tagged_images**](PeopleApi.md#person_tagged_images) | **GET** /3/person/{person_id}/tagged_images | Tagged Images
[**person_translations**](PeopleApi.md#person_translations) | **GET** /3/person/{person_id}/translations | Translations
[**person_tv_credits**](PeopleApi.md#person_tv_credits) | **GET** /3/person/{person_id}/tv_credits | TV Credits



## person_changes

> models::Changes person_changes(person_id, end_date, page, start_date)
Changes

Get the recent changes for a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**end_date** | Option<**chrono::NaiveDate**> |  |  |
**page** | Option<**i32**> |  |  |
**start_date** | Option<**chrono::NaiveDate**> |  |  |

### Return type

[**models::Changes**](Changes.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_combined_credits

> models::PersonCombinedCredits person_combined_credits(person_id, language)
Combined Credits

Get the combined movie and TV credits that belong to a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::PersonCombinedCredits**](PersonCombinedCredits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_details

> models::PersonDetails person_details(person_id, append_to_response, language)
Details

Query the top level details of a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**append_to_response** | Option<**String**> | comma separated list of endpoints within this namespace, 20 items max |  |
**language** | Option<**String**> |  |  |

### Return type

[**models::PersonDetails**](PersonDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_external_ids

> models::ExternalIds person_external_ids(person_id)
External IDs

Get the external ID's that belong to a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |

### Return type

[**models::ExternalIds**](ExternalIds.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_images

> models::Images person_images(person_id)
Images

Get the profile images that belong to a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |

### Return type

[**models::Images**](Images.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_latest_id

> models::PersonDetails person_latest_id()
Latest

Get the newest created person. This is a live response and will continuously change.

### Parameters

This endpoint does not need any parameter.

### Return type

[**models::PersonDetails**](PersonDetails.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_movie_credits

> models::PersonMovieCredits person_movie_credits(person_id, language)
Movie Credits

Get the movie credits for a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::PersonMovieCredits**](PersonMovieCredits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_popular_list

> models::PersonPage person_popular_list(language, page)
Popular

Get a list of people ordered by popularity.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |

### Return type

[**models::PersonPage**](PersonPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_tagged_images

> models::TaggedImagePage person_tagged_images(person_id, page)
Tagged Images

Get the tagged images for a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**page** | Option<**i32**> |  |  |

### Return type

[**models::TaggedImagePage**](TaggedImagePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_translations

> models::Translations person_translations(person_id)
Translations

Get the translations that belong to a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |

### Return type

[**models::Translations**](Translations.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## person_tv_credits

> models::PersonTvCredits person_tv_credits(person_id, language)
TV Credits

Get the TV credits that belong to a person.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**person_id** | **i32** |  | [required] |
**language** | Option<**String**> |  |  |

### Return type

[**models::PersonTvCredits**](PersonTvCredits.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

