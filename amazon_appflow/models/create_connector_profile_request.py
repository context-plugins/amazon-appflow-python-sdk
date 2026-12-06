from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_profile_config import ConnectorProfileConfig, ConnectorProfileConfigDict
from .enums.connection_mode_create_connector_profile_request import ConnectionModeCreateConnectorProfileRequestOrStr
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr


class CreateConnectorProfileRequest(SdkBaseModel):
    connector_profile_name: str = Field(alias="connectorProfileName")
    """The name of the connector profile. The name is unique for each ConnectorProfile in your Amazon Web Services
    account."""

    kms_arn: Optional[str] = Field(default=UNSET, alias="kmsArn")
    """The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is
    required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon
    AppFlow uses the Amazon AppFlow-managed KMS key."""

    connector_type: ConnectorTypeVariantCpezplOrStr = Field(alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The label of the connector. The label is unique for each ConnectorRegistration in your Amazon Web Services
    account. Only needed if calling for CUSTOMCONNECTOR connector type/."""

    connection_mode: ConnectionModeCreateConnectorProfileRequestOrStr = Field(alias="connectionMode")
    """Indicates the connection mode and specifies whether it is public or private. Private flows use Amazon Web
    Services PrivateLink to route data over Amazon Web Services infrastructure without exposing it to the public
    internet."""

    connector_profile_config: ConnectorProfileConfig = Field(alias="connectorProfileConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your CreateConnectorProfile request completes
    only once. You choose the value to pass. For example, if you don't receive a response from your request, you can
    safely retry the request with the same clientToken parameter value. If you omit a clientToken value, the Amazon Web
    Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times
    after a network error. You must provide your own value for other use cases. If you specify input parameters that
    differ from your first reques"""


class CreateConnectorProfileRequestDict(TypedDict):
    connector_profile_name: str
    kms_arn: NotRequired[str]
    connector_type: ConnectorTypeVariantCpezplOrStr
    connector_label: NotRequired[str]
    connection_mode: ConnectionModeCreateConnectorProfileRequestOrStr
    connector_profile_config: ConnectorProfileConfigDict
    client_token: NotRequired[str]
