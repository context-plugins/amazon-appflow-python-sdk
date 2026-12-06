from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MarketoConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Marketo resource."""


class MarketoConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
