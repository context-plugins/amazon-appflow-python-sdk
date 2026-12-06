from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PardotConnectorProfileProperties(SdkBaseModel):
    instance_url: Optional[str] = Field(default=UNSET, alias="instanceUrl")
    """The location of the Salesforce Pardot resource."""

    is_sandbox_environment: Optional[bool] = Field(default=UNSET, alias="isSandboxEnvironment")
    """Indicates whether the connector profile applies to a sandbox or production environment."""

    business_unit_id: Optional[str] = Field(default=UNSET, alias="businessUnitId")
    """The business unit id of Salesforce Pardot instance."""


class PardotConnectorProfilePropertiesDict(TypedDict):
    instance_url: NotRequired[str]
    is_sandbox_environment: NotRequired[bool]
    business_unit_id: NotRequired[str]
