from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DynatraceConnectorProfileProperties(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The location of the Dynatrace resource."""


class DynatraceConnectorProfilePropertiesDict(TypedDict):
    instance_url: str
