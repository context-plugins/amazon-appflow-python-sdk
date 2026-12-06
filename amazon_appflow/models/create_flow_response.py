from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flow_status import FlowStatusOrStr


class CreateFlowResponse(SdkBaseModel):
    flow_arn: Optional[str] = Field(default=UNSET, alias="flowArn")
    """The flow's Amazon Resource Name (ARN)."""

    flow_status: Optional[FlowStatusOrStr] = Field(default=UNSET, alias="flowStatus")
    """Indicates the current status of the flow."""


class CreateFlowResponseDict(TypedDict):
    flow_arn: NotRequired[str]
    flow_status: NotRequired[FlowStatusOrStr]
