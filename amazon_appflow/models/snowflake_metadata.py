from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnowflakeMetadata(SdkBaseModel):
    supported_regions: Optional[list[str]] = Field(default=UNSET, alias="supportedRegions")
    """Specifies the supported Amazon Web Services Regions when using Snowflake."""


class SnowflakeMetadataDict(TypedDict):
    supported_regions: NotRequired[list[str]]
