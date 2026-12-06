# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonAppflowClient](amazon_appflow/client.py)

## Connectors

> Source: [Connectors](amazon_appflow/apis/connectors.py)

<details>
<summary><code>def create_connector_profile(*, body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConnectorProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of 100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each connector profile that you create, you can provide the credentials and properties for only one connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.create_connector_profile()
    # TODO: Handle 'response' of type CreateConnectorProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.create_connector_profile()
    # TODO: Handle 'response' of type CreateConnectorProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateConnectorProfileRequest](amazon_appflow/models/create_connector_profile_request.py) \| [CreateConnectorProfileRequestDict](amazon_appflow/models/create_connector_profile_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateConnectorProfileResponse](amazon_appflow/models/create_connector_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[CreateConnectorProfileErrorBody](amazon_appflow/errors/create_connector_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connector_profile(*, body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables you to delete an existing connector profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.delete_connector_profile()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.delete_connector_profile()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteConnectorProfileRequest](amazon_appflow/models/delete_connector_profile_request.py) \| [DeleteConnectorProfileRequestDict](amazon_appflow/models/delete_connector_profile_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DeleteConnectorProfileErrorBody](amazon_appflow/errors/delete_connector_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connector(*, body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeConnectorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the given custom connector registered in your Amazon Web Services account. This API can be used for custom connectors that are registered in your account and also for Amazon authored connectors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.describe_connector()
    # TODO: Handle 'response' of type DescribeConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.describe_connector()
    # TODO: Handle 'response' of type DescribeConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeConnectorRequest](amazon_appflow/models/describe_connector_request.py) \| [DescribeConnectorRequestDict](amazon_appflow/models/describe_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeConnectorResponse](amazon_appflow/models/describe_connector_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeConnectorErrorBody](amazon_appflow/errors/describe_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connector_entity(*, body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeConnectorEntityResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details regarding the entity used with the connector, with a description of the data model for each field in that entity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.describe_connector_entity()
    # TODO: Handle 'response' of type DescribeConnectorEntityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorEntityErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.describe_connector_entity()
    # TODO: Handle 'response' of type DescribeConnectorEntityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorEntityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeConnectorEntityRequest](amazon_appflow/models/describe_connector_entity_request.py) \| [DescribeConnectorEntityRequestDict](amazon_appflow/models/describe_connector_entity_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeConnectorEntityResponse](amazon_appflow/models/describe_connector_entity_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeConnectorEntityErrorBody](amazon_appflow/errors/describe_connector_entity_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connector_profiles(*, body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeConnectorProfilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of connector-profile details matching the provided connector-profile names and connector-types. Both input lists are optional, and you can use them to filter the result. If no names or connector-types are provided, returns all connector profiles in a paginated form. If there is no match, this operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.describe_connector_profiles()
    # TODO: Handle 'response' of type DescribeConnectorProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorProfilesErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.describe_connector_profiles()
    # TODO: Handle 'response' of type DescribeConnectorProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeConnectorProfilesRequest](amazon_appflow/models/describe_connector_profiles_request.py) \| [DescribeConnectorProfilesRequestDict](amazon_appflow/models/describe_connector_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeConnectorProfilesResponse](amazon_appflow/models/describe_connector_profiles_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeConnectorProfilesErrorBody](amazon_appflow/errors/describe_connector_profiles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connectors(*, body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeConnectorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors than can be returned in one page, the response contains a nextToken object, which can be be passed in to the next call to the DescribeConnectors API operation to retrieve the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.describe_connectors()
    # TODO: Handle 'response' of type DescribeConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.describe_connectors()
    # TODO: Handle 'response' of type DescribeConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeConnectorsRequest](amazon_appflow/models/describe_connectors_request.py) \| [DescribeConnectorsRequestDict](amazon_appflow/models/describe_connectors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeConnectorsResponse](amazon_appflow/models/describe_connectors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeConnectorsErrorBody](amazon_appflow/errors/describe_connectors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connector_entities(*, body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectorEntitiesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.list_connector_entities()
    # TODO: Handle 'response' of type ListConnectorEntitiesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorEntitiesErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.list_connector_entities()
    # TODO: Handle 'response' of type ListConnectorEntitiesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListConnectorEntitiesRequest](amazon_appflow/models/list_connector_entities_request.py) \| [ListConnectorEntitiesRequestDict](amazon_appflow/models/list_connector_entities_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListConnectorEntitiesResponse](amazon_appflow/models/list_connector_entities_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[ListConnectorEntitiesErrorBody](amazon_appflow/errors/list_connector_entities_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connectors(*, body: ListConnectorsRequest | ListConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only custom connectors registered in this account, not the Amazon Web Services authored connectors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.list_connectors()
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.list_connectors()
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListConnectorsRequest](amazon_appflow/models/list_connectors_request.py) \| [ListConnectorsRequestDict](amazon_appflow/models/list_connectors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListConnectorsResponse](amazon_appflow/models/list_connectors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[ListConnectorsErrorBody](amazon_appflow/errors/list_connectors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_connector(*, body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterConnectorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a new custom connector with your Amazon Web Services account. Before you can register the connector, you must deploy the associated AWS lambda function in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.register_connector()
    # TODO: Handle 'response' of type RegisterConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.register_connector()
    # TODO: Handle 'response' of type RegisterConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RegisterConnectorRequest](amazon_appflow/models/register_connector_request.py) \| [RegisterConnectorRequestDict](amazon_appflow/models/register_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterConnectorResponse](amazon_appflow/models/register_connector_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[RegisterConnectorErrorBody](amazon_appflow/errors/register_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_appflow/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_appflow/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_connector_metadata_cache(*, body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when you want Amazon AppFlow to return the latest information about the data that you have in a source application. Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the number of API requests that it must send to the source application. Amazon AppFlow automatically resets the cache once every hour, but you can use this action when you want to get the latest metadata right away.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.reset_connector_metadata_cache()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetConnectorMetadataCacheErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.reset_connector_metadata_cache()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetConnectorMetadataCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResetConnectorMetadataCacheRequest](amazon_appflow/models/reset_connector_metadata_cache_request.py) \| [ResetConnectorMetadataCacheRequestDict](amazon_appflow/models/reset_connector_metadata_cache_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[ResetConnectorMetadataCacheErrorBody](amazon_appflow/errors/reset_connector_metadata_cache_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unregister_connector(*, body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unregisters the custom connector registered in your account that matches the connector label provided in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.unregister_connector()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnregisterConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.unregister_connector()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnregisterConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UnregisterConnectorRequest](amazon_appflow/models/unregister_connector_request.py) \| [UnregisterConnectorRequestDict](amazon_appflow/models/unregister_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[UnregisterConnectorErrorBody](amazon_appflow/errors/unregister_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector_profile(*, body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConnectorProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a given connector profile associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.update_connector_profile()
    # TODO: Handle 'response' of type UpdateConnectorProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.update_connector_profile()
    # TODO: Handle 'response' of type UpdateConnectorProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateConnectorProfileRequest](amazon_appflow/models/update_connector_profile_request.py) \| [UpdateConnectorProfileRequestDict](amazon_appflow/models/update_connector_profile_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateConnectorProfileResponse](amazon_appflow/models/update_connector_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[UpdateConnectorProfileErrorBody](amazon_appflow/errors/update_connector_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector_registration(*, body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConnectorRegistrationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a custom connector that you've previously registered. This operation updates the connector with one of the following: The latest version of the AWS Lambda function that's assigned to the connector A new AWS Lambda function that you specify

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connectors.update_connector_registration()
    # TODO: Handle 'response' of type UpdateConnectorRegistrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorRegistrationErrorBody
```

**Async**

```python
try:
    response = await async_client.connectors.update_connector_registration()
    # TODO: Handle 'response' of type UpdateConnectorRegistrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateConnectorRegistrationRequest](amazon_appflow/models/update_connector_registration_request.py) \| [UpdateConnectorRegistrationRequestDict](amazon_appflow/models/update_connector_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateConnectorRegistrationResponse](amazon_appflow/models/update_connector_registration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[UpdateConnectorRegistrationErrorBody](amazon_appflow/errors/update_connector_registration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_appflow/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_appflow/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Flows

> Source: [Flows](amazon_appflow/apis/flows.py)

<details>
<summary><code>def cancel_flow_executions(*, body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelFlowExecutionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels active runs for a flow. You can cancel all of the active runs for a flow, or you can cancel specific runs by providing their IDs. You can cancel a flow run only when the run is in progress. You can't cancel a run that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started yet. To prevent a scheduled run, you can deactivate the flow with the StopFlow action. You cannot resume a run after you cancel it. When you send your request, the status for each run becomes CancelStarted. When the cancellation completes, the status becomes Canceled. When you cancel a run, you still incur charges for any data that the run already processed before the cancellation. If the run had already written some data to the flow destination, then that data remains in the destination. If you configured the flow to use a batch API (such as the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing information, see Amazon AppFlow pricing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.cancel_flow_executions()
    # TODO: Handle 'response' of type CancelFlowExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelFlowExecutionsErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.cancel_flow_executions()
    # TODO: Handle 'response' of type CancelFlowExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelFlowExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CancelFlowExecutionsRequest](amazon_appflow/models/cancel_flow_executions_request.py) \| [CancelFlowExecutionsRequestDict](amazon_appflow/models/cancel_flow_executions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CancelFlowExecutionsResponse](amazon_appflow/models/cancel_flow_executions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[CancelFlowExecutionsErrorBody](amazon_appflow/errors/cancel_flow_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_appflow/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_appflow/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_flow(*, body: CreateFlowRequest | CreateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations, however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently support flows to multiple destinations at once.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.create_flow()
    # TODO: Handle 'response' of type CreateFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.create_flow()
    # TODO: Handle 'response' of type CreateFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateFlowRequest](amazon_appflow/models/create_flow_request.py) \| [CreateFlowRequestDict](amazon_appflow/models/create_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateFlowResponse](amazon_appflow/models/create_flow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[CreateFlowErrorBody](amazon_appflow/errors/create_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_appflow/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_flow(*, body: DeleteFlowRequest | DeleteFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the request by checking the flow configuration and status. You can delete flows one at a time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.delete_flow()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.delete_flow()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteFlowRequest](amazon_appflow/models/delete_flow_request.py) \| [DeleteFlowRequestDict](amazon_appflow/models/delete_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DeleteFlowErrorBody](amazon_appflow/errors/delete_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_flow(*, body: DescribeFlowRequest | DescribeFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a description of the specified flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.describe_flow()
    # TODO: Handle 'response' of type DescribeFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.describe_flow()
    # TODO: Handle 'response' of type DescribeFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeFlowRequest](amazon_appflow/models/describe_flow_request.py) \| [DescribeFlowRequestDict](amazon_appflow/models/describe_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeFlowResponse](amazon_appflow/models/describe_flow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeFlowErrorBody](amazon_appflow/errors/describe_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_flow_execution_records(*, body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeFlowExecutionRecordsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches the execution history of the flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.describe_flow_execution_records()
    # TODO: Handle 'response' of type DescribeFlowExecutionRecordsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFlowExecutionRecordsErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.describe_flow_execution_records()
    # TODO: Handle 'response' of type DescribeFlowExecutionRecordsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFlowExecutionRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeFlowExecutionRecordsRequest](amazon_appflow/models/describe_flow_execution_records_request.py) \| [DescribeFlowExecutionRecordsRequestDict](amazon_appflow/models/describe_flow_execution_records_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeFlowExecutionRecordsResponse](amazon_appflow/models/describe_flow_execution_records_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[DescribeFlowExecutionRecordsErrorBody](amazon_appflow/errors/describe_flow_execution_records_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flows(*, body: ListFlowsRequest | ListFlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFlowsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the flows associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.list_flows()
    # TODO: Handle 'response' of type ListFlowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFlowsErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.list_flows()
    # TODO: Handle 'response' of type ListFlowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFlowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListFlowsRequest](amazon_appflow/models/list_flows_request.py) \| [ListFlowsRequestDict](amazon_appflow/models/list_flows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListFlowsResponse](amazon_appflow/models/list_flows_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[ListFlowsErrorBody](amazon_appflow/errors/list_flows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_flow(*, body: StartFlowRequest | StartFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and event-triggered flows, this operation activates the flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.start_flow()
    # TODO: Handle 'response' of type StartFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.start_flow()
    # TODO: Handle 'response' of type StartFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartFlowRequest](amazon_appflow/models/start_flow_request.py) \| [StartFlowRequestDict](amazon_appflow/models/start_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartFlowResponse](amazon_appflow/models/start_flow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[StartFlowErrorBody](amazon_appflow/errors/start_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_flow(*, body: StopFlowRequest | StopFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StopFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates the existing flow. For on-demand flows, this operation returns an unsupportedOperationException error message. For schedule and event-triggered flows, this operation deactivates the flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.stop_flow()
    # TODO: Handle 'response' of type StopFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.stop_flow()
    # TODO: Handle 'response' of type StopFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopFlowRequest](amazon_appflow/models/stop_flow_request.py) \| [StopFlowRequestDict](amazon_appflow/models/stop_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StopFlowResponse](amazon_appflow/models/stop_flow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[StopFlowErrorBody](amazon_appflow/errors/stop_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UnsupportedOperationException](amazon_appflow/models/unsupported_operation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_flow(*, body: UpdateFlowRequest | UpdateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.update_flow()
    # TODO: Handle 'response' of type UpdateFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.flows.update_flow()
    # TODO: Handle 'response' of type UpdateFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateFlowRequest](amazon_appflow/models/update_flow_request.py) \| [UpdateFlowRequestDict](amazon_appflow/models/update_flow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateFlowResponse](amazon_appflow/models/update_flow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[UpdateFlowErrorBody](amazon_appflow/errors/update_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectorServerException](amazon_appflow/models/connector_server_exception.py)</code> |
| 401 | <code>[ConnectorAuthenticationException](amazon_appflow/models/connector_authentication_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_appflow/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_appflow/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_appflow/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_appflow/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tags that are associated with a specified flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the specified flow. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_appflow/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_appflow/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a tag to the specified flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the flow that you want to tag. |
| <code>body</code> | <code>[TagsRequest](amazon_appflow/models/tags_request.py) \| [TagsRequestDict](amazon_appflow/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_appflow/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from the specified flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the flow that you want to untag. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys associated with the tag that you want to remove from your flow. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_appflow/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_appflow/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_appflow/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_appflow/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_appflow/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_appflow/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_appflow/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

