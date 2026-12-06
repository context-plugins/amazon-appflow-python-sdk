from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flow_status import FlowStatusOrStr


class StartFlowResponse(SdkBaseModel):
    flow_arn: Optional[str] = Field(default=UNSET, alias="flowArn")
    """The flow's Amazon Resource Name (ARN)."""

    flow_status: Optional[FlowStatusOrStr] = Field(default=UNSET, alias="flowStatus")
    """Indicates the current status of the flow."""

    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """Returns the internal execution ID of an on-demand flow when the flow is started. For scheduled or event-triggered
    flows, this value is null."""


class StartFlowResponseDict(TypedDict):
    flow_arn: NotRequired[str]
    flow_status: NotRequired[FlowStatusOrStr]
    execution_id: NotRequired[str]
