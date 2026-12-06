from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_auth_config import CustomAuthConfig, CustomAuthConfigDict
from .o_auth2_defaults import OAuth2Defaults, OAuth2DefaultsDict


class AuthenticationConfig(SdkBaseModel):
    is_basic_auth_supported: Optional[bool] = Field(default=UNSET, alias="isBasicAuthSupported")
    """Indicates whether basic authentication is supported by the connector."""

    is_api_key_auth_supported: Optional[bool] = Field(default=UNSET, alias="isApiKeyAuthSupported")
    """Indicates whether API key authentication is supported by the connector"""

    is_o_auth2_supported: Optional[bool] = Field(default=UNSET, alias="isOAuth2Supported")
    """Indicates whether OAuth 2.0 authentication is supported by the connector."""

    is_custom_auth_supported: Optional[bool] = Field(default=UNSET, alias="isCustomAuthSupported")
    """Indicates whether custom authentication is supported by the connector"""

    o_auth2_defaults: Optional[OAuth2Defaults] = Field(default=UNSET, alias="oAuth2Defaults")
    custom_auth_configs: Optional[list[CustomAuthConfig]] = Field(default=UNSET, alias="customAuthConfigs")
    """Contains information required for custom authentication."""


class AuthenticationConfigDict(TypedDict):
    is_basic_auth_supported: NotRequired[bool]
    is_api_key_auth_supported: NotRequired[bool]
    is_o_auth2_supported: NotRequired[bool]
    is_custom_auth_supported: NotRequired[bool]
    o_auth2_defaults: NotRequired[OAuth2DefaultsDict]
    custom_auth_configs: NotRequired[list[CustomAuthConfigDict]]
