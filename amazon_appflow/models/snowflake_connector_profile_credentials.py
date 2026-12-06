from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnowflakeConnectorProfileCredentials(SdkBaseModel):
    username: str
    """The name of the user."""

    password: Optional[str] = UNSET
    """The password that corresponds to the user name."""

    private_key: Optional[str] = Field(default=UNSET, alias="privateKey")
    """The RSA private key used for key pair authentication with Snowflake. Provide this instead of a password when your
    Snowflake account uses key pair authentication."""


class SnowflakeConnectorProfileCredentialsDict(TypedDict):
    username: str
    password: NotRequired[str]
    private_key: NotRequired[str]
