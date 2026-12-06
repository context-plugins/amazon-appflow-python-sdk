from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessResponseHandlingConfig(SdkBaseModel):
    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The Amazon S3 bucket prefix."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """The name of the Amazon S3 bucket."""


class SuccessResponseHandlingConfigDict(TypedDict):
    bucket_prefix: NotRequired[str]
    bucket_name: NotRequired[str]
