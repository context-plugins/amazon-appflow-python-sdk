from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftConnectorProfileCredentials(SdkBaseModel):
    username: Optional[str] = UNSET
    """The name of the user."""

    password: Optional[str] = UNSET
    """The password that corresponds to the user name."""


class RedshiftConnectorProfileCredentialsDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
