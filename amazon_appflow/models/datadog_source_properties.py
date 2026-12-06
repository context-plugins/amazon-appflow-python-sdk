from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatadogSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Datadog flow source."""


class DatadogSourcePropertiesDict(TypedDict):
    object_: str
