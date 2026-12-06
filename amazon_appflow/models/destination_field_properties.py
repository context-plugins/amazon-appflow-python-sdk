from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_write_operation import SupportedWriteOperationOrStr


class DestinationFieldProperties(SdkBaseModel):
    is_creatable: Optional[bool] = Field(default=UNSET, alias="isCreatable")
    """Specifies if the destination field can be created by the current user."""

    is_nullable: Optional[bool] = Field(default=UNSET, alias="isNullable")
    """Specifies if the destination field can have a null value."""

    is_upsertable: Optional[bool] = Field(default=UNSET, alias="isUpsertable")
    """Specifies if the flow run can either insert new rows in the destination field if they do not already exist, or
    update them if they do."""

    is_updatable: Optional[bool] = Field(default=UNSET, alias="isUpdatable")
    """Specifies whether the field can be updated during an UPDATE or UPSERT write operation."""

    is_defaulted_on_create: Optional[bool] = Field(default=UNSET, alias="isDefaultedOnCreate")
    """Specifies whether the field can use the default value during a Create operation."""

    supported_write_operations: Optional[list[SupportedWriteOperationOrStr]] = Field(
        default=UNSET, alias="supportedWriteOperations"
    )
    """A list of supported write operations. For each write operation listed, this field can be used in idFieldNames
    when that write operation is present as a destination option."""


class DestinationFieldPropertiesDict(TypedDict):
    is_creatable: NotRequired[bool]
    is_nullable: NotRequired[bool]
    is_upsertable: NotRequired[bool]
    is_updatable: NotRequired[bool]
    is_defaulted_on_create: NotRequired[bool]
    supported_write_operations: NotRequired[list[SupportedWriteOperationOrStr]]
