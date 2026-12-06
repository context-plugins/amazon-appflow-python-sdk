from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedWriteOperation(str, Enum):
    INSERT = "INSERT"
    UPSERT = "UPSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    __str__ = str.__str__


SupportedWriteOperationOrStr: TypeAlias = Annotated[
    SupportedWriteOperation | str, open_enum_validator(SupportedWriteOperation)
]
