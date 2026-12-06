<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connectors — operations

Accessor: `client.connectors` · Source: `amazon_appflow/apis/connectors.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connectors.create_connector_profile

- **Route**: `POST /create-connector-profile`
- **Auth**: `sigv4`
- **Signature**: `def create_connector_profile(*, body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConnectorProfileResponse`
- **Returns (raw)**: `ApiResult[CreateConnectorProfileResponse, CreateConnectorProfileErrorBody]`
- **Error**: `CreateConnectorProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ConnectorAuthenticationException` [401] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateConnectorProfileRequest` | `amazon_appflow/models/create_connector_profile_request.py` |
| `CreateConnectorProfileRequestDict` | `amazon_appflow/models/create_connector_profile_request.py` |
| `CreateConnectorProfileResponse` | `amazon_appflow/models/create_connector_profile_response.py` |
| `CreateConnectorProfileErrorBody` | `amazon_appflow/errors/create_connector_profile_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.delete_connector_profile

- **Route**: `POST /delete-connector-profile`
- **Auth**: `sigv4`
- **Signature**: `def delete_connector_profile(*, body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConnectorProfileErrorBody]`
- **Error**: `DeleteConnectorProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectorProfileRequest` | `amazon_appflow/models/delete_connector_profile_request.py` |
| `DeleteConnectorProfileRequestDict` | `amazon_appflow/models/delete_connector_profile_request.py` |
| `DeleteConnectorProfileErrorBody` | `amazon_appflow/errors/delete_connector_profile_error.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.describe_connector

- **Route**: `POST /describe-connector`
- **Auth**: `sigv4`
- **Signature**: `def describe_connector(*, body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeConnectorResponse`
- **Returns (raw)**: `ApiResult[DescribeConnectorResponse, DescribeConnectorErrorBody]`
- **Error**: `DescribeConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeConnectorRequest` | `amazon_appflow/models/describe_connector_request.py` |
| `DescribeConnectorRequestDict` | `amazon_appflow/models/describe_connector_request.py` |
| `DescribeConnectorResponse` | `amazon_appflow/models/describe_connector_response.py` |
| `DescribeConnectorErrorBody` | `amazon_appflow/errors/describe_connector_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.describe_connector_entity

- **Route**: `POST /describe-connector-entity`
- **Auth**: `sigv4`
- **Signature**: `def describe_connector_entity(*, body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeConnectorEntityResponse`
- **Returns (raw)**: `ApiResult[DescribeConnectorEntityResponse, DescribeConnectorEntityErrorBody]`
- **Error**: `DescribeConnectorEntityErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeConnectorEntityRequest` | `amazon_appflow/models/describe_connector_entity_request.py` |
| `DescribeConnectorEntityRequestDict` | `amazon_appflow/models/describe_connector_entity_request.py` |
| `DescribeConnectorEntityResponse` | `amazon_appflow/models/describe_connector_entity_response.py` |
| `DescribeConnectorEntityErrorBody` | `amazon_appflow/errors/describe_connector_entity_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.describe_connector_profiles

- **Route**: `POST /describe-connector-profiles`
- **Auth**: `sigv4`
- **Signature**: `def describe_connector_profiles(*, body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeConnectorProfilesResponse`
- **Returns (raw)**: `ApiResult[DescribeConnectorProfilesResponse, DescribeConnectorProfilesErrorBody]`
- **Error**: `DescribeConnectorProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeConnectorProfilesRequest` | `amazon_appflow/models/describe_connector_profiles_request.py` |
| `DescribeConnectorProfilesRequestDict` | `amazon_appflow/models/describe_connector_profiles_request.py` |
| `DescribeConnectorProfilesResponse` | `amazon_appflow/models/describe_connector_profiles_response.py` |
| `DescribeConnectorProfilesErrorBody` | `amazon_appflow/errors/describe_connector_profiles_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.describe_connectors

- **Route**: `POST /describe-connectors`
- **Auth**: `sigv4`
- **Signature**: `def describe_connectors(*, body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeConnectorsResponse`
- **Returns (raw)**: `ApiResult[DescribeConnectorsResponse, DescribeConnectorsErrorBody]`
- **Error**: `DescribeConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeConnectorsRequest` | `amazon_appflow/models/describe_connectors_request.py` |
| `DescribeConnectorsRequestDict` | `amazon_appflow/models/describe_connectors_request.py` |
| `DescribeConnectorsResponse` | `amazon_appflow/models/describe_connectors_response.py` |
| `DescribeConnectorsErrorBody` | `amazon_appflow/errors/describe_connectors_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.list_connector_entities

- **Route**: `POST /list-connector-entities`
- **Auth**: `sigv4`
- **Signature**: `def list_connector_entities(*, body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConnectorEntitiesResponse`
- **Returns (raw)**: `ApiResult[ListConnectorEntitiesResponse, ListConnectorEntitiesErrorBody]`
- **Error**: `ListConnectorEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectorEntitiesRequest` | `amazon_appflow/models/list_connector_entities_request.py` |
| `ListConnectorEntitiesRequestDict` | `amazon_appflow/models/list_connector_entities_request.py` |
| `ListConnectorEntitiesResponse` | `amazon_appflow/models/list_connector_entities_response.py` |
| `ListConnectorEntitiesErrorBody` | `amazon_appflow/errors/list_connector_entities_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.list_connectors

- **Route**: `POST /list-connectors`
- **Auth**: `sigv4`
- **Signature**: `def list_connectors(*, body: ListConnectorsRequest | ListConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConnectorsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]`
- **Error**: `ListConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectorsRequest` | `amazon_appflow/models/list_connectors_request.py` |
| `ListConnectorsRequestDict` | `amazon_appflow/models/list_connectors_request.py` |
| `ListConnectorsResponse` | `amazon_appflow/models/list_connectors_response.py` |
| `ListConnectorsErrorBody` | `amazon_appflow/errors/list_connectors_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.register_connector

- **Route**: `POST /register-connector`
- **Auth**: `sigv4`
- **Signature**: `def register_connector(*, body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterConnectorResponse`
- **Returns (raw)**: `ApiResult[RegisterConnectorResponse, RegisterConnectorErrorBody]`
- **Error**: `RegisterConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegisterConnectorRequest` | `amazon_appflow/models/register_connector_request.py` |
| `RegisterConnectorRequestDict` | `amazon_appflow/models/register_connector_request.py` |
| `RegisterConnectorResponse` | `amazon_appflow/models/register_connector_response.py` |
| `RegisterConnectorErrorBody` | `amazon_appflow/errors/register_connector_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_appflow/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_appflow/models/throttling_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.reset_connector_metadata_cache

- **Route**: `POST /reset-connector-metadata-cache`
- **Auth**: `sigv4`
- **Signature**: `def reset_connector_metadata_cache(*, body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResetConnectorMetadataCacheErrorBody]`
- **Error**: `ResetConnectorMetadataCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetConnectorMetadataCacheRequest` | `amazon_appflow/models/reset_connector_metadata_cache_request.py` |
| `ResetConnectorMetadataCacheRequestDict` | `amazon_appflow/models/reset_connector_metadata_cache_request.py` |
| `ResetConnectorMetadataCacheErrorBody` | `amazon_appflow/errors/reset_connector_metadata_cache_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.unregister_connector

- **Route**: `POST /unregister-connector`
- **Auth**: `sigv4`
- **Signature**: `def unregister_connector(*, body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UnregisterConnectorErrorBody]`
- **Error**: `UnregisterConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UnregisterConnectorRequest` | `amazon_appflow/models/unregister_connector_request.py` |
| `UnregisterConnectorRequestDict` | `amazon_appflow/models/unregister_connector_request.py` |
| `UnregisterConnectorErrorBody` | `amazon_appflow/errors/unregister_connector_error.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.update_connector_profile

- **Route**: `POST /update-connector-profile`
- **Auth**: `sigv4`
- **Signature**: `def update_connector_profile(*, body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateConnectorProfileResponse`
- **Returns (raw)**: `ApiResult[UpdateConnectorProfileResponse, UpdateConnectorProfileErrorBody]`
- **Error**: `UpdateConnectorProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ConnectorAuthenticationException` [401] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateConnectorProfileRequest` | `amazon_appflow/models/update_connector_profile_request.py` |
| `UpdateConnectorProfileRequestDict` | `amazon_appflow/models/update_connector_profile_request.py` |
| `UpdateConnectorProfileResponse` | `amazon_appflow/models/update_connector_profile_response.py` |
| `UpdateConnectorProfileErrorBody` | `amazon_appflow/errors/update_connector_profile_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.connectors.update_connector_registration

- **Route**: `POST /update-connector-registration`
- **Auth**: `sigv4`
- **Signature**: `def update_connector_registration(*, body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateConnectorRegistrationResponse`
- **Returns (raw)**: `ApiResult[UpdateConnectorRegistrationResponse, UpdateConnectorRegistrationErrorBody]`
- **Error**: `UpdateConnectorRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateConnectorRegistrationRequest` | `amazon_appflow/models/update_connector_registration_request.py` |
| `UpdateConnectorRegistrationRequestDict` | `amazon_appflow/models/update_connector_registration_request.py` |
| `UpdateConnectorRegistrationResponse` | `amazon_appflow/models/update_connector_registration_response.py` |
| `UpdateConnectorRegistrationErrorBody` | `amazon_appflow/errors/update_connector_registration_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_appflow/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_appflow/models/throttling_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

