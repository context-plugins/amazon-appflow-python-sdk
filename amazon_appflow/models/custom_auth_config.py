from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_parameter import AuthParameter, AuthParameterDict


class CustomAuthConfig(SdkBaseModel):
    custom_authentication_type: Optional[str] = Field(default=UNSET, alias="customAuthenticationType")
    """The authentication type that the custom connector uses."""

    auth_parameters: Optional[list[AuthParameter]] = Field(default=UNSET, alias="authParameters")
    """Information about authentication parameters required for authentication."""


class CustomAuthConfigDict(TypedDict):
    custom_authentication_type: NotRequired[str]
    auth_parameters: NotRequired[list[AuthParameterDict]]
