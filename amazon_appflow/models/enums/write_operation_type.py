from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteOperationType(str, Enum):
    """Specifies the type of write operation to be performed in the custom connector when it's used as destination."""

    INSERT = "INSERT"
    UPSERT = "UPSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    __str__ = str.__str__


WriteOperationTypeOrStr: TypeAlias = Annotated[WriteOperationType | str, open_enum_validator(WriteOperationType)]
