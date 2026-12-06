from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateConnectorProfileResponse(SdkBaseModel):
    connector_profile_arn: Optional[str] = Field(default=UNSET, alias="connectorProfileArn")
    """The Amazon Resource Name (ARN) of the connector profile."""


class CreateConnectorProfileResponseDict(TypedDict):
    connector_profile_arn: NotRequired[str]
