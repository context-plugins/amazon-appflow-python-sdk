from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_connector_properties import DestinationConnectorProperties, DestinationConnectorPropertiesDict
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr


class DestinationFlowConfig(SdkBaseModel):
    connector_type: ConnectorTypeVariantCpezplOrStr = Field(alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The API version that the destination connector uses."""

    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile. This name must be unique for each connector profile in the Amazon Web Services
    account."""

    destination_connector_properties: DestinationConnectorProperties = Field(alias="destinationConnectorProperties")


class DestinationFlowConfigDict(TypedDict):
    connector_type: ConnectorTypeVariantCpezplOrStr
    api_version: NotRequired[str]
    connector_profile_name: NotRequired[str]
    destination_connector_properties: DestinationConnectorPropertiesDict
