from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_info import ErrorInfo, ErrorInfoDict


class ExecutionResult(SdkBaseModel):
    error_info: Optional[ErrorInfo] = Field(default=UNSET, alias="errorInfo")
    bytes_processed: Optional[int] = Field(default=UNSET, alias="bytesProcessed")
    """The total number of bytes processed by the flow run."""

    bytes_written: Optional[int] = Field(default=UNSET, alias="bytesWritten")
    """The total number of bytes written as a result of the flow run."""

    records_processed: Optional[int] = Field(default=UNSET, alias="recordsProcessed")
    """The number of records processed in the flow run."""

    num_parallel_processes: Optional[int] = Field(default=UNSET, alias="numParallelProcesses")
    """The number of processes that Amazon AppFlow ran at the same time when it retrieved your data."""

    max_page_size: Optional[int] = Field(default=UNSET, alias="maxPageSize")
    """The maximum number of records that Amazon AppFlow receives in each page of the response from your SAP
    application."""


class ExecutionResultDict(TypedDict):
    error_info: NotRequired[ErrorInfoDict]
    bytes_processed: NotRequired[int]
    bytes_written: NotRequired[int]
    records_processed: NotRequired[int]
    num_parallel_processes: NotRequired[int]
    max_page_size: NotRequired[int]
