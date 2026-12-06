from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authentication_config import AuthenticationConfig, AuthenticationConfigDict
from .connector_metadata import ConnectorMetadata, ConnectorMetadataDict
from .connector_provisioning_config import ConnectorProvisioningConfig, ConnectorProvisioningConfigDict
from .connector_runtime_setting import ConnectorRuntimeSetting, ConnectorRuntimeSettingDict
from .data_transfer_api import DataTransferApi, DataTransferApiDict
from .enums.connector_provisioning_type import ConnectorProvisioningTypeOrStr
from .enums.connector_type import ConnectorTypeOrStr
from .enums.supported_data_transfer_type import SupportedDataTransferTypeOrStr
from .enums.supported_destination_connector import SupportedDestinationConnectorOrStr
from .enums.supported_operator import SupportedOperatorOrStr
from .enums.supported_scheduling_frequency import SupportedSchedulingFrequencyOrStr
from .enums.supported_trigger_type import SupportedTriggerTypeOrStr
from .enums.supported_write_operation import SupportedWriteOperationOrStr


class ConnectorConfiguration(SdkBaseModel):
    can_use_as_source: Optional[bool] = Field(default=UNSET, alias="canUseAsSource")
    """Specifies whether the connector can be used as a source."""

    can_use_as_destination: Optional[bool] = Field(default=UNSET, alias="canUseAsDestination")
    """Specifies whether the connector can be used as a destination."""

    supported_destination_connectors: Optional[list[SupportedDestinationConnectorOrStr]] = Field(
        default=UNSET, alias="supportedDestinationConnectors"
    )
    """Lists the connectors that are available for use as destinations."""

    supported_scheduling_frequencies: Optional[list[SupportedSchedulingFrequencyOrStr]] = Field(
        default=UNSET, alias="supportedSchedulingFrequencies"
    )
    """Specifies the supported flow frequency for that connector."""

    is_private_link_enabled: Optional[bool] = Field(default=UNSET, alias="isPrivateLinkEnabled")
    """Specifies if PrivateLink is enabled for that connector."""

    is_private_link_endpoint_url_required: Optional[bool] = Field(
        default=UNSET, alias="isPrivateLinkEndpointUrlRequired"
    )
    """Specifies if a PrivateLink endpoint URL is required."""

    supported_trigger_types: Optional[list[SupportedTriggerTypeOrStr]] = Field(
        default=UNSET, alias="supportedTriggerTypes"
    )
    """Specifies the supported trigger types for the flow."""

    connector_metadata: Optional[ConnectorMetadata] = Field(default=UNSET, alias="connectorMetadata")
    connector_type: Optional[ConnectorTypeOrStr] = Field(default=UNSET, alias="connectorType")
    """The connector type."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The label used for registering the connector."""

    connector_description: Optional[str] = Field(default=UNSET, alias="connectorDescription")
    """A description about the connector."""

    connector_owner: Optional[str] = Field(default=UNSET, alias="connectorOwner")
    """The owner who developed the connector."""

    connector_name: Optional[str] = Field(default=UNSET, alias="connectorName")
    """The connector name."""

    connector_version: Optional[str] = Field(default=UNSET, alias="connectorVersion")
    """The connector version."""

    connector_arn: Optional[str] = Field(default=UNSET, alias="connectorArn")
    """The Amazon Resource Name (ARN) for the registered connector."""

    connector_modes: Optional[list[str]] = Field(default=UNSET, alias="connectorModes")
    """The connection modes that the connector supports."""

    authentication_config: Optional[AuthenticationConfig] = Field(default=UNSET, alias="authenticationConfig")
    connector_runtime_settings: Optional[list[ConnectorRuntimeSetting]] = Field(
        default=UNSET, alias="connectorRuntimeSettings"
    )
    """The required connector runtime settings."""

    supported_api_versions: Optional[list[str]] = Field(default=UNSET, alias="supportedApiVersions")
    """A list of API versions that are supported by the connector."""

    supported_operators: Optional[list[SupportedOperatorOrStr]] = Field(default=UNSET, alias="supportedOperators")
    """A list of operators supported by the connector."""

    supported_write_operations: Optional[list[SupportedWriteOperationOrStr]] = Field(
        default=UNSET, alias="supportedWriteOperations"
    )
    """A list of write operations supported by the connector."""

    connector_provisioning_type: Optional[ConnectorProvisioningTypeOrStr] = Field(
        default=UNSET, alias="connectorProvisioningType"
    )
    """The provisioning type used to register the connector."""

    connector_provisioning_config: Optional[ConnectorProvisioningConfig] = Field(
        default=UNSET, alias="connectorProvisioningConfig"
    )
    logo_url: Optional[str] = Field(default=UNSET, alias="logoURL")
    """Logo URL of the connector."""

    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The date on which the connector was registered."""

    registered_by: Optional[str] = Field(default=UNSET, alias="registeredBy")
    """Information about who registered the connector."""

    supported_data_transfer_types: Optional[list[SupportedDataTransferTypeOrStr]] = Field(
        default=UNSET, alias="supportedDataTransferTypes"
    )
    """The data transfer types that the connector supports. RECORD Structured records. FILE Files or binary data."""

    supported_data_transfer_apis: Optional[list[DataTransferApi]] = Field(
        default=UNSET, alias="supportedDataTransferApis"
    )
    """The APIs of the connector application that Amazon AppFlow can use to transfer your data."""


class ConnectorConfigurationDict(TypedDict):
    can_use_as_source: NotRequired[bool]
    can_use_as_destination: NotRequired[bool]
    supported_destination_connectors: NotRequired[list[SupportedDestinationConnectorOrStr]]
    supported_scheduling_frequencies: NotRequired[list[SupportedSchedulingFrequencyOrStr]]
    is_private_link_enabled: NotRequired[bool]
    is_private_link_endpoint_url_required: NotRequired[bool]
    supported_trigger_types: NotRequired[list[SupportedTriggerTypeOrStr]]
    connector_metadata: NotRequired[ConnectorMetadataDict]
    connector_type: NotRequired[ConnectorTypeOrStr]
    connector_label: NotRequired[str]
    connector_description: NotRequired[str]
    connector_owner: NotRequired[str]
    connector_name: NotRequired[str]
    connector_version: NotRequired[str]
    connector_arn: NotRequired[str]
    connector_modes: NotRequired[list[str]]
    authentication_config: NotRequired[AuthenticationConfigDict]
    connector_runtime_settings: NotRequired[list[ConnectorRuntimeSettingDict]]
    supported_api_versions: NotRequired[list[str]]
    supported_operators: NotRequired[list[SupportedOperatorOrStr]]
    supported_write_operations: NotRequired[list[SupportedWriteOperationOrStr]]
    connector_provisioning_type: NotRequired[ConnectorProvisioningTypeOrStr]
    connector_provisioning_config: NotRequired[ConnectorProvisioningConfigDict]
    logo_url: NotRequired[str]
    registered_at: NotRequired[RFC3339DateTime]
    registered_by: NotRequired[str]
    supported_data_transfer_types: NotRequired[list[SupportedDataTransferTypeOrStr]]
    supported_data_transfer_apis: NotRequired[list[DataTransferApiDict]]
