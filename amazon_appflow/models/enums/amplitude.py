from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Amplitude(str, Enum):
    """The operation to be performed on the provided Amplitude source fields."""

    BETWEEN = "BETWEEN"

    __str__ = str.__str__


AmplitudeOrStr: TypeAlias = Annotated[Amplitude | str, open_enum_validator(Amplitude)]
