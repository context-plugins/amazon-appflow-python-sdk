from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InforNexusConnectorProfileCredentials(SdkBaseModel):
    access_key_id: str = Field(alias="accessKeyId")
    """The Access Key portion of the credentials."""

    user_id: str = Field(alias="userId")
    """The identifier for the user."""

    secret_access_key: str = Field(alias="secretAccessKey")
    """The secret key used to sign requests."""

    datakey: str
    """The encryption keys used to encrypt data."""


class InforNexusConnectorProfileCredentialsDict(TypedDict):
    access_key_id: str
    user_id: str
    secret_access_key: str
    datakey: str
