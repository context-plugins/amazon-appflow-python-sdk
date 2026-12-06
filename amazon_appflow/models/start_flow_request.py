from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartFlowRequest(SdkBaseModel):
    flow_name: str = Field(alias="flowName")
    """The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your StartFlow request completes only once.
    You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry
    the request with the same clientToken parameter value. If you omit a clientToken value, the Amazon Web Services SDK
    that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a
    network error. You must provide your own value for other use cases. If you specify input parameters that differ from
    your first request, an error o"""


class StartFlowRequestDict(TypedDict):
    flow_name: str
    client_token: NotRequired[str]
