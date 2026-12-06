from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_o_auth_request import ConnectorOAuthRequest, ConnectorOAuthRequestDict


class SlackConnectorProfileCredentials(SdkBaseModel):
    client_id: str = Field(alias="clientId")
    """The identifier for the client."""

    client_secret: str = Field(alias="clientSecret")
    """The client secret used by the OAuth client to authenticate to the authorization server."""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The credentials used to access protected Slack resources."""

    o_auth_request: Optional[ConnectorOAuthRequest] = Field(default=UNSET, alias="oAuthRequest")


class SlackConnectorProfileCredentialsDict(TypedDict):
    client_id: str
    client_secret: str
    access_token: NotRequired[str]
    o_auth_request: NotRequired[ConnectorOAuthRequestDict]
