from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AmplitudeConnectorProfileCredentials(SdkBaseModel):
    api_key: str = Field(alias="apiKey")
    """A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API."""

    secret_key: str = Field(alias="secretKey")
    """The Secret Access Key portion of the credentials."""


class AmplitudeConnectorProfileCredentialsDict(TypedDict):
    api_key: str
    secret_key: str
