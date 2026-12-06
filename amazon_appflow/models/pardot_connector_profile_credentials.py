from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_o_auth_request import ConnectorOAuthRequest, ConnectorOAuthRequestDict


class PardotConnectorProfileCredentials(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The credentials used to access protected Salesforce Pardot resources."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """The credentials used to acquire new access tokens."""

    o_auth_request: Optional[ConnectorOAuthRequest] = Field(default=UNSET, alias="oAuthRequest")
    client_credentials_arn: Optional[str] = Field(default=UNSET, alias="clientCredentialsArn")
    """The secret manager ARN, which contains the client ID and client secret of the connected app."""


class PardotConnectorProfileCredentialsDict(TypedDict):
    access_token: NotRequired[str]
    refresh_token: NotRequired[str]
    o_auth_request: NotRequired[ConnectorOAuthRequestDict]
    client_credentials_arn: NotRequired[str]
