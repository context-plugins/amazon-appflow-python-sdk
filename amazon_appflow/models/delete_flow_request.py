from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteFlowRequest(SdkBaseModel):
    flow_name: str = Field(alias="flowName")
    """The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="forceDelete")
    """Indicates whether Amazon AppFlow should delete the flow, even if it is currently in use."""


class DeleteFlowRequestDict(TypedDict):
    flow_name: str
    force_delete: NotRequired[bool]
