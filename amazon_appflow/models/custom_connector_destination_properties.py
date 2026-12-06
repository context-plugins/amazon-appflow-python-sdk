from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.write_operation_type import WriteOperationTypeOrStr
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict


class CustomConnectorDestinationProperties(SdkBaseModel):
    entity_name: str = Field(alias="entityName")
    """The entity specified in the custom connector as a destination in the flow."""

    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")
    write_operation_type: Optional[WriteOperationTypeOrStr] = Field(default=UNSET, alias="writeOperationType")
    """Specifies the type of write operation to be performed in the custom connector when it's used as destination."""

    id_field_names: Optional[list[str]] = Field(default=UNSET, alias="idFieldNames")
    """The name of the field that Amazon AppFlow uses as an ID when performing a write operation such as update, delete,
    or upsert."""

    custom_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="customProperties")
    """The custom properties that are specific to the connector when it's used as a destination in the flow."""


class CustomConnectorDestinationPropertiesDict(TypedDict):
    entity_name: str
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
    write_operation_type: NotRequired[WriteOperationTypeOrStr]
    id_field_names: NotRequired[list[str]]
    custom_properties: NotRequired[dict[str, str]]
