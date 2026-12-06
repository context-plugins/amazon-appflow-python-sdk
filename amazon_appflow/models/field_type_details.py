from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_operator import FilterOperatorOrStr
from .range import Range, RangeDict


class FieldTypeDetails(SdkBaseModel):
    field_type: str = Field(alias="fieldType")
    """The type of field, such as string, integer, date, and so on."""

    filter_operators: list[FilterOperatorOrStr] = Field(alias="filterOperators")
    """The list of operators supported by a field."""

    supported_values: Optional[list[str]] = Field(default=UNSET, alias="supportedValues")
    """The list of values that a field can contain. For example, a Boolean fieldType can have two values: "true" and
    "false"."""

    value_regex_pattern: Optional[str] = Field(default=UNSET, alias="valueRegexPattern")
    """The regular expression pattern for the field name."""

    supported_date_format: Optional[str] = Field(default=UNSET, alias="supportedDateFormat")
    """The date format that the field supports."""

    field_value_range: Optional[Range] = Field(default=UNSET, alias="fieldValueRange")
    field_length_range: Optional[Range] = Field(default=UNSET, alias="fieldLengthRange")


class FieldTypeDetailsDict(TypedDict):
    field_type: str
    filter_operators: list[FilterOperatorOrStr]
    supported_values: NotRequired[list[str]]
    value_regex_pattern: NotRequired[str]
    supported_date_format: NotRequired[str]
    field_value_range: NotRequired[RangeDict]
    field_length_range: NotRequired[RangeDict]
