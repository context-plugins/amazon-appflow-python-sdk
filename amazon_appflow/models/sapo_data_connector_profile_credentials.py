from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_auth_credentials_model import BasicAuthCredentialsModel, BasicAuthCredentialsModelDict
from .o_auth_credentials import OAuthCredentials, OAuthCredentialsDict


class SapoDataConnectorProfileCredentials(SdkBaseModel):
    basic_auth_credentials: Optional[BasicAuthCredentialsModel] = Field(default=UNSET, alias="basicAuthCredentials")
    o_auth_credentials: Optional[OAuthCredentials] = Field(default=UNSET, alias="oAuthCredentials")


class SapoDataConnectorProfileCredentialsDict(TypedDict):
    basic_auth_credentials: NotRequired[BasicAuthCredentialsModelDict]
    o_auth_credentials: NotRequired[OAuthCredentialsDict]
