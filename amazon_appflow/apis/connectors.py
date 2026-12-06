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
from ..errors.create_connector_profile_error import (
    CreateConnectorProfileErrorBody,
    create_connector_profile_error_mapper,
)
from ..errors.delete_connector_profile_error import (
    DeleteConnectorProfileErrorBody,
    delete_connector_profile_error_mapper,
)
from ..errors.describe_connector_entity_error import (
    DescribeConnectorEntityErrorBody,
    describe_connector_entity_error_mapper,
)
from ..errors.describe_connector_error import DescribeConnectorErrorBody, describe_connector_error_mapper
from ..errors.describe_connector_profiles_error import (
    DescribeConnectorProfilesErrorBody,
    describe_connector_profiles_error_mapper,
)
from ..errors.describe_connectors_error import DescribeConnectorsErrorBody, describe_connectors_error_mapper
from ..errors.list_connector_entities_error import ListConnectorEntitiesErrorBody, list_connector_entities_error_mapper
from ..errors.list_connectors_error import ListConnectorsErrorBody, list_connectors_error_mapper
from ..errors.register_connector_error import RegisterConnectorErrorBody, register_connector_error_mapper
from ..errors.reset_connector_metadata_cache_error import (
    ResetConnectorMetadataCacheErrorBody,
    reset_connector_metadata_cache_error_mapper,
)
from ..errors.unregister_connector_error import UnregisterConnectorErrorBody, unregister_connector_error_mapper
from ..errors.update_connector_profile_error import (
    UpdateConnectorProfileErrorBody,
    update_connector_profile_error_mapper,
)
from ..errors.update_connector_registration_error import (
    UpdateConnectorRegistrationErrorBody,
    update_connector_registration_error_mapper,
)
from ..models.create_connector_profile_request import CreateConnectorProfileRequest, CreateConnectorProfileRequestDict
from ..models.create_connector_profile_response import CreateConnectorProfileResponse
from ..models.delete_connector_profile_request import DeleteConnectorProfileRequest, DeleteConnectorProfileRequestDict
from ..models.describe_connector_entity_request import (
    DescribeConnectorEntityRequest,
    DescribeConnectorEntityRequestDict,
)
from ..models.describe_connector_entity_response import DescribeConnectorEntityResponse
from ..models.describe_connector_profiles_request import (
    DescribeConnectorProfilesRequest,
    DescribeConnectorProfilesRequestDict,
)
from ..models.describe_connector_profiles_response import DescribeConnectorProfilesResponse
from ..models.describe_connector_request import DescribeConnectorRequest, DescribeConnectorRequestDict
from ..models.describe_connector_response import DescribeConnectorResponse
from ..models.describe_connectors_request import DescribeConnectorsRequest, DescribeConnectorsRequestDict
from ..models.describe_connectors_response import DescribeConnectorsResponse
from ..models.list_connector_entities_request import ListConnectorEntitiesRequest, ListConnectorEntitiesRequestDict
from ..models.list_connector_entities_response import ListConnectorEntitiesResponse
from ..models.list_connectors_request import ListConnectorsRequest, ListConnectorsRequestDict
from ..models.list_connectors_response import ListConnectorsResponse
from ..models.register_connector_request import RegisterConnectorRequest, RegisterConnectorRequestDict
from ..models.register_connector_response import RegisterConnectorResponse
from ..models.reset_connector_metadata_cache_request import (
    ResetConnectorMetadataCacheRequest,
    ResetConnectorMetadataCacheRequestDict,
)
from ..models.unregister_connector_request import UnregisterConnectorRequest, UnregisterConnectorRequestDict
from ..models.update_connector_profile_request import UpdateConnectorProfileRequest, UpdateConnectorProfileRequestDict
from ..models.update_connector_profile_response import UpdateConnectorProfileResponse
from ..models.update_connector_registration_request import (
    UpdateConnectorRegistrationRequest,
    UpdateConnectorRegistrationRequestDict,
)
from ..models.update_connector_registration_response import UpdateConnectorRegistrationResponse
from ..server.server import Server


