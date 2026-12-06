from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict


class DescribeConnectorResponse(SdkBaseModel):
    connector_configuration: Optional[ConnectorConfiguration] = Field(default=UNSET, alias="connectorConfiguration")


class DescribeConnectorResponseDict(TypedDict):
    connector_configuration: NotRequired[ConnectorConfigurationDict]
