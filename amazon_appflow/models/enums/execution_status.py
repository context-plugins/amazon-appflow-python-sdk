from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatus(str, Enum):
    """Specifies the flow run status and whether it is in progress, has completed successfully, or has failed."""

    IN_PROGRESS = "InProgress"
    SUCCESSFUL = "Successful"
    ERROR = "Error"
    CANCEL_STARTED = "CancelStarted"
    CANCELED = "Canceled"

    __str__ = str.__str__


ExecutionStatusOrStr: TypeAlias = Annotated[ExecutionStatus | str, open_enum_validator(ExecutionStatus)]
