from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ZendeskConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Zendesk resource."""


class ZendeskConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
