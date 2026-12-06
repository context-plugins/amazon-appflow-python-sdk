from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedSchedulingFrequency(str, Enum):
    BYMINUTE = "BYMINUTE"
    HOURLY = "HOURLY"
    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    ONCE = "ONCE"

    __str__ = str.__str__


SupportedSchedulingFrequencyOrStr: TypeAlias = Annotated[
    SupportedSchedulingFrequency | str, open_enum_validator(SupportedSchedulingFrequency)
]
