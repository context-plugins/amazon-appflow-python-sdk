from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorOAuthRequest(SdkBaseModel):
    auth_code: Optional[str] = Field(default=UNSET, alias="authCode")
    """The code provided by the connector when it has been authenticated via the connected app."""

    redirect_uri: Optional[str] = Field(default=UNSET, alias="redirectUri")
    """The URL to which the authentication server redirects the browser after authorization has been granted."""

    code_verifier: Optional[str] = Field(default=UNSET, alias="codeVerifier")
    """The code verifier used in the PKCE (Proof Key for Code Exchange) OAuth flow."""


class ConnectorOAuthRequestDict(TypedDict):
    auth_code: NotRequired[str]
    redirect_uri: NotRequired[str]
    code_verifier: NotRequired[str]
