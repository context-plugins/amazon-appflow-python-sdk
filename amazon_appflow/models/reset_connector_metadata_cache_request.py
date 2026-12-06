from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_reset_connector_metadata_cache_request import (
    ConnectorTypeResetConnectorMetadataCacheRequestOrStr,
)


class ResetConnectorMetadataCacheRequest(SdkBaseModel):
    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile that you want to reset cached metadata for. You can omit this parameter if
    you're resetting the cache for any of the following connectors: Connect Customer, Amazon EventBridge, Amazon Lookout
    for Metrics, Amazon S3, or Upsolver. If you're resetting the cache for any other connector, you must include this
    parameter in your request."""

    connector_type: Optional[ConnectorTypeResetConnectorMetadataCacheRequestOrStr] = Field(
        default=UNSET, alias="connectorType"
    )
    """The type of connector to reset cached metadata for. You must include this parameter in your request if you're
    resetting the cache for any of the following connectors: Connect Customer, Amazon EventBridge, Amazon Lookout for
    Metrics, Amazon S3, or Upsolver. If you're resetting the cache for any other connector, you can omit this parameter
    from your request."""

    connector_entity_name: Optional[str] = Field(default=UNSET, alias="connectorEntityName")
    """Use this parameter if you want to reset cached metadata about the details for an individual entity. If you don't
    include this parameter in your request, Amazon AppFlow only resets cached metadata about entity names, not entity
    details."""

    entities_path: Optional[str] = Field(default=UNSET, alias="entitiesPath")
    """Use this parameter only if you’re resetting the cached metadata about a nested entity. Only some connectors
    support nested entities. A nested entity is one that has another entity as a parent. To use this parameter, specify
    the name of the parent entity. To look up the parent-child relationship of entities, you can send a
    ListConnectorEntities request that omits the entitiesPath parameter. Amazon AppFlow will return a list of top-level
    entities. For each one, it indicates whether the entity has nested entities. Then, in a subsequent
    ListConnectorEntities request, you can specify a parent entit"""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The API version that you specified in the connector profile that you’re resetting cached metadata for. You must
    use this parameter only if the connector supports multiple API versions or if the connector type is CustomConnector.
    To look up how many versions a connector supports, use the DescribeConnectors action. In the response, find the
    value that Amazon AppFlow returns for the connectorVersion parameter. To look up the connector type, use the
    DescribeConnectorProfiles action. In the response, find the value that Amazon AppFlow returns for the connectorType
    parameter. To look up the API vers"""


class ResetConnectorMetadataCacheRequestDict(TypedDict):
    connector_profile_name: NotRequired[str]
    connector_type: NotRequired[ConnectorTypeResetConnectorMetadataCacheRequestOrStr]
    connector_entity_name: NotRequired[str]
    entities_path: NotRequired[str]
    api_version: NotRequired[str]
