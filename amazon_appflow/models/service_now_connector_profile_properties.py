from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceNowConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the ServiceNow resource."""


class ServiceNowConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
