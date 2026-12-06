from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedTriggerType(str, Enum):
    SCHEDULED = "Scheduled"
    EVENT = "Event"
    ON_DEMAND = "OnDemand"

    __str__ = str.__str__


SupportedTriggerTypeOrStr: TypeAlias = Annotated[SupportedTriggerType | str, open_enum_validator(SupportedTriggerType)]
