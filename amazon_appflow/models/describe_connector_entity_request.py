from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_describe_connector_entity_request import ConnectorTypeDescribeConnectorEntityRequestOrStr


class DescribeConnectorEntityRequest(SdkBaseModel):
    connector_entity_name: str = Field(alias="connectorEntityName")
    """The entity name for that connector."""

    connector_type: Optional[ConnectorTypeDescribeConnectorEntityRequestOrStr] = Field(
        default=UNSET, alias="connectorType"
    )
    """The type of connector application, such as Salesforce, Amplitude, and so on."""

    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile. The name is unique for each ConnectorProfile in the Amazon Web Services
    account."""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The version of the API that's used by the connector."""


class DescribeConnectorEntityRequestDict(TypedDict):
    connector_entity_name: str
    connector_type: NotRequired[ConnectorTypeDescribeConnectorEntityRequestOrStr]
    connector_profile_name: NotRequired[str]
    api_version: NotRequired[str]
