from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelFlowExecutionsResponse(SdkBaseModel):
    invalid_executions: Optional[list[str]] = Field(default=UNSET, alias="invalidExecutions")
    """The IDs of runs that Amazon AppFlow couldn't cancel. These runs might be ineligible for canceling because they
    haven't started yet or have already completed."""


class CancelFlowExecutionsResponseDict(TypedDict):
    invalid_executions: NotRequired[list[str]]
