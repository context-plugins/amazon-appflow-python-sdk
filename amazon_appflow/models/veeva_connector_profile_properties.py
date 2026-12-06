from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VeevaConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Veeva resource."""


class VeevaConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
