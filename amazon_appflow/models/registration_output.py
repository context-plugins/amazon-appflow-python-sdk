from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_appflow_flows_api import StatusAmazonAppflowFlowsApiOrStr


class RegistrationOutput(SdkBaseModel):
    message: Optional[str] = UNSET
    """Explains the status of the registration attempt from Amazon AppFlow. If the attempt fails, the message explains
    why."""

    result: Optional[str] = UNSET
    """Indicates the number of resources that Amazon AppFlow created or updated. Possible resources include metadata
    tables and data partitions."""

    status: Optional[StatusAmazonAppflowFlowsApiOrStr] = UNSET
    """Indicates the status of the registration attempt from Amazon AppFlow."""


class RegistrationOutputDict(TypedDict):
    message: NotRequired[str]
    result: NotRequired[str]
    status: NotRequired[StatusAmazonAppflowFlowsApiOrStr]
