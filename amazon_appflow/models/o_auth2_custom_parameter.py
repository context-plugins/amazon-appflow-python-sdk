from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class OAuth2CustomParameter(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the custom parameter required for OAuth 2.0 authentication."""

    is_required: Optional[bool] = Field(default=UNSET, alias="isRequired")
    """Indicates whether the custom parameter for OAuth 2.0 authentication is required."""

    label: Optional[str] = UNSET
    """The label of the custom parameter used for OAuth 2.0 authentication."""

    description: Optional[str] = UNSET
    """A description about the custom parameter used for OAuth 2.0 authentication."""

    is_sensitive_field: Optional[bool] = Field(default=UNSET, alias="isSensitiveField")
    """Indicates whether this authentication custom parameter is a sensitive field."""

    connector_supplied_values: Optional[list[str]] = Field(default=UNSET, alias="connectorSuppliedValues")
    """Contains default values for this authentication parameter that are supplied by the connector."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Indicates whether custom parameter is used with TokenUrl or AuthUrl."""


class OAuth2CustomParameterDict(TypedDict):
    key: NotRequired[str]
    is_required: NotRequired[bool]
    label: NotRequired[str]
    description: NotRequired[str]
    is_sensitive_field: NotRequired[bool]
    connector_supplied_values: NotRequired[list[str]]
    type_: NotRequired[TypeOrStr]
