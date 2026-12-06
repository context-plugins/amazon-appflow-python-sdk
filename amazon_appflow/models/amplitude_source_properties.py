from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AmplitudeSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Amplitude flow source."""


class AmplitudeSourcePropertiesDict(TypedDict):
    object_: str
