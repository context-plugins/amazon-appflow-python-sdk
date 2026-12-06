from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.write_operation_type_variant_dwroqw import WriteOperationTypeVariantDwroqwOrStr
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict
from .success_response_handling_config import SuccessResponseHandlingConfig, SuccessResponseHandlingConfigDict


class SapoDataDestinationProperties(SdkBaseModel):
    object_path: str = Field(alias="objectPath")
    """The object path specified in the SAPOData flow destination."""

    success_response_handling_config: Optional[SuccessResponseHandlingConfig] = Field(
        default=UNSET, alias="successResponseHandlingConfig"
    )
    id_field_names: Optional[list[str]] = Field(default=UNSET, alias="idFieldNames")
    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")
    write_operation_type: Optional[WriteOperationTypeVariantDwroqwOrStr] = Field(
        default=UNSET, alias="writeOperationType"
    )


class SapoDataDestinationPropertiesDict(TypedDict):
    object_path: str
    success_response_handling_config: NotRequired[SuccessResponseHandlingConfigDict]
    id_field_names: NotRequired[list[str]]
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
    write_operation_type: NotRequired[WriteOperationTypeVariantDwroqwOrStr]
