# \DiscoverApi

All URIs are relative to *https://api.themoviedb.org*

Method | HTTP request | Description
------------- | ------------- | -------------
[**discover_movie**](DiscoverApi.md#discover_movie) | **GET** /3/discover/movie | Movie
[**discover_tv**](DiscoverApi.md#discover_tv) | **GET** /3/discover/tv | TV



## discover_movie

> models::MoviePage discover_movie(certification, certification_gte, certification_lte, certification_country, include_adult, include_video, language, page, primary_release_year, primary_release_date_gte, primary_release_date_lte, region, release_date_gte, release_date_lte, sort_by, vote_average_gte, vote_average_lte, vote_count_gte, vote_count_lte, watch_region, with_cast, with_companies, with_crew, with_genres, with_keywords, with_origin_country, with_original_language, with_people, with_release_type, with_runtime_gte, with_runtime_lte, with_watch_monetization_types, with_watch_providers, without_companies, without_genres, without_keywords, without_watch_providers, year)
Movie

Find movies using over 30 filters and sort options.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**certification** | Option<**String**> | use in conjunction with `region` |  |
**certification_gte** | Option<**String**> | use in conjunction with `region` |  |
**certification_lte** | Option<**String**> | use in conjunction with `region` |  |
**certification_country** | Option<**String**> | use in conjunction with the `certification`, `certification.gte` and `certification.lte` filters |  |
**include_adult** | Option<**bool**> |  |  |
**include_video** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**primary_release_year** | Option<**i32**> |  |  |
**primary_release_date_gte** | Option<**chrono::NaiveDate**> |  |  |
**primary_release_date_lte** | Option<**chrono::NaiveDate**> |  |  |
**region** | Option<**String**> |  |  |
**release_date_gte** | Option<**chrono::NaiveDate**> |  |  |
**release_date_lte** | Option<**chrono::NaiveDate**> |  |  |
**sort_by** | Option<**String**> |  |  |
**vote_average_gte** | Option<**f32**> |  |  |
**vote_average_lte** | Option<**f32**> |  |  |
**vote_count_gte** | Option<**i32**> |  |  |
**vote_count_lte** | Option<**i32**> |  |  |
**watch_region** | Option<**String**> | use in conjunction with `with_watch_monetization_types ` or `with_watch_providers ` |  |
**with_cast** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_companies** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_crew** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_genres** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_keywords** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_origin_country** | Option<**String**> |  |  |
**with_original_language** | Option<**String**> |  |  |
**with_people** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_release_type** | Option<**i32**> | possible values are: [1, 2, 3, 4, 5, 6] can be a comma (`AND`) or pipe (`OR`) separated query, can be used in conjunction with `region` |  |
**with_runtime_gte** | Option<**i32**> |  |  |
**with_runtime_lte** | Option<**i32**> |  |  |
**with_watch_monetization_types** | Option<**String**> | possible values are: [flatrate, free, ads, rent, buy] use in conjunction with `watch_region`, can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_watch_providers** | Option<**String**> | use in conjunction with `watch_region`, can be a comma (`AND`) or pipe (`OR`) separated query |  |
**without_companies** | Option<**String**> |  |  |
**without_genres** | Option<**String**> |  |  |
**without_keywords** | Option<**String**> |  |  |
**without_watch_providers** | Option<**String**> |  |  |
**year** | Option<**i32**> |  |  |

### Return type

[**models::MoviePage**](MoviePage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## discover_tv

> models::TvPage discover_tv(air_date_gte, air_date_lte, first_air_date_year, first_air_date_gte, first_air_date_lte, include_adult, include_null_first_air_dates, language, page, screened_theatrically, sort_by, timezone, vote_average_gte, vote_average_lte, vote_count_gte, vote_count_lte, watch_region, with_companies, with_genres, with_keywords, with_networks, with_origin_country, with_original_language, with_runtime_gte, with_runtime_lte, with_status, with_watch_monetization_types, with_watch_providers, without_companies, without_genres, without_keywords, without_watch_providers, with_type)
TV

Find TV shows using over 30 filters and sort options.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**air_date_gte** | Option<**chrono::NaiveDate**> |  |  |
**air_date_lte** | Option<**chrono::NaiveDate**> |  |  |
**first_air_date_year** | Option<**i32**> |  |  |
**first_air_date_gte** | Option<**chrono::NaiveDate**> |  |  |
**first_air_date_lte** | Option<**chrono::NaiveDate**> |  |  |
**include_adult** | Option<**bool**> |  |  |
**include_null_first_air_dates** | Option<**bool**> |  |  |
**language** | Option<**String**> |  |  |
**page** | Option<**i32**> |  |  |
**screened_theatrically** | Option<**bool**> |  |  |
**sort_by** | Option<**String**> |  |  |
**timezone** | Option<**String**> |  |  |
**vote_average_gte** | Option<**f32**> |  |  |
**vote_average_lte** | Option<**f32**> |  |  |
**vote_count_gte** | Option<**i32**> |  |  |
**vote_count_lte** | Option<**i32**> |  |  |
**watch_region** | Option<**String**> | use in conjunction with `with_watch_monetization_types ` or `with_watch_providers ` |  |
**with_companies** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_genres** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_keywords** | Option<**String**> | can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_networks** | Option<**String**> |  |  |
**with_origin_country** | Option<**String**> |  |  |
**with_original_language** | Option<**String**> |  |  |
**with_runtime_gte** | Option<**i32**> |  |  |
**with_runtime_lte** | Option<**i32**> |  |  |
**with_status** | Option<**String**> | possible values are: [0, 1, 2, 3, 4, 5], can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_watch_monetization_types** | Option<**String**> | possible values are: [flatrate, free, ads, rent, buy] use in conjunction with `watch_region`, can be a comma (`AND`) or pipe (`OR`) separated query |  |
**with_watch_providers** | Option<**String**> | use in conjunction with `watch_region`, can be a comma (`AND`) or pipe (`OR`) separated query |  |
**without_companies** | Option<**String**> |  |  |
**without_genres** | Option<**String**> |  |  |
**without_keywords** | Option<**String**> |  |  |
**without_watch_providers** | Option<**String**> |  |  |
**with_type** | Option<**String**> | possible values are: [0, 1, 2, 3, 4, 5, 6], can be a comma (`AND`) or pipe (`OR`) separated query |  |

### Return type

[**models::TvPage**](TvPage.md)

### Authorization

[api_key](../README.md#api_key), [bearer](../README.md#bearer)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

