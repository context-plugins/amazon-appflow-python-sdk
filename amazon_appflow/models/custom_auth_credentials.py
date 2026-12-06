from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomAuthCredentials(SdkBaseModel):
    custom_authentication_type: str = Field(alias="customAuthenticationType")
    """The custom authentication type that the connector uses."""

    credentials_map: Optional[dict[str, str]] = Field(default=UNSET, alias="credentialsMap")
    """A map that holds custom authentication credentials."""


class CustomAuthCredentialsDict(TypedDict):
    custom_authentication_type: str
    credentials_map: NotRequired[dict[str, str]]
