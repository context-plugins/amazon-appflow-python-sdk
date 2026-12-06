from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SlackMetadata(SdkBaseModel):
    o_auth_scopes: Optional[list[str]] = Field(default=UNSET, alias="oAuthScopes")
    """The desired authorization scope for the Slack account."""


class SlackMetadataDict(TypedDict):
    o_auth_scopes: NotRequired[list[str]]
