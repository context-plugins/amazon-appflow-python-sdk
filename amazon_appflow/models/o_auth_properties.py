from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OAuthProperties(SdkBaseModel):
    token_url: str = Field(alias="tokenUrl")
    """The token url required to fetch access/refresh tokens using authorization code and also to refresh expired access
    token using refresh token."""

    auth_code_url: str = Field(alias="authCodeUrl")
    """The authorization code url required to redirect to SAP Login Page to fetch authorization code for OAuth type
    authentication."""

    o_auth_scopes: list[str] = Field(alias="oAuthScopes")
    """The OAuth scopes required for OAuth type authentication."""


class OAuthPropertiesDict(TypedDict):
    token_url: str
    auth_code_url: str
    o_auth_scopes: list[str]
