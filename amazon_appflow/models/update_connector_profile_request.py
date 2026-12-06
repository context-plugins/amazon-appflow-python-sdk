from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_profile_config import ConnectorProfileConfig, ConnectorProfileConfigDict
from .enums.connection_mode import ConnectionModeOrStr


class UpdateConnectorProfileRequest(SdkBaseModel):
    connector_profile_name: str = Field(alias="connectorProfileName")
    """The name of the connector profile and is unique for each ConnectorProfile in the Amazon Web Services account."""

    connection_mode: ConnectionModeOrStr = Field(alias="connectionMode")
    """Indicates the connection mode and if it is public or private."""

    connector_profile_config: ConnectorProfileConfig = Field(alias="connectorProfileConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your UpdateConnectorProfile request completes
    only once. You choose the value to pass. For example, if you don't receive a response from your request, you can
    safely retry the request with the same clientToken parameter value. If you omit a clientToken value, the Amazon Web
    Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times
    after a network error. You must provide your own value for other use cases. If you specify input parameters that
    differ from your first reques"""


class UpdateConnectorProfileRequestDict(TypedDict):
    connector_profile_name: str
    connection_mode: ConnectionModeOrStr
    connector_profile_config: ConnectorProfileConfigDict
    client_token: NotRequired[str]
