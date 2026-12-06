from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The tags used to organize, track, or control access for your flow."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
