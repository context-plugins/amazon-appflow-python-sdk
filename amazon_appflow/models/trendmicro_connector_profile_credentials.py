from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrendmicroConnectorProfileCredentials(SdkBaseModel):
    api_secret_key: str = Field(alias="apiSecretKey")
    """The Secret Access Key portion of the credentials."""


class TrendmicroConnectorProfileCredentialsDict(TypedDict):
    api_secret_key: str
