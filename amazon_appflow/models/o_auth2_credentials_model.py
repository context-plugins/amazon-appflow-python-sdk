from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_o_auth_request import ConnectorOAuthRequest, ConnectorOAuthRequestDict


class OAuth2CredentialsModel(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The identifier for the desired client."""

    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    """The client secret used by the OAuth client to authenticate to the authorization server."""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The access token used to access the connector on your behalf."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """The refresh token used to refresh an expired access token."""

    o_auth_request: Optional[ConnectorOAuthRequest] = Field(default=UNSET, alias="oAuthRequest")


class OAuth2CredentialsModelDict(TypedDict):
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    access_token: NotRequired[str]
    refresh_token: NotRequired[str]
    o_auth_request: NotRequired[ConnectorOAuthRequestDict]
