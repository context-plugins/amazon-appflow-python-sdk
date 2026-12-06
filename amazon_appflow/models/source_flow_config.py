from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr
from .incremental_pull_config import IncrementalPullConfig, IncrementalPullConfigDict
from .source_connector_properties import SourceConnectorProperties, SourceConnectorPropertiesDict


class SourceFlowConfig(SdkBaseModel):
    connector_type: ConnectorTypeVariantCpezplOrStr = Field(alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The API version of the connector when it's used as a source in the flow."""

    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile. This name must be unique for each connector profile in the Amazon Web Services
    account."""

    source_connector_properties: SourceConnectorProperties = Field(alias="sourceConnectorProperties")
    incremental_pull_config: Optional[IncrementalPullConfig] = Field(default=UNSET, alias="incrementalPullConfig")


class SourceFlowConfigDict(TypedDict):
    connector_type: ConnectorTypeVariantCpezplOrStr
    api_version: NotRequired[str]
    connector_profile_name: NotRequired[str]
    source_connector_properties: SourceConnectorPropertiesDict
    incremental_pull_config: NotRequired[IncrementalPullConfigDict]
