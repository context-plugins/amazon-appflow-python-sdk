from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListConnectorsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Specifies the maximum number of items that should be returned in the result set. The default for maxResults is 20
    (for all paginated API operations)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data."""


class ListConnectorsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
