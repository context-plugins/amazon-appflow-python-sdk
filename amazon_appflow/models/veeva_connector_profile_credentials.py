from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VeevaConnectorProfileCredentials(SdkBaseModel):
    username: str
    """The name of the user."""

    password: str
    """The password that corresponds to the user name."""


class VeevaConnectorProfileCredentialsDict(TypedDict):
    username: str
    password: str
