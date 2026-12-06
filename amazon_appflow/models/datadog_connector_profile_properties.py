from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatadogConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Datadog resource."""


class DatadogConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
