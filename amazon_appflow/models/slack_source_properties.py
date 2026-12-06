from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SlackSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Slack flow source."""


class SlackSourcePropertiesDict(TypedDict):
    object_: str
