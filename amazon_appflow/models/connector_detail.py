from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.connector_provisioning_type_connector_detail import ConnectorProvisioningTypeConnectorDetailOrStr
from .enums.connector_type import ConnectorTypeOrStr
from .enums.supported_data_transfer_type import SupportedDataTransferTypeOrStr


class ConnectorDetail(SdkBaseModel):
    connector_description: Optional[str] = Field(default=UNSET, alias="connectorDescription")
    """A description about the registered connector."""

    connector_name: Optional[str] = Field(default=UNSET, alias="connectorName")
    """The name of the connector."""

    connector_owner: Optional[str] = Field(default=UNSET, alias="connectorOwner")
    """The owner of the connector."""

    connector_version: Optional[str] = Field(default=UNSET, alias="connectorVersion")
    """The connector version."""

    application_type: Optional[str] = Field(default=UNSET, alias="applicationType")
    """The application type of the connector."""

    connector_type: Optional[ConnectorTypeOrStr] = Field(default=UNSET, alias="connectorType")
    """The connector type."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """A label used for the connector."""

    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The time at which the connector was registered."""

    registered_by: Optional[str] = Field(default=UNSET, alias="registeredBy")
    """The user who registered the connector."""

    connector_provisioning_type: Optional[ConnectorProvisioningTypeConnectorDetailOrStr] = Field(
        default=UNSET, alias="connectorProvisioningType"
    )
    """The provisioning type that the connector uses."""

    connector_modes: Optional[list[str]] = Field(default=UNSET, alias="connectorModes")
    """The connection mode that the connector supports."""

    supported_data_transfer_types: Optional[list[SupportedDataTransferTypeOrStr]] = Field(
        default=UNSET, alias="supportedDataTransferTypes"
    )
    """The data transfer types that the connector supports. RECORD Structured records. FILE Files or binary data."""


class ConnectorDetailDict(TypedDict):
    connector_description: NotRequired[str]
    connector_name: NotRequired[str]
    connector_owner: NotRequired[str]
    connector_version: NotRequired[str]
    application_type: NotRequired[str]
    connector_type: NotRequired[ConnectorTypeOrStr]
    connector_label: NotRequired[str]
    registered_at: NotRequired[RFC3339DateTime]
    registered_by: NotRequired[str]
    connector_provisioning_type: NotRequired[ConnectorProvisioningTypeConnectorDetailOrStr]
    connector_modes: NotRequired[list[str]]
    supported_data_transfer_types: NotRequired[list[SupportedDataTransferTypeOrStr]]
