from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict
from .connector_detail import ConnectorDetail, ConnectorDetailDict


class DescribeConnectorsResponse(SdkBaseModel):
    connector_configurations: Optional[dict[str, ConnectorConfiguration]] = Field(
        default=UNSET, alias="connectorConfigurations"
    )
    """The configuration that is applied to the connectors used in the flow."""

    connectors: Optional[list[ConnectorDetail]] = UNSET
    """Information about the connectors supported in Amazon AppFlow."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data."""


class DescribeConnectorsResponseDict(TypedDict):
    connector_configurations: NotRequired[dict[str, ConnectorConfigurationDict]]
    connectors: NotRequired[list[ConnectorDetailDict]]
    next_token: NotRequired[str]
