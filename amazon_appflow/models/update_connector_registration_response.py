from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectorRegistrationResponse(SdkBaseModel):
    connector_arn: Optional[str] = Field(default=UNSET, alias="connectorArn")
    """The ARN of the connector being updated."""


class UpdateConnectorRegistrationResponseDict(TypedDict):
    connector_arn: NotRequired[str]
