from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.o_auth2_grant_type import OAuth2GrantTypeOrStr


class OAuth2Properties(SdkBaseModel):
    token_url: str = Field(alias="tokenUrl")
    """The token URL required for OAuth 2.0 authentication."""

    o_auth2_grant_type: OAuth2GrantTypeOrStr = Field(alias="oAuth2GrantType")
    """The OAuth 2.0 grant type used by connector for OAuth 2.0 authentication."""

    token_url_custom_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenUrlCustomProperties")
    """Associates your token URL with a map of properties that you define. Use this parameter to provide any additional
    details that the connector requires to authenticate your request."""


class OAuth2PropertiesDict(TypedDict):
    token_url: str
    o_auth2_grant_type: OAuth2GrantTypeOrStr
    token_url_custom_properties: NotRequired[dict[str, str]]
