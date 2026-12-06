from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_field_properties import DestinationFieldProperties, DestinationFieldPropertiesDict
from .source_field_properties import SourceFieldProperties, SourceFieldPropertiesDict
from .supported_field_type_details import SupportedFieldTypeDetails, SupportedFieldTypeDetailsDict


class ConnectorEntityField(SdkBaseModel):
    identifier: str
    """The unique identifier of the connector field."""

    parent_identifier: Optional[str] = Field(default=UNSET, alias="parentIdentifier")
    """The parent identifier of the connector field."""

    label: Optional[str] = UNSET
    """The label applied to a connector entity field."""

    is_primary_key: Optional[bool] = Field(default=UNSET, alias="isPrimaryKey")
    """Booelan value that indicates whether this field can be used as a primary key."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """Default value that can be assigned to this field."""

    is_deprecated: Optional[bool] = Field(default=UNSET, alias="isDeprecated")
    """Booelan value that indicates whether this field is deprecated or not."""

    supported_field_type_details: Optional[SupportedFieldTypeDetails] = Field(
        default=UNSET, alias="supportedFieldTypeDetails"
    )
    description: Optional[str] = UNSET
    """A description of the connector entity field."""

    source_properties: Optional[SourceFieldProperties] = Field(default=UNSET, alias="sourceProperties")
    destination_properties: Optional[DestinationFieldProperties] = Field(default=UNSET, alias="destinationProperties")
    custom_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="customProperties")
    """A map that has specific properties related to the ConnectorEntityField."""


class ConnectorEntityFieldDict(TypedDict):
    identifier: str
    parent_identifier: NotRequired[str]
    label: NotRequired[str]
    is_primary_key: NotRequired[bool]
    default_value: NotRequired[str]
    is_deprecated: NotRequired[bool]
    supported_field_type_details: NotRequired[SupportedFieldTypeDetailsDict]
    description: NotRequired[str]
    source_properties: NotRequired[SourceFieldPropertiesDict]
    destination_properties: NotRequired[DestinationFieldPropertiesDict]
    custom_properties: NotRequired[dict[str, str]]
