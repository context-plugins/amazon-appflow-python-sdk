from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth2_credentials_model import OAuth2CredentialsModel, OAuth2CredentialsModelDict


class ServiceNowConnectorProfileCredentials(SdkBaseModel):
    username: Optional[str] = UNSET
    """The name of the user."""

    password: Optional[str] = UNSET
    """The password that corresponds to the user name."""

    o_auth2_credentials: Optional[OAuth2CredentialsModel] = Field(default=UNSET, alias="oAuth2Credentials")


class ServiceNowConnectorProfileCredentialsDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    o_auth2_credentials: NotRequired[OAuth2CredentialsModelDict]
