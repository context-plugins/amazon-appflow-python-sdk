from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_flow_executions_error import CancelFlowExecutionsErrorBody, cancel_flow_executions_error_mapper
from ..errors.create_flow_error import CreateFlowErrorBody, create_flow_error_mapper
from ..errors.delete_flow_error import DeleteFlowErrorBody, delete_flow_error_mapper
from ..errors.describe_flow_error import DescribeFlowErrorBody, describe_flow_error_mapper
from ..errors.describe_flow_execution_records_error import (
    DescribeFlowExecutionRecordsErrorBody,
    describe_flow_execution_records_error_mapper,
)
from ..errors.list_flows_error import ListFlowsErrorBody, list_flows_error_mapper
from ..errors.start_flow_error import StartFlowErrorBody, start_flow_error_mapper
from ..errors.stop_flow_error import StopFlowErrorBody, stop_flow_error_mapper
from ..errors.update_flow_error import UpdateFlowErrorBody, update_flow_error_mapper
from ..models.cancel_flow_executions_request import CancelFlowExecutionsRequest, CancelFlowExecutionsRequestDict
from ..models.cancel_flow_executions_response import CancelFlowExecutionsResponse
from ..models.create_flow_request import CreateFlowRequest, CreateFlowRequestDict
from ..models.create_flow_response import CreateFlowResponse
from ..models.delete_flow_request import DeleteFlowRequest, DeleteFlowRequestDict
from ..models.describe_flow_execution_records_request import (
    DescribeFlowExecutionRecordsRequest,
    DescribeFlowExecutionRecordsRequestDict,
)
from ..models.describe_flow_execution_records_response import DescribeFlowExecutionRecordsResponse
from ..models.describe_flow_request import DescribeFlowRequest, DescribeFlowRequestDict
from ..models.describe_flow_response import DescribeFlowResponse
from ..models.list_flows_request import ListFlowsRequest, ListFlowsRequestDict
from ..models.list_flows_response import ListFlowsResponse
from ..models.start_flow_request import StartFlowRequest, StartFlowRequestDict
from ..models.start_flow_response import StartFlowResponse
from ..models.stop_flow_request import StopFlowRequest, StopFlowRequestDict
from ..models.stop_flow_response import StopFlowResponse
from ..models.update_flow_request import UpdateFlowRequest, UpdateFlowRequestDict
from ..models.update_flow_response import UpdateFlowResponse
from ..server.server import Server


