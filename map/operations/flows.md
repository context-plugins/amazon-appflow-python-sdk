<!-- Generated file — do not edit; regenerated with the SDK. -->

# Flows — operations

Accessor: `client.flows` · Source: `amazon_appflow/apis/flows.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.flows.cancel_flow_executions

- **Route**: `POST /cancel-flow-executions`
- **Auth**: `sigv4`
- **Signature**: `def cancel_flow_executions(*, body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelFlowExecutionsResponse`
- **Returns (raw)**: `ApiResult[CancelFlowExecutionsResponse, CancelFlowExecutionsErrorBody]`
- **Error**: `CancelFlowExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelFlowExecutionsRequest` | `amazon_appflow/models/cancel_flow_executions_request.py` |
| `CancelFlowExecutionsRequestDict` | `amazon_appflow/models/cancel_flow_executions_request.py` |
| `CancelFlowExecutionsResponse` | `amazon_appflow/models/cancel_flow_executions_response.py` |
| `CancelFlowExecutionsErrorBody` | `amazon_appflow/errors/cancel_flow_executions_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_appflow/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_appflow/models/throttling_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.create_flow

- **Route**: `POST /create-flow`
- **Auth**: `sigv4`
- **Signature**: `def create_flow(*, body: CreateFlowRequest | CreateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFlowResponse`
- **Returns (raw)**: `ApiResult[CreateFlowResponse, CreateFlowErrorBody]`
- **Error**: `CreateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateFlowRequest` | `amazon_appflow/models/create_flow_request.py` |
| `CreateFlowRequestDict` | `amazon_appflow/models/create_flow_request.py` |
| `CreateFlowResponse` | `amazon_appflow/models/create_flow_response.py` |
| `CreateFlowErrorBody` | `amazon_appflow/errors/create_flow_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_appflow/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.delete_flow

- **Route**: `POST /delete-flow`
- **Auth**: `sigv4`
- **Signature**: `def delete_flow(*, body: DeleteFlowRequest | DeleteFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFlowErrorBody]`
- **Error**: `DeleteFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFlowRequest` | `amazon_appflow/models/delete_flow_request.py` |
| `DeleteFlowRequestDict` | `amazon_appflow/models/delete_flow_request.py` |
| `DeleteFlowErrorBody` | `amazon_appflow/errors/delete_flow_error.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.describe_flow

- **Route**: `POST /describe-flow`
- **Auth**: `sigv4`
- **Signature**: `def describe_flow(*, body: DescribeFlowRequest | DescribeFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeFlowResponse`
- **Returns (raw)**: `ApiResult[DescribeFlowResponse, DescribeFlowErrorBody]`
- **Error**: `DescribeFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeFlowRequest` | `amazon_appflow/models/describe_flow_request.py` |
| `DescribeFlowRequestDict` | `amazon_appflow/models/describe_flow_request.py` |
| `DescribeFlowResponse` | `amazon_appflow/models/describe_flow_response.py` |
| `DescribeFlowErrorBody` | `amazon_appflow/errors/describe_flow_error.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.describe_flow_execution_records

- **Route**: `POST /describe-flow-execution-records`
- **Auth**: `sigv4`
- **Signature**: `def describe_flow_execution_records(*, body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeFlowExecutionRecordsResponse`
- **Returns (raw)**: `ApiResult[DescribeFlowExecutionRecordsResponse, DescribeFlowExecutionRecordsErrorBody]`
- **Error**: `DescribeFlowExecutionRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeFlowExecutionRecordsRequest` | `amazon_appflow/models/describe_flow_execution_records_request.py` |
| `DescribeFlowExecutionRecordsRequestDict` | `amazon_appflow/models/describe_flow_execution_records_request.py` |
| `DescribeFlowExecutionRecordsResponse` | `amazon_appflow/models/describe_flow_execution_records_response.py` |
| `DescribeFlowExecutionRecordsErrorBody` | `amazon_appflow/errors/describe_flow_execution_records_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.list_flows

- **Route**: `POST /list-flows`
- **Auth**: `sigv4`
- **Signature**: `def list_flows(*, body: ListFlowsRequest | ListFlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFlowsResponse`
- **Returns (raw)**: `ApiResult[ListFlowsResponse, ListFlowsErrorBody]`
- **Error**: `ListFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFlowsRequest` | `amazon_appflow/models/list_flows_request.py` |
| `ListFlowsRequestDict` | `amazon_appflow/models/list_flows_request.py` |
| `ListFlowsResponse` | `amazon_appflow/models/list_flows_response.py` |
| `ListFlowsErrorBody` | `amazon_appflow/errors/list_flows_error.py` |
| `ValidationException` | `amazon_appflow/models/validation_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.start_flow

- **Route**: `POST /start-flow`
- **Auth**: `sigv4`
- **Signature**: `def start_flow(*, body: StartFlowRequest | StartFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartFlowResponse`
- **Returns (raw)**: `ApiResult[StartFlowResponse, StartFlowErrorBody]`
- **Error**: `StartFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartFlowRequest` | `amazon_appflow/models/start_flow_request.py` |
| `StartFlowRequestDict` | `amazon_appflow/models/start_flow_request.py` |
| `StartFlowResponse` | `amazon_appflow/models/start_flow_response.py` |
| `StartFlowErrorBody` | `amazon_appflow/errors/start_flow_error.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.stop_flow

- **Route**: `POST /stop-flow`
- **Auth**: `sigv4`
- **Signature**: `def stop_flow(*, body: StopFlowRequest | StopFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StopFlowResponse`
- **Returns (raw)**: `ApiResult[StopFlowResponse, StopFlowErrorBody]`
- **Error**: `StopFlowErrorBody` — **Case A (typed)**
- **Error arms**: `UnsupportedOperationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopFlowRequest` | `amazon_appflow/models/stop_flow_request.py` |
| `StopFlowRequestDict` | `amazon_appflow/models/stop_flow_request.py` |
| `StopFlowResponse` | `amazon_appflow/models/stop_flow_response.py` |
| `StopFlowErrorBody` | `amazon_appflow/errors/stop_flow_error.py` |
| `UnsupportedOperationException` | `amazon_appflow/models/unsupported_operation_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

### client.flows.update_flow

- **Route**: `POST /update-flow`
- **Auth**: `sigv4`
- **Signature**: `def update_flow(*, body: UpdateFlowRequest | UpdateFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateFlowResponse`
- **Returns (raw)**: `ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]`
- **Error**: `UpdateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectorServerException` [400] · `ConnectorAuthenticationException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateFlowRequest` | `amazon_appflow/models/update_flow_request.py` |
| `UpdateFlowRequestDict` | `amazon_appflow/models/update_flow_request.py` |
| `UpdateFlowResponse` | `amazon_appflow/models/update_flow_response.py` |
| `UpdateFlowErrorBody` | `amazon_appflow/errors/update_flow_error.py` |
| `ConnectorServerException` | `amazon_appflow/models/connector_server_exception.py` |
| `ConnectorAuthenticationException` | `amazon_appflow/models/connector_authentication_exception.py` |
| `ServiceQuotaExceededException` | `amazon_appflow/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_appflow/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_appflow/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_appflow/models/conflict_exception.py` |
| `InternalServerException` | `amazon_appflow/models/internal_server_exception.py` |

