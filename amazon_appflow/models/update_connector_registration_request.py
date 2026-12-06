from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_provisioning_config import ConnectorProvisioningConfig, ConnectorProvisioningConfigDict


class UpdateConnectorRegistrationRequest(SdkBaseModel):
    connector_label: str = Field(alias="connectorLabel")
    """The name of the connector. The name is unique for each connector registration in your AWS account."""

    description: Optional[str] = UNSET
    """A description about the update that you're applying to the connector."""

    connector_provisioning_config: Optional[ConnectorProvisioningConfig] = Field(
        default=UNSET, alias="connectorProvisioningConfig"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your UpdateConnectorRegistration request
    completes only once. You choose the value to pass. For example, if you don't receive a response from your request,
    you can safely retry the request with the same clientToken parameter value. If you omit a clientToken value, the
    Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests
    multiple times after a network error. You must provide your own value for other use cases. If you specify input
    parameters that differ from your first r"""


class UpdateConnectorRegistrationRequestDict(TypedDict):
    connector_label: str
    description: NotRequired[str]
    connector_provisioning_config: NotRequired[ConnectorProvisioningConfigDict]
    client_token: NotRequired[str]
