from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.oauth2_grant_types_supported import Oauth2GrantTypesSupportedOrStr
from .o_auth2_custom_parameter import OAuth2CustomParameter, OAuth2CustomParameterDict


class OAuth2Defaults(SdkBaseModel):
    oauth_scopes: Optional[list[str]] = Field(default=UNSET, alias="oauthScopes")
    """OAuth 2.0 scopes that the connector supports."""

    token_urls: Optional[list[str]] = Field(default=UNSET, alias="tokenUrls")
    """Token URLs that can be used for OAuth 2.0 authentication."""

    auth_code_urls: Optional[list[str]] = Field(default=UNSET, alias="authCodeUrls")
    """Auth code URLs that can be used for OAuth 2.0 authentication."""

    oauth2_grant_types_supported: Optional[list[Oauth2GrantTypesSupportedOrStr]] = Field(
        default=UNSET, alias="oauth2GrantTypesSupported"
    )
    """OAuth 2.0 grant types supported by the connector."""

    oauth2_custom_properties: Optional[list[OAuth2CustomParameter]] = Field(
        default=UNSET, alias="oauth2CustomProperties"
    )
    """List of custom parameters required for OAuth 2.0 authentication."""


class OAuth2DefaultsDict(TypedDict):
    oauth_scopes: NotRequired[list[str]]
    token_urls: NotRequired[list[str]]
    auth_code_urls: NotRequired[list[str]]
    oauth2_grant_types_supported: NotRequired[list[Oauth2GrantTypesSupportedOrStr]]
    oauth2_custom_properties: NotRequired[list[OAuth2CustomParameterDict]]
