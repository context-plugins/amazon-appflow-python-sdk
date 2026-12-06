from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SingularConnectorProfileCredentials(SdkBaseModel):
    api_key: str = Field(alias="apiKey")
    """A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API."""


class SingularConnectorProfileCredentialsDict(TypedDict):
    api_key: str
