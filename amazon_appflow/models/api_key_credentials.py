from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiKeyCredentials(SdkBaseModel):
    api_key: str = Field(alias="apiKey")
    """The API key required for API key authentication."""

    api_secret_key: Optional[str] = Field(default=UNSET, alias="apiSecretKey")
    """The API secret key required for API key authentication."""


class ApiKeyCredentialsDict(TypedDict):
    api_key: str
    api_secret_key: NotRequired[str]
