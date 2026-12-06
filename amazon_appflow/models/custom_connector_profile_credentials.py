from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_key_credentials import ApiKeyCredentials, ApiKeyCredentialsDict
from .basic_auth_credentials_model import BasicAuthCredentialsModel, BasicAuthCredentialsModelDict
from .custom_auth_credentials import CustomAuthCredentials, CustomAuthCredentialsDict
from .enums.authentication_type import AuthenticationTypeOrStr
from .o_auth2_credentials_model import OAuth2CredentialsModel, OAuth2CredentialsModelDict


class CustomConnectorProfileCredentials(SdkBaseModel):
    authentication_type: AuthenticationTypeOrStr = Field(alias="authenticationType")
    """The authentication type that the custom connector uses for authenticating while creating a connector profile."""

    basic: Optional[BasicAuthCredentialsModel] = UNSET
    oauth2: Optional[OAuth2CredentialsModel] = UNSET
    api_key: Optional[ApiKeyCredentials] = Field(default=UNSET, alias="apiKey")
    custom: Optional[CustomAuthCredentials] = UNSET


class CustomConnectorProfileCredentialsDict(TypedDict):
    authentication_type: AuthenticationTypeOrStr
    basic: NotRequired[BasicAuthCredentialsModelDict]
    oauth2: NotRequired[OAuth2CredentialsModelDict]
    api_key: NotRequired[ApiKeyCredentialsDict]
    custom: NotRequired[CustomAuthCredentialsDict]
