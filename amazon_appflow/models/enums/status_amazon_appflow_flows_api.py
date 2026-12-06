from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonAppflowFlowsApi(str, Enum):
    """Indicates the status of the registration attempt from Amazon AppFlow."""

    IN_PROGRESS = "InProgress"
    SUCCESSFUL = "Successful"
    ERROR = "Error"
    CANCEL_STARTED = "CancelStarted"
    CANCELED = "Canceled"

    __str__ = str.__str__


StatusAmazonAppflowFlowsApiOrStr: TypeAlias = Annotated[
    StatusAmazonAppflowFlowsApi | str, open_enum_validator(StatusAmazonAppflowFlowsApi)
]
