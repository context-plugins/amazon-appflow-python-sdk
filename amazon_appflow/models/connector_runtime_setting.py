from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorRuntimeSetting(SdkBaseModel):
    key: Optional[str] = UNSET
    """Contains value information about the connector runtime setting."""

    data_type: Optional[str] = Field(default=UNSET, alias="dataType")
    """Data type of the connector runtime setting."""

    is_required: Optional[bool] = Field(default=UNSET, alias="isRequired")
    """Indicates whether this connector runtime setting is required."""

    label: Optional[str] = UNSET
    """A label used for connector runtime setting."""

    description: Optional[str] = UNSET
    """A description about the connector runtime setting."""

    scope: Optional[str] = UNSET
    """Indicates the scope of the connector runtime setting."""

    connector_supplied_value_options: Optional[list[str]] = Field(default=UNSET, alias="connectorSuppliedValueOptions")
    """Contains default values for the connector runtime setting that are supplied by the connector."""


class ConnectorRuntimeSettingDict(TypedDict):
    key: NotRequired[str]
    data_type: NotRequired[str]
    is_required: NotRequired[bool]
    label: NotRequired[str]
    description: NotRequired[str]
    scope: NotRequired[str]
    connector_supplied_value_options: NotRequired[list[str]]