class Flows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FlowsWithRawResponse(client, server, auth)

    def cancel_flow_executions(
        self,
        *,
        body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelFlowExecutionsResponse:
        """Cancels active runs for a flow. You can cancel all of the active runs for a flow, or you can cancel specific
        runs by providing their IDs. You can cancel a flow run only when the run is in progress. You can't cancel a run
        that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started
        yet. To prevent a scheduled run, you can deactivate the flow with the StopFlow action. You cannot resume a run
        after you cancel it. When you send your request, the status for each run becomes CancelStarted. When the
        cancellation completes, the status becomes Canceled. When you cancel a run, you still incur charges for any data
        that the run already processed before the cancellation. If the run had already written some data to the flow
        destination, then that data remains in the destination. If you configured the flow to use a batch API (such as
        the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the
        cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing
        information, see Amazon AppFlow pricing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.cancel_flow_executions(body=body, request_options=request_options))

    def create_flow(
        self,
        *,
        body: CreateFlowRequest | CreateFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFlowResponse:
        """Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile
        before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations,
        however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently
        support flows to multiple destinations at once.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_flow(body=body, request_options=request_options))

    def delete_flow(
        self,
        *,
        body: DeleteFlowRequest | DeleteFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the
        request by checking the flow configuration and status. You can delete flows one at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_flow(body=body, request_options=request_options))

    def describe_flow(
        self,
        *,
        body: DescribeFlowRequest | DescribeFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeFlowResponse:
        """Provides a description of the specified flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is ``ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_flow(body=body, request_options=request_options))

    def describe_flow_execution_records(
        self,
        *,
        body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeFlowExecutionRecordsResponse:
        """Fetches the execution history of the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_flow_execution_records(body=body, request_options=request_options)
        )

    def list_flows(
        self,
        *,
        body: ListFlowsRequest | ListFlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowsResponse:
        """Lists all of the flows associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_flows(body=body, request_options=request_options))

    def start_flow(
        self,
        *,
        body: StartFlowRequest | StartFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartFlowResponse:
        """Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and
        event-triggered flows, this operation activates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ServiceQuotaExceededException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_flow(body=body, request_options=request_options))

    def stop_flow(
        self,
        *,
        body: StopFlowRequest | StopFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopFlowResponse:
        """Deactivates the existing flow. For on-demand flows, this operation returns an unsupportedOperationException
        error message. For schedule and event-triggered flows, this operation deactivates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException UnsupportedOperationException
                ``error`` is ``UnsupportedOperationException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_flow(body=body, request_options=request_options))

    def update_flow(
        self,
        *,
        body: UpdateFlowRequest | UpdateFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFlowResponse:
        """Updates an existing flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_flow(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FlowsWithRawResponse:
        return self._with_raw_response


class AsyncFlows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFlowsWithRawResponse(client, server, auth)

    async def cancel_flow_executions(
        self,
        *,
        body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelFlowExecutionsResponse:
        """Cancels active runs for a flow. You can cancel all of the active runs for a flow, or you can cancel specific
        runs by providing their IDs. You can cancel a flow run only when the run is in progress. You can't cancel a run
        that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started
        yet. To prevent a scheduled run, you can deactivate the flow with the StopFlow action. You cannot resume a run
        after you cancel it. When you send your request, the status for each run becomes CancelStarted. When the
        cancellation completes, the status becomes Canceled. When you cancel a run, you still incur charges for any data
        that the run already processed before the cancellation. If the run had already written some data to the flow
        destination, then that data remains in the destination. If you configured the flow to use a batch API (such as
        the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the
        cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing
        information, see Amazon AppFlow pricing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_flow_executions(body=body, request_options=request_options))

    async def create_flow(
        self,
        *,
        body: CreateFlowRequest | CreateFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFlowResponse:
        """Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile
        before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations,
        however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently
        support flows to multiple destinations at once.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_flow(body=body, request_options=request_options))

    async def delete_flow(
        self,
        *,
        body: DeleteFlowRequest | DeleteFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the
        request by checking the flow configuration and status. You can delete flows one at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_flow(body=body, request_options=request_options))

    async def describe_flow(
        self,
        *,
        body: DescribeFlowRequest | DescribeFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeFlowResponse:
        """Provides a description of the specified flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is ``ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_flow(body=body, request_options=request_options))

    async def describe_flow_execution_records(
        self,
        *,
        body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeFlowExecutionRecordsResponse:
        """Fetches the execution history of the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_flow_execution_records(body=body, request_options=request_options)
        )

    async def list_flows(
        self,
        *,
        body: ListFlowsRequest | ListFlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowsResponse:
        """Lists all of the flows associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_flows(body=body, request_options=request_options))

    async def start_flow(
        self,
        *,
        body: StartFlowRequest | StartFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartFlowResponse:
        """Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and
        event-triggered flows, this operation activates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ServiceQuotaExceededException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_flow(body=body, request_options=request_options))

    async def stop_flow(
        self,
        *,
        body: StopFlowRequest | StopFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopFlowResponse:
        """Deactivates the existing flow. For on-demand flows, this operation returns an unsupportedOperationException
        error message. For schedule and event-triggered flows, this operation deactivates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException UnsupportedOperationException
                ``error`` is ``UnsupportedOperationException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.stop_flow(body=body, request_options=request_options))

    async def update_flow(
        self,
        *,
        body: UpdateFlowRequest | UpdateFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFlowResponse:
        """Updates an existing flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_flow(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFlowsWithRawResponse:
        return self._with_raw_response


class FlowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_flow_executions(
        self,
        *,
        body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelFlowExecutionsResponse, CancelFlowExecutionsErrorBody]:
        """Cancels active runs for a flow. You can cancel all of the active runs for a flow, or you can cancel specific
        runs by providing their IDs. You can cancel a flow run only when the run is in progress. You can't cancel a run
        that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started
        yet. To prevent a scheduled run, you can deactivate the flow with the StopFlow action. You cannot resume a run
        after you cancel it. When you send your request, the status for each run becomes CancelStarted. When the
        cancellation completes, the status becomes Canceled. When you cancel a run, you still incur charges for any data
        that the run already processed before the cancellation. If the run had already written some data to the flow
        destination, then that data remains in the destination. If you configured the flow to use a batch API (such as
        the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the
        cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing
        information, see Amazon AppFlow pricing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cancel-flow-executions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelFlowExecutionsResponse],
            error_mapper=cancel_flow_executions_error_mapper,
            request_options=request_options,
        )

    def create_flow(
        self,
        *,
        body: CreateFlowRequest | CreateFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowResponse, CreateFlowErrorBody]:
        """Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile
        before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations,
        however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently
        support flows to multiple destinations at once.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateFlowRequest | CreateFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFlowResponse],
            error_mapper=create_flow_error_mapper,
            request_options=request_options,
        )

    def delete_flow(
        self,
        *,
        body: DeleteFlowRequest | DeleteFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFlowErrorBody]:
        """Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the
        request by checking the flow configuration and status. You can delete flows one at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteFlowRequest | DeleteFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_flow_error_mapper,
            request_options=request_options,
        )

    def describe_flow(
        self,
        *,
        body: DescribeFlowRequest | DescribeFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFlowResponse, DescribeFlowErrorBody]:
        """Provides a description of the specified flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeFlowRequest | DescribeFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeFlowResponse],
            error_mapper=describe_flow_error_mapper,
            request_options=request_options,
        )

    def describe_flow_execution_records(
        self,
        *,
        body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFlowExecutionRecordsResponse, DescribeFlowExecutionRecordsErrorBody]:
        """Fetches the execution history of the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-flow-execution-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeFlowExecutionRecordsResponse],
            error_mapper=describe_flow_execution_records_error_mapper,
            request_options=request_options,
        )

    def list_flows(
        self,
        *,
        body: ListFlowsRequest | ListFlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowsResponse, ListFlowsErrorBody]:
        """Lists all of the flows associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-flows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFlowsRequest | ListFlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowsResponse],
            error_mapper=list_flows_error_mapper,
            request_options=request_options,
        )

    def start_flow(
        self,
        *,
        body: StartFlowRequest | StartFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartFlowResponse, StartFlowErrorBody]:
        """Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and
        event-triggered flows, this operation activates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/start-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartFlowRequest | StartFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartFlowResponse],
            error_mapper=start_flow_error_mapper,
            request_options=request_options,
        )

    def stop_flow(
        self,
        *,
        body: StopFlowRequest | StopFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopFlowResponse, StopFlowErrorBody]:
        """Deactivates the existing flow. For on-demand flows, this operation returns an unsupportedOperationException
        error message. For schedule and event-triggered flows, this operation deactivates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/stop-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopFlowRequest | StopFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopFlowResponse],
            error_mapper=stop_flow_error_mapper,
            request_options=request_options,
        )

    def update_flow(
        self,
        *,
        body: UpdateFlowRequest | UpdateFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]:
        """Updates an existing flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateFlowRequest | UpdateFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFlowResponse],
            error_mapper=update_flow_error_mapper,
            request_options=request_options,
        )


class AsyncFlowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_flow_executions(
        self,
        *,
        body: CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelFlowExecutionsResponse, CancelFlowExecutionsErrorBody]:
        """Cancels active runs for a flow. You can cancel all of the active runs for a flow, or you can cancel specific
        runs by providing their IDs. You can cancel a flow run only when the run is in progress. You can't cancel a run
        that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started
        yet. To prevent a scheduled run, you can deactivate the flow with the StopFlow action. You cannot resume a run
        after you cancel it. When you send your request, the status for each run becomes CancelStarted. When the
        cancellation completes, the status becomes Canceled. When you cancel a run, you still incur charges for any data
        that the run already processed before the cancellation. If the run had already written some data to the flow
        destination, then that data remains in the destination. If you configured the flow to use a batch API (such as
        the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the
        cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing
        information, see Amazon AppFlow pricing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cancel-flow-executions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelFlowExecutionsRequest | CancelFlowExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelFlowExecutionsResponse],
            error_mapper=cancel_flow_executions_error_mapper,
            request_options=request_options,
        )

    async def create_flow(
        self,
        *,
        body: CreateFlowRequest | CreateFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowResponse, CreateFlowErrorBody]:
        """Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile
        before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations,
        however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently
        support flows to multiple destinations at once.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateFlowRequest | CreateFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFlowResponse],
            error_mapper=create_flow_error_mapper,
            request_options=request_options,
        )

    async def delete_flow(
        self,
        *,
        body: DeleteFlowRequest | DeleteFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFlowErrorBody]:
        """Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the
        request by checking the flow configuration and status. You can delete flows one at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteFlowRequest | DeleteFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_flow_error_mapper,
            request_options=request_options,
        )

    async def describe_flow(
        self,
        *,
        body: DescribeFlowRequest | DescribeFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFlowResponse, DescribeFlowErrorBody]:
        """Provides a description of the specified flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeFlowRequest | DescribeFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeFlowResponse],
            error_mapper=describe_flow_error_mapper,
            request_options=request_options,
        )

    async def describe_flow_execution_records(
        self,
        *,
        body: DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFlowExecutionRecordsResponse, DescribeFlowExecutionRecordsErrorBody]:
        """Fetches the execution history of the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-flow-execution-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeFlowExecutionRecordsRequest | DescribeFlowExecutionRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeFlowExecutionRecordsResponse],
            error_mapper=describe_flow_execution_records_error_mapper,
            request_options=request_options,
        )

    async def list_flows(
        self,
        *,
        body: ListFlowsRequest | ListFlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowsResponse, ListFlowsErrorBody]:
        """Lists all of the flows associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-flows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFlowsRequest | ListFlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowsResponse],
            error_mapper=list_flows_error_mapper,
            request_options=request_options,
        )

    async def start_flow(
        self,
        *,
        body: StartFlowRequest | StartFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartFlowResponse, StartFlowErrorBody]:
        """Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and
        event-triggered flows, this operation activates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/start-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartFlowRequest | StartFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartFlowResponse],
            error_mapper=start_flow_error_mapper,
            request_options=request_options,
        )

    async def stop_flow(
        self,
        *,
        body: StopFlowRequest | StopFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopFlowResponse, StopFlowErrorBody]:
        """Deactivates the existing flow. For on-demand flows, this operation returns an unsupportedOperationException
        error message. For schedule and event-triggered flows, this operation deactivates the flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/stop-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopFlowRequest | StopFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopFlowResponse],
            error_mapper=stop_flow_error_mapper,
            request_options=request_options,
        )

    async def update_flow(
        self,
        *,
        body: UpdateFlowRequest | UpdateFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFlowResponse, UpdateFlowErrorBody]:
        """Updates an existing flow.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-flow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateFlowRequest | UpdateFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFlowResponse],
            error_mapper=update_flow_error_mapper,
            request_options=request_options,
        )
