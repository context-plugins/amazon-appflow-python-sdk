from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorInfo(SdkBaseModel):
    put_failures_count: Optional[int] = Field(default=UNSET, alias="putFailuresCount")
    """Specifies the failure count for the attempted flow."""

    execution_message: Optional[str] = Field(default=UNSET, alias="executionMessage")
    """Specifies the error message that appears if a flow fails."""


class ErrorInfoDict(TypedDict):
    put_failures_count: NotRequired[int]
    execution_message: NotRequired[str]
