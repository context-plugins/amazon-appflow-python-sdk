from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PardotSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Salesforce Pardot flow source."""


class PardotSourcePropertiesDict(TypedDict):
    object_: str
