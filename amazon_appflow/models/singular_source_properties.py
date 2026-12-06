from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SingularSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Singular flow source."""


class SingularSourcePropertiesDict(TypedDict):
    object_: str
