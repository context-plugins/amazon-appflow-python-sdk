from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedDataTransferType(str, Enum):
    RECORD = "RECORD"
    FILE = "FILE"

    __str__ = str.__str__


SupportedDataTransferTypeOrStr: TypeAlias = Annotated[
    SupportedDataTransferType | str, open_enum_validator(SupportedDataTransferType)
]
