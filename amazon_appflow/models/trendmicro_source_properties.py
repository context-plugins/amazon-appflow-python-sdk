from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrendmicroSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Trend Micro flow source."""


class TrendmicroSourcePropertiesDict(TypedDict):
    object_: str
