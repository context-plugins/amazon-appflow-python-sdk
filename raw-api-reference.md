# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonAppflowClient](amazon_appflow/client.py)

## Connectors

> Source: [Connectors](amazon_appflow/apis/connectors.py)

<details>
<summary><code>def create_connector_profile(*, body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectorProfileResponse, CreateConnectorProfileErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.create_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorProfileErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.create_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorProfileErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[CreateConnectorProfileResponse](amazon_appflow/models/create_connector_profile_response.py), [CreateConnectorProfileErrorBody](amazon_appflow/errors/create_connector_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectorProfileResponse](amazon_appflow/models/create_connector_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectorProfileErrorBody](amazon_appflow/errors/create_connector_profile_error.py)</code>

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
<summary><code>def delete_connector_profile(*, body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConnectorProfileErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.delete_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorProfileErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.delete_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorProfileErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConnectorProfileErrorBody](amazon_appflow/errors/delete_connector_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectorProfileErrorBody](amazon_appflow/errors/delete_connector_profile_error.py)</code>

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
<summary><code>def describe_connector(*, body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeConnectorResponse, DescribeConnectorErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.describe_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.describe_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeConnectorResponse](amazon_appflow/models/describe_connector_response.py), [DescribeConnectorErrorBody](amazon_appflow/errors/describe_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeConnectorResponse](amazon_appflow/models/describe_connector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeConnectorErrorBody](amazon_appflow/errors/describe_connector_error.py)</code>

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
<summary><code>def describe_connector_entity(*, body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeConnectorEntityResponse, DescribeConnectorEntityErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.describe_connector_entity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorEntityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorEntityErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.describe_connector_entity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorEntityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorEntityErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeConnectorEntityResponse](amazon_appflow/models/describe_connector_entity_response.py), [DescribeConnectorEntityErrorBody](amazon_appflow/errors/describe_connector_entity_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeConnectorEntityResponse](amazon_appflow/models/describe_connector_entity_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeConnectorEntityErrorBody](amazon_appflow/errors/describe_connector_entity_error.py)</code>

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
<summary><code>def describe_connector_profiles(*, body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeConnectorProfilesResponse, DescribeConnectorProfilesErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.describe_connector_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorProfilesErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.describe_connector_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorProfilesErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeConnectorProfilesResponse](amazon_appflow/models/describe_connector_profiles_response.py), [DescribeConnectorProfilesErrorBody](amazon_appflow/errors/describe_connector_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeConnectorProfilesResponse](amazon_appflow/models/describe_connector_profiles_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeConnectorProfilesErrorBody](amazon_appflow/errors/describe_connector_profiles_error.py)</code>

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
<summary><code>def describe_connectors(*, body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeConnectorsResponse, DescribeConnectorsErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.describe_connectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorsErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.describe_connectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectorsErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeConnectorsResponse](amazon_appflow/models/describe_connectors_response.py), [DescribeConnectorsErrorBody](amazon_appflow/errors/describe_connectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeConnectorsResponse](amazon_appflow/models/describe_connectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeConnectorsErrorBody](amazon_appflow/errors/describe_connectors_error.py)</code>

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
<summary><code>def list_connector_entities(*, body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorEntitiesResponse, ListConnectorEntitiesErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.list_connector_entities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorEntitiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorEntitiesErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.list_connector_entities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorEntitiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorEntitiesErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[ListConnectorEntitiesResponse](amazon_appflow/models/list_connector_entities_response.py), [ListConnectorEntitiesErrorBody](amazon_appflow/errors/list_connector_entities_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorEntitiesResponse](amazon_appflow/models/list_connector_entities_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectorEntitiesErrorBody](amazon_appflow/errors/list_connector_entities_error.py)</code>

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
<summary><code>def list_connectors(*, body: ListConnectorsRequest | ListConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.list_connectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.list_connectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[ListConnectorsResponse](amazon_appflow/models/list_connectors_response.py), [ListConnectorsErrorBody](amazon_appflow/errors/list_connectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorsResponse](amazon_appflow/models/list_connectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectorsErrorBody](amazon_appflow/errors/list_connectors_error.py)</code>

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
<summary><code>def register_connector(*, body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterConnectorResponse, RegisterConnectorErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.register_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterConnectorErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.register_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterConnectorErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[RegisterConnectorResponse](amazon_appflow/models/register_connector_response.py), [RegisterConnectorErrorBody](amazon_appflow/errors/register_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterConnectorResponse](amazon_appflow/models/register_connector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterConnectorErrorBody](amazon_appflow/errors/register_connector_error.py)</code>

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
<summary><code>def reset_connector_metadata_cache(*, body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ResetConnectorMetadataCacheErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.reset_connector_metadata_cache()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetConnectorMetadataCacheErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.reset_connector_metadata_cache()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetConnectorMetadataCacheErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [ResetConnectorMetadataCacheErrorBody](amazon_appflow/errors/reset_connector_metadata_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ResetConnectorMetadataCacheErrorBody](amazon_appflow/errors/reset_connector_metadata_cache_error.py)</code>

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
<summary><code>def unregister_connector(*, body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UnregisterConnectorErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.unregister_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnregisterConnectorErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.unregister_connector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnregisterConnectorErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [UnregisterConnectorErrorBody](amazon_appflow/errors/unregister_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UnregisterConnectorErrorBody](amazon_appflow/errors/unregister_connector_error.py)</code>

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
<summary><code>def update_connector_profile(*, body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectorProfileResponse, UpdateConnectorProfileErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.update_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorProfileErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.update_connector_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorProfileErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[UpdateConnectorProfileResponse](amazon_appflow/models/update_connector_profile_response.py), [UpdateConnectorProfileErrorBody](amazon_appflow/errors/update_connector_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectorProfileResponse](amazon_appflow/models/update_connector_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectorProfileErrorBody](amazon_appflow/errors/update_connector_profile_error.py)</code>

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
<summary><code>def update_connector_registration(*, body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectorRegistrationResponse, UpdateConnectorRegistrationErrorBody]</code></summary>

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
result = client.connectors.with_raw_response.update_connector_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorRegistrationErrorBody
```

**Async**

```python
result = await async_client.connectors.with_raw_response.update_connector_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorRegistrationErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[UpdateConnectorRegistrationResponse](amazon_appflow/models/update_connector_registration_response.py), [UpdateConnectorRegistrationErrorBody](amazon_appflow/errors/update_connector_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectorRegistrationResponse](amazon_appflow/models/update_connector_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectorRegistrationErrorBody](amazon_appflow/errors/update_connector_registration_error.py)</code>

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
<summary><code>def cancel_flow_executions(*, body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelFlowExecutionsResponse, CancelFlowExecutionsErrorBody]</code></summary>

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
result = client.flows.with_raw_response.cancel_flow_executions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelFlowExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelFlowExecutionsErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.cancel_flow_executions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelFlowExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelFlowExecutionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[CancelFlowExecutionsResponse](amazon_appflow/models/cancel_flow_executions_response.py), [CancelFlowExecutionsErrorBody](amazon_appflow/errors/cancel_flow_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelFlowExecutionsResponse](amazon_appflow/models/cancel_flow_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelFlowExecutionsErrorBody](amazon_appflow/errors/cancel_flow_executions_error.py)</code>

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
<summary><code>def create_flow(*, body: CreateFlowRequest | CreateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFlowResponse, CreateFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.create_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.create_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[CreateFlowResponse](amazon_appflow/models/create_flow_response.py), [CreateFlowErrorBody](amazon_appflow/errors/create_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFlowResponse](amazon_appflow/models/create_flow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFlowErrorBody](amazon_appflow/errors/create_flow_error.py)</code>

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
<summary><code>def delete_flow(*, body: DeleteFlowRequest | DeleteFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.delete_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.delete_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFlowErrorBody](amazon_appflow/errors/delete_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFlowErrorBody](amazon_appflow/errors/delete_flow_error.py)</code>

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
<summary><code>def describe_flow(*, body: DescribeFlowRequest | DescribeFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeFlowResponse, DescribeFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.describe_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.describe_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeFlowResponse](amazon_appflow/models/describe_flow_response.py), [DescribeFlowErrorBody](amazon_appflow/errors/describe_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeFlowResponse](amazon_appflow/models/describe_flow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeFlowErrorBody](amazon_appflow/errors/describe_flow_error.py)</code>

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
<summary><code>def describe_flow_execution_records(*, body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeFlowExecutionRecordsResponse, DescribeFlowExecutionRecordsErrorBody]</code></summary>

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
result = client.flows.with_raw_response.describe_flow_execution_records()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFlowExecutionRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowExecutionRecordsErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.describe_flow_execution_records()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFlowExecutionRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlowExecutionRecordsErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[DescribeFlowExecutionRecordsResponse](amazon_appflow/models/describe_flow_execution_records_response.py), [DescribeFlowExecutionRecordsErrorBody](amazon_appflow/errors/describe_flow_execution_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeFlowExecutionRecordsResponse](amazon_appflow/models/describe_flow_execution_records_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeFlowExecutionRecordsErrorBody](amazon_appflow/errors/describe_flow_execution_records_error.py)</code>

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
<summary><code>def list_flows(*, body: ListFlowsRequest | ListFlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFlowsResponse, ListFlowsErrorBody]</code></summary>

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
result = client.flows.with_raw_response.list_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowsErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.list_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlowsErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[ListFlowsResponse](amazon_appflow/models/list_flows_response.py), [ListFlowsErrorBody](amazon_appflow/errors/list_flows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFlowsResponse](amazon_appflow/models/list_flows_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFlowsErrorBody](amazon_appflow/errors/list_flows_error.py)</code>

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
<summary><code>def start_flow(*, body: StartFlowRequest | StartFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartFlowResponse, StartFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.start_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.start_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[StartFlowResponse](amazon_appflow/models/start_flow_response.py), [StartFlowErrorBody](amazon_appflow/errors/start_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartFlowResponse](amazon_appflow/models/start_flow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartFlowErrorBody](amazon_appflow/errors/start_flow_error.py)</code>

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
<summary><code>def stop_flow(*, body: StopFlowRequest | StopFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopFlowResponse, StopFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.stop_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.stop_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[StopFlowResponse](amazon_appflow/models/stop_flow_response.py), [StopFlowErrorBody](amazon_appflow/errors/stop_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopFlowResponse](amazon_appflow/models/stop_flow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopFlowErrorBody](amazon_appflow/errors/stop_flow_error.py)</code>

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
<summary><code>def update_flow(*, body: UpdateFlowRequest | UpdateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]</code></summary>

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
result = client.flows.with_raw_response.update_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFlowErrorBody
```

**Async**

```python
result = await async_client.flows.with_raw_response.update_flow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFlowErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[UpdateFlowResponse](amazon_appflow/models/update_flow_response.py), [UpdateFlowErrorBody](amazon_appflow/errors/update_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFlowResponse](amazon_appflow/models/update_flow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFlowErrorBody](amazon_appflow/errors/update_flow_error.py)</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;[ListTagsForResourceResponse](amazon_appflow/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_appflow/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_appflow/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_appflow/errors/list_tags_for_resource_error.py)</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_appflow/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_appflow/errors/tag_resource_error.py)</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_appflow/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_appflow/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_appflow/errors/untag_resource_error.py)</code>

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