class Connectors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectorsWithRawResponse(client, server, auth)

    def create_connector_profile(
        self,
        *,
        body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectorProfileResponse:
        """Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of
        100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota
        allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each
        connector profile that you create, you can provide the credentials and properties for only one connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ConnectorAuthenticationException InternalServerException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ConnectorAuthenticationException | ServiceQuotaExceededException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_connector_profile(body=body, request_options=request_options))

    def delete_connector_profile(
        self,
        *,
        body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables you to delete an existing connector profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_connector_profile(body=body, request_options=request_options))

    def describe_connector(
        self,
        *,
        body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeConnectorResponse:
        """Describes the given custom connector registered in your Amazon Web Services account. This API can be used for
        custom connectors that are registered in your account and also for Amazon authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_connector(body=body, request_options=request_options))

    def describe_connector_entity(
        self,
        *,
        body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeConnectorEntityResponse:
        """Provides details regarding the entity used with the connector, with a description of the data model for each
        field in that entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConnectorAuthenticationException ConnectorServerException; ValidationException
                InternalServerException ResourceNotFoundException ``error`` is ``ConnectorServerException |
                ConnectorAuthenticationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_connector_entity(body=body, request_options=request_options))

    def describe_connector_profiles(
        self,
        *,
        body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeConnectorProfilesResponse:
        """Returns a list of connector-profile details matching the provided connector-profile names and
        connector-types. Both input lists are optional, and you can use them to filter the result. If no names or
        connector-types are provided, returns all connector profiles in a paginated form. If there is no match, this
        operation returns an empty list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_connector_profiles(body=body, request_options=request_options))

    def describe_connectors(
        self,
        *,
        body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeConnectorsResponse:
        """Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a
        connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors
        than can be returned in one page, the response contains a nextToken object, which can be be passed in to the
        next call to the DescribeConnectors API operation to retrieve the next page.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_connectors(body=body, request_options=request_options))

    def list_connector_entities(
        self,
        *,
        body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorEntitiesResponse:
        """Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query
        Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConnectorAuthenticationException ConnectorServerException; ValidationException
                InternalServerException ResourceNotFoundException ``error`` is ``ConnectorServerException |
                ConnectorAuthenticationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_connector_entities(body=body, request_options=request_options))

    def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only
        custom connectors registered in this account, not the Amazon Web Services authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_connectors(body=body, request_options=request_options))

    def register_connector(
        self,
        *,
        body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterConnectorResponse:
        """Registers a new custom connector with your Amazon Web Services account. Before you can register the
        connector, you must deploy the associated AWS lambda function in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.register_connector(body=body, request_options=request_options))

    def reset_connector_metadata_cache(
        self,
        *,
        body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when
        you want Amazon AppFlow to return the latest information about the data that you have in a source application.
        Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or
        DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the
        number of API requests that it must send to the source application. Amazon AppFlow automatically resets the
        cache once every hour, but you can use this action when you want to get the latest metadata right away.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | ResourceNotFoundException | ConflictException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.reset_connector_metadata_cache(body=body, request_options=request_options)
        )

    def unregister_connector(
        self,
        *,
        body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unregisters the custom connector registered in your account that matches the connector label provided in the
        request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.unregister_connector(body=body, request_options=request_options))

    def update_connector_profile(
        self,
        *,
        body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectorProfileResponse:
        """Updates a given connector profile associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ConnectorAuthenticationException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ConnectorAuthenticationException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_connector_profile(body=body, request_options=request_options))

    def update_connector_registration(
        self,
        *,
        body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectorRegistrationResponse:
        """Updates a custom connector that you've previously registered. This operation updates the connector with one
        of the following: The latest version of the AWS Lambda function that's assigned to the connector A new AWS
        Lambda function that you specify

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_connector_registration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ConnectorsWithRawResponse:
        return self._with_raw_response


class AsyncConnectors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectorsWithRawResponse(client, server, auth)

    async def create_connector_profile(
        self,
        *,
        body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectorProfileResponse:
        """Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of
        100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota
        allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each
        connector profile that you create, you can provide the credentials and properties for only one connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ConnectorAuthenticationException InternalServerException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ConnectorAuthenticationException | ServiceQuotaExceededException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_connector_profile(body=body, request_options=request_options)
        )

    async def delete_connector_profile(
        self,
        *,
        body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables you to delete an existing connector profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connector_profile(body=body, request_options=request_options)
        )

    async def describe_connector(
        self,
        *,
        body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeConnectorResponse:
        """Describes the given custom connector registered in your Amazon Web Services account. This API can be used for
        custom connectors that are registered in your account and also for Amazon authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_connector(body=body, request_options=request_options))

    async def describe_connector_entity(
        self,
        *,
        body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeConnectorEntityResponse:
        """Provides details regarding the entity used with the connector, with a description of the data model for each
        field in that entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConnectorAuthenticationException ConnectorServerException; ValidationException
                InternalServerException ResourceNotFoundException ``error`` is ``ConnectorServerException |
                ConnectorAuthenticationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_connector_entity(body=body, request_options=request_options)
        )

    async def describe_connector_profiles(
        self,
        *,
        body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeConnectorProfilesResponse:
        """Returns a list of connector-profile details matching the provided connector-profile names and
        connector-types. Both input lists are optional, and you can use them to filter the result. If no names or
        connector-types are provided, returns all connector profiles in a paginated form. If there is no match, this
        operation returns an empty list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_connector_profiles(body=body, request_options=request_options)
        )

    async def describe_connectors(
        self,
        *,
        body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeConnectorsResponse:
        """Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a
        connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors
        than can be returned in one page, the response contains a nextToken object, which can be be passed in to the
        next call to the DescribeConnectors API operation to retrieve the next page.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_connectors(body=body, request_options=request_options))

    async def list_connector_entities(
        self,
        *,
        body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorEntitiesResponse:
        """Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query
        Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConnectorAuthenticationException ConnectorServerException; ValidationException
                InternalServerException ResourceNotFoundException ``error`` is ``ConnectorServerException |
                ConnectorAuthenticationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_connector_entities(body=body, request_options=request_options))

    async def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only
        custom connectors registered in this account, not the Amazon Web Services authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_connectors(body=body, request_options=request_options))

    async def register_connector(
        self,
        *,
        body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterConnectorResponse:
        """Registers a new custom connector with your Amazon Web Services account. Before you can register the
        connector, you must deploy the associated AWS lambda function in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.register_connector(body=body, request_options=request_options))

    async def reset_connector_metadata_cache(
        self,
        *,
        body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when
        you want Amazon AppFlow to return the latest information about the data that you have in a source application.
        Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or
        DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the
        number of API requests that it must send to the source application. Amazon AppFlow automatically resets the
        cache once every hour, but you can use this action when you want to get the latest metadata right away.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | ResourceNotFoundException | ConflictException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reset_connector_metadata_cache(body=body, request_options=request_options)
        )

    async def unregister_connector(
        self,
        *,
        body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unregisters the custom connector registered in your account that matches the connector label provided in the
        request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ``error`` is
                ``ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.unregister_connector(body=body, request_options=request_options))

    async def update_connector_profile(
        self,
        *,
        body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectorProfileResponse:
        """Updates a given connector profile associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ConnectorAuthenticationException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ValidationException |
                ConnectorAuthenticationException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_connector_profile(body=body, request_options=request_options)
        )

    async def update_connector_registration(
        self,
        *,
        body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectorRegistrationResponse:
        """Updates a custom connector that you've previously registered. This operation updates the connector with one
        of the following: The latest version of the AWS Lambda function that's assigned to the connector A new AWS
        Lambda function that you specify

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ConnectorAuthenticationException ConnectorServerException;
                ValidationException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ``error`` is ``ConnectorServerException | ConnectorAuthenticationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_connector_registration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncConnectorsWithRawResponse:
        return self._with_raw_response


class ConnectorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connector_profile(
        self,
        *,
        body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorProfileResponse, CreateConnectorProfileErrorBody]:
        """Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of
        100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota
        allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each
        connector profile that you create, you can provide the credentials and properties for only one connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectorProfileResponse],
            error_mapper=create_connector_profile_error_mapper,
            request_options=request_options,
        )

    def delete_connector_profile(
        self,
        *,
        body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConnectorProfileErrorBody]:
        """Enables you to delete an existing connector profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_connector_profile_error_mapper,
            request_options=request_options,
        )

    def describe_connector(
        self,
        *,
        body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorResponse, DescribeConnectorErrorBody]:
        """Describes the given custom connector registered in your Amazon Web Services account. This API can be used for
        custom connectors that are registered in your account and also for Amazon authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorRequest | DescribeConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeConnectorResponse],
            error_mapper=describe_connector_error_mapper,
            request_options=request_options,
        )

    def describe_connector_entity(
        self,
        *,
        body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorEntityResponse, DescribeConnectorEntityErrorBody]:
        """Provides details regarding the entity used with the connector, with a description of the data model for each
        field in that entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector-entity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeConnectorEntityResponse],
            error_mapper=describe_connector_entity_error_mapper,
            request_options=request_options,
        )

    def describe_connector_profiles(
        self,
        *,
        body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorProfilesResponse, DescribeConnectorProfilesErrorBody]:
        """Returns a list of connector-profile details matching the provided connector-profile names and
        connector-types. Both input lists are optional, and you can use them to filter the result. If no names or
        connector-types are provided, returns all connector profiles in a paginated form. If there is no match, this
        operation returns an empty list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeConnectorProfilesResponse],
            error_mapper=describe_connector_profiles_error_mapper,
            request_options=request_options,
        )

    def describe_connectors(
        self,
        *,
        body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorsResponse, DescribeConnectorsErrorBody]:
        """Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a
        connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors
        than can be returned in one page, the response contains a nextToken object, which can be be passed in to the
        next call to the DescribeConnectors API operation to retrieve the next page.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorsRequest | DescribeConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeConnectorsResponse],
            error_mapper=describe_connectors_error_mapper,
            request_options=request_options,
        )

    def list_connector_entities(
        self,
        *,
        body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorEntitiesResponse, ListConnectorEntitiesErrorBody]:
        """Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query
        Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-connector-entities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorEntitiesResponse],
            error_mapper=list_connector_entities_error_mapper,
            request_options=request_options,
        )

    def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only
        custom connectors registered in this account, not the Amazon Web Services authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-connectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorsRequest | ListConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    def register_connector(
        self,
        *,
        body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterConnectorResponse, RegisterConnectorErrorBody]:
        """Registers a new custom connector with your Amazon Web Services account. Before you can register the
        connector, you must deploy the associated AWS lambda function in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/register-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegisterConnectorRequest | RegisterConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterConnectorResponse],
            error_mapper=register_connector_error_mapper,
            request_options=request_options,
        )

    def reset_connector_metadata_cache(
        self,
        *,
        body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResetConnectorMetadataCacheErrorBody]:
        """Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when
        you want Amazon AppFlow to return the latest information about the data that you have in a source application.
        Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or
        DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the
        number of API requests that it must send to the source application. Amazon AppFlow automatically resets the
        cache once every hour, but you can use this action when you want to get the latest metadata right away.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-connector-metadata-cache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=reset_connector_metadata_cache_error_mapper,
            request_options=request_options,
        )

    def unregister_connector(
        self,
        *,
        body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnregisterConnectorErrorBody]:
        """Unregisters the custom connector registered in your account that matches the connector label provided in the
        request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/unregister-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnregisterConnectorRequest | UnregisterConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=unregister_connector_error_mapper,
            request_options=request_options,
        )

    def update_connector_profile(
        self,
        *,
        body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorProfileResponse, UpdateConnectorProfileErrorBody]:
        """Updates a given connector profile associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectorProfileResponse],
            error_mapper=update_connector_profile_error_mapper,
            request_options=request_options,
        )

    def update_connector_registration(
        self,
        *,
        body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorRegistrationResponse, UpdateConnectorRegistrationErrorBody]:
        """Updates a custom connector that you've previously registered. This operation updates the connector with one
        of the following: The latest version of the AWS Lambda function that's assigned to the connector A new AWS
        Lambda function that you specify

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-connector-registration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectorRegistrationResponse],
            error_mapper=update_connector_registration_error_mapper,
            request_options=request_options,
        )


class AsyncConnectorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connector_profile(
        self,
        *,
        body: CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorProfileResponse, CreateConnectorProfileErrorBody]:
        """Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of
        100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota
        allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each
        connector profile that you create, you can provide the credentials and properties for only one connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/create-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateConnectorProfileRequest | CreateConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectorProfileResponse],
            error_mapper=create_connector_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_connector_profile(
        self,
        *,
        body: DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConnectorProfileErrorBody]:
        """Enables you to delete an existing connector profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delete-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteConnectorProfileRequest | DeleteConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_connector_profile_error_mapper,
            request_options=request_options,
        )

    async def describe_connector(
        self,
        *,
        body: DescribeConnectorRequest | DescribeConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorResponse, DescribeConnectorErrorBody]:
        """Describes the given custom connector registered in your Amazon Web Services account. This API can be used for
        custom connectors that are registered in your account and also for Amazon authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorRequest | DescribeConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeConnectorResponse],
            error_mapper=describe_connector_error_mapper,
            request_options=request_options,
        )

    async def describe_connector_entity(
        self,
        *,
        body: DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorEntityResponse, DescribeConnectorEntityErrorBody]:
        """Provides details regarding the entity used with the connector, with a description of the data model for each
        field in that entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector-entity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorEntityRequest | DescribeConnectorEntityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeConnectorEntityResponse],
            error_mapper=describe_connector_entity_error_mapper,
            request_options=request_options,
        )

    async def describe_connector_profiles(
        self,
        *,
        body: DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorProfilesResponse, DescribeConnectorProfilesErrorBody]:
        """Returns a list of connector-profile details matching the provided connector-profile names and
        connector-types. Both input lists are optional, and you can use them to filter the result. If no names or
        connector-types are provided, returns all connector profiles in a paginated form. If there is no match, this
        operation returns an empty list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connector-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorProfilesRequest | DescribeConnectorProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeConnectorProfilesResponse],
            error_mapper=describe_connector_profiles_error_mapper,
            request_options=request_options,
        )

    async def describe_connectors(
        self,
        *,
        body: DescribeConnectorsRequest | DescribeConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeConnectorsResponse, DescribeConnectorsErrorBody]:
        """Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a
        connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors
        than can be returned in one page, the response contains a nextToken object, which can be be passed in to the
        next call to the DescribeConnectors API operation to retrieve the next page.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describe-connectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeConnectorsRequest | DescribeConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeConnectorsResponse],
            error_mapper=describe_connectors_error_mapper,
            request_options=request_options,
        )

    async def list_connector_entities(
        self,
        *,
        body: ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorEntitiesResponse, ListConnectorEntitiesErrorBody]:
        """Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query
        Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-connector-entities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorEntitiesRequest | ListConnectorEntitiesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorEntitiesResponse],
            error_mapper=list_connector_entities_error_mapper,
            request_options=request_options,
        )

    async def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only
        custom connectors registered in this account, not the Amazon Web Services authored connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/list-connectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorsRequest | ListConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    async def register_connector(
        self,
        *,
        body: RegisterConnectorRequest | RegisterConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterConnectorResponse, RegisterConnectorErrorBody]:
        """Registers a new custom connector with your Amazon Web Services account. Before you can register the
        connector, you must deploy the associated AWS lambda function in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/register-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegisterConnectorRequest | RegisterConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterConnectorResponse],
            error_mapper=register_connector_error_mapper,
            request_options=request_options,
        )

    async def reset_connector_metadata_cache(
        self,
        *,
        body: ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResetConnectorMetadataCacheErrorBody]:
        """Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when
        you want Amazon AppFlow to return the latest information about the data that you have in a source application.
        Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or
        DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the
        number of API requests that it must send to the source application. Amazon AppFlow automatically resets the
        cache once every hour, but you can use this action when you want to get the latest metadata right away.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reset-connector-metadata-cache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetConnectorMetadataCacheRequest | ResetConnectorMetadataCacheRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=reset_connector_metadata_cache_error_mapper,
            request_options=request_options,
        )

    async def unregister_connector(
        self,
        *,
        body: UnregisterConnectorRequest | UnregisterConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnregisterConnectorErrorBody]:
        """Unregisters the custom connector registered in your account that matches the connector label provided in the
        request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/unregister-connector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnregisterConnectorRequest | UnregisterConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=unregister_connector_error_mapper,
            request_options=request_options,
        )

    async def update_connector_profile(
        self,
        *,
        body: UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorProfileResponse, UpdateConnectorProfileErrorBody]:
        """Updates a given connector profile associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-connector-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorProfileRequest | UpdateConnectorProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectorProfileResponse],
            error_mapper=update_connector_profile_error_mapper,
            request_options=request_options,
        )

    async def update_connector_registration(
        self,
        *,
        body: UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorRegistrationResponse, UpdateConnectorRegistrationErrorBody]:
        """Updates a custom connector that you've previously registered. This operation updates the connector with one
        of the following: The latest version of the AWS Lambda function that's assigned to the connector A new AWS
        Lambda function that you specify

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/update-connector-registration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorRegistrationRequest | UpdateConnectorRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectorRegistrationResponse],
            error_mapper=update_connector_registration_error_mapper,
            request_options=request_options,
        )
