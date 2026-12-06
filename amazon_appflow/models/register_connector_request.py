from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_provisioning_config import ConnectorProvisioningConfig, ConnectorProvisioningConfigDict
from .enums.connector_provisioning_type_register_connector_request import (
    ConnectorProvisioningTypeRegisterConnectorRequestOrStr,
)


class RegisterConnectorRequest(SdkBaseModel):
    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The name of the connector. The name is unique for each ConnectorRegistration in your Amazon Web Services
    account."""

    description: Optional[str] = UNSET
    """A description about the connector that's being registered."""

    connector_provisioning_type: Optional[ConnectorProvisioningTypeRegisterConnectorRequestOrStr] = Field(
        default=UNSET, alias="connectorProvisioningType"
    )
    """The provisioning type of the connector. Currently the only supported value is LAMBDA."""

    connector_provisioning_config: Optional[ConnectorProvisioningConfig] = Field(
        default=UNSET, alias="connectorProvisioningConfig"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your RegisterConnector request completes only
    once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely
    retry the request with the same clientToken parameter value. If you omit a clientToken value, the Amazon Web
    Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times
    after a network error. You must provide your own value for other use cases. If you specify input parameters that
    differ from your first request, an"""


class RegisterConnectorRequestDict(TypedDict):
    connector_label: NotRequired[str]
    description: NotRequired[str]
    connector_provisioning_type: NotRequired[ConnectorProvisioningTypeRegisterConnectorRequestOrStr]
    connector_provisioning_config: NotRequired[ConnectorProvisioningConfigDict]
    client_token: NotRequired[str]
