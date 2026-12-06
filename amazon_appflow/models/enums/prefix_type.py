from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrefixType(str, Enum):
    """Determines the format of the prefix, and whether it applies to the file name, file path, or both."""

    FILENAME = "FILENAME"
    PATH = "PATH"
    PATH_AND_FILENAME = "PATH_AND_FILENAME"

    __str__ = str.__str__


PrefixTypeOrStr: TypeAlias = Annotated[PrefixType | str, open_enum_validator(PrefixType)]
