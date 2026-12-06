from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MostRecentExecutionStatus(str, Enum):
    """Specifies the status of the most recent flow run."""

    IN_PROGRESS = "InProgress"
    SUCCESSFUL = "Successful"
    ERROR = "Error"
    CANCEL_STARTED = "CancelStarted"
    CANCELED = "Canceled"

    __str__ = str.__str__


MostRecentExecutionStatusOrStr: TypeAlias = Annotated[
    MostRecentExecutionStatus | str, open_enum_validator(MostRecentExecutionStatus)
]
