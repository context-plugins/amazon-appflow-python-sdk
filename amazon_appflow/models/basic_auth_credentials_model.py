from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BasicAuthCredentialsModel(SdkBaseModel):
    username: str
    """The username to use to connect to a resource."""

    password: str
    """The password to use to connect to a resource."""


class BasicAuthCredentialsModelDict(TypedDict):
    username: str
    password: str
