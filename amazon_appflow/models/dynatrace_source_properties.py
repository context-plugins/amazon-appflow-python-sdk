from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DynatraceSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Dynatrace flow source."""


class DynatraceSourcePropertiesDict(TypedDict):
    object_: str
