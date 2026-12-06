from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_definition import FlowDefinition, FlowDefinitionDict


class ListFlowsResponse(SdkBaseModel):
    flows: Optional[list[FlowDefinition]] = UNSET
    """The list of flows associated with your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for next page of data."""


class ListFlowsResponseDict(TypedDict):
    flows: NotRequired[list[FlowDefinitionDict]]
    next_token: NotRequired[str]
