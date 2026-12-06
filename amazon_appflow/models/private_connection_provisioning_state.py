from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_cause import FailureCauseOrStr
from .enums.status import StatusOrStr


class PrivateConnectionProvisioningState(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """Specifies the private connection provisioning status."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """Specifies the private connection provisioning failure reason."""

    failure_cause: Optional[FailureCauseOrStr] = Field(default=UNSET, alias="failureCause")
    """Specifies the private connection provisioning failure cause."""


class PrivateConnectionProvisioningStateDict(TypedDict):
    status: NotRequired[StatusOrStr]
    failure_message: NotRequired[str]
    failure_cause: NotRequired[FailureCauseOrStr]
