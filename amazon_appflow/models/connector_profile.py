from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .connector_profile_properties import ConnectorProfileProperties, ConnectorProfilePropertiesDict
from .enums.connection_mode import ConnectionModeOrStr
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr
from .private_connection_provisioning_state import (
    PrivateConnectionProvisioningState,
    PrivateConnectionProvisioningStateDict,
)


class ConnectorProfile(SdkBaseModel):
    connector_profile_arn: Optional[str] = Field(default=UNSET, alias="connectorProfileArn")
    """The Amazon Resource Name (ARN) of the connector profile."""

    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile. The name is unique for each ConnectorProfile in the Amazon Web Services
    account."""

    connector_type: Optional[ConnectorTypeVariantCpezplOrStr] = Field(default=UNSET, alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The label for the connector profile being created."""

    connection_mode: Optional[ConnectionModeOrStr] = Field(default=UNSET, alias="connectionMode")
    """Indicates the connection mode and if it is public or private."""

    credentials_arn: Optional[str] = Field(default=UNSET, alias="credentialsArn")
    """The Amazon Resource Name (ARN) of the connector profile credentials."""

    connector_profile_properties: Optional[ConnectorProfileProperties] = Field(
        default=UNSET, alias="connectorProfileProperties"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Specifies when the connector profile was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Specifies when the connector profile was last updated."""

    private_connection_provisioning_state: Optional[PrivateConnectionProvisioningState] = Field(
        default=UNSET, alias="privateConnectionProvisioningState"
    )


class ConnectorProfileDict(TypedDict):
    connector_profile_arn: NotRequired[str]
    connector_profile_name: NotRequired[str]
    connector_type: NotRequired[ConnectorTypeVariantCpezplOrStr]
    connector_label: NotRequired[str]
    connection_mode: NotRequired[ConnectionModeOrStr]
    credentials_arn: NotRequired[str]
    connector_profile_properties: NotRequired[ConnectorProfilePropertiesDict]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    private_connection_provisioning_state: NotRequired[PrivateConnectionProvisioningStateDict]
