from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GoogleAnalyticsMetadata(SdkBaseModel):
    o_auth_scopes: Optional[list[str]] = Field(default=UNSET, alias="oAuthScopes")
    """The desired authorization scope for the Google Analytics account."""


class GoogleAnalyticsMetadataDict(TypedDict):
    o_auth_scopes: NotRequired[list[str]]
