from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_record import ExecutionRecord, ExecutionRecordDict


class DescribeFlowExecutionRecordsResponse(SdkBaseModel):
    flow_executions: Optional[list[ExecutionRecord]] = Field(default=UNSET, alias="flowExecutions")
    """Returns a list of all instances when this flow was run."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data."""


class DescribeFlowExecutionRecordsResponseDict(TypedDict):
    flow_executions: NotRequired[list[ExecutionRecordDict]]
    next_token: NotRequired[str]
