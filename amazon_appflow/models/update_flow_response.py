from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.flow_status import FlowStatusOrStr


class UpdateFlowResponse(SdkBaseModel):
    flow_status: Optional[FlowStatusOrStr] = Field(default=UNSET, alias="flowStatus")
    """Indicates the current status of the flow."""


class UpdateFlowResponseDict(TypedDict):
    flow_status: NotRequired[FlowStatusOrStr]
