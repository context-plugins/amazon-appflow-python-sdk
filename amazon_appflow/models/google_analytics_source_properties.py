from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GoogleAnalyticsSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Google Analytics flow source."""


class GoogleAnalyticsSourcePropertiesDict(TypedDict):
    object_: str
