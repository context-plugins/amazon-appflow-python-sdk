from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.write_operation_type_variant_dwroqw import WriteOperationTypeVariantDwroqwOrStr
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict


class ZendeskDestinationProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Zendesk flow destination."""

    id_field_names: Optional[list[str]] = Field(default=UNSET, alias="idFieldNames")
    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")
    write_operation_type: Optional[WriteOperationTypeVariantDwroqwOrStr] = Field(
        default=UNSET, alias="writeOperationType"
    )


class ZendeskDestinationPropertiesDict(TypedDict):
    object_: str
    id_field_names: NotRequired[list[str]]
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
    write_operation_type: NotRequired[WriteOperationTypeVariantDwroqwOrStr]
