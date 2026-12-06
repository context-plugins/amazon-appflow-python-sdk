from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InforNexusConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Infor Nexus resource."""


class InforNexusConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
