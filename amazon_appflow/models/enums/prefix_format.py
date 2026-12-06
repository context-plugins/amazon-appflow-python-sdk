from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrefixFormat(str, Enum):
    """Determines the level of granularity for the date and time that's included in the prefix."""

    YEAR = "YEAR"
    MONTH = "MONTH"
    DAY = "DAY"
    HOUR = "HOUR"
    MINUTE = "MINUTE"

    __str__ = str.__str__


PrefixFormatOrStr: TypeAlias = Annotated[PrefixFormat | str, open_enum_validator(PrefixFormat)]
