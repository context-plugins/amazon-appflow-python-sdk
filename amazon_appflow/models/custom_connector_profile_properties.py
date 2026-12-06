from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth2_properties import OAuth2Properties, OAuth2PropertiesDict


class CustomConnectorProfileProperties(SdkBaseModel):
    profile_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="profileProperties")
    """A map of properties that are required to create a profile for the custom connector."""

    o_auth2_properties: Optional[OAuth2Properties] = Field(default=UNSET, alias="oAuth2Properties")


class CustomConnectorProfilePropertiesDict(TypedDict):
    profile_properties: NotRequired[dict[str, str]]
    o_auth2_properties: NotRequired[OAuth2PropertiesDict]
