from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteOperationTypeVariantDwroqw(str, Enum):
    INSERT = "INSERT"
    UPSERT = "UPSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    __str__ = str.__str__


WriteOperationTypeVariantDwroqwOrStr: TypeAlias = Annotated[
    WriteOperationTypeVariantDwroqw | str, open_enum_validator(WriteOperationTypeVariantDwroqw)
]
