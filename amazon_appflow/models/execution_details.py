from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.most_recent_execution_status import MostRecentExecutionStatusOrStr


class ExecutionDetails(SdkBaseModel):
    most_recent_execution_message: Optional[str] = Field(default=UNSET, alias="mostRecentExecutionMessage")
    """Describes the details of the most recent flow run."""

    most_recent_execution_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="mostRecentExecutionTime")
    """Specifies the time of the most recent flow run."""

    most_recent_execution_status: Optional[MostRecentExecutionStatusOrStr] = Field(
        default=UNSET, alias="mostRecentExecutionStatus"
    )
    """Specifies the status of the most recent flow run."""


class ExecutionDetailsDict(TypedDict):
    most_recent_execution_message: NotRequired[str]
    most_recent_execution_time: NotRequired[RFC3339DateTime]
    most_recent_execution_status: NotRequired[MostRecentExecutionStatusOrStr]
