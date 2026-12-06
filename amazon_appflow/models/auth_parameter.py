from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthParameter(SdkBaseModel):
    key: Optional[str] = UNSET
    """The authentication key required to authenticate with the connector."""

    is_required: Optional[bool] = Field(default=UNSET, alias="isRequired")
    """Indicates whether this authentication parameter is required."""

    label: Optional[str] = UNSET
    """Label used for authentication parameter."""

    description: Optional[str] = UNSET
    """A description about the authentication parameter."""

    is_sensitive_field: Optional[bool] = Field(default=UNSET, alias="isSensitiveField")
    """Indicates whether this authentication parameter is a sensitive field."""

    connector_supplied_values: Optional[list[str]] = Field(default=UNSET, alias="connectorSuppliedValues")
    """Contains default values for this authentication parameter that are supplied by the connector."""


class AuthParameterDict(TypedDict):
    key: NotRequired[str]
    is_required: NotRequired[bool]
    label: NotRequired[str]
    description: NotRequired[str]
    is_sensitive_field: NotRequired[bool]
    connector_supplied_values: NotRequired[list[str]]
