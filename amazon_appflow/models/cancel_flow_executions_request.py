from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelFlowExecutionsRequest(SdkBaseModel):
    flow_name: str = Field(alias="flowName")
    """The name of a flow with active runs that you want to cancel."""

    execution_ids: Optional[list[str]] = Field(default=UNSET, alias="executionIds")
    """The ID of each active run to cancel. These runs must belong to the flow you specify in your request. If you omit
    this parameter, your request ends all active runs that belong to the flow."""


class CancelFlowExecutionsRequestDict(TypedDict):
    flow_name: str
    execution_ids: NotRequired[list[str]]
