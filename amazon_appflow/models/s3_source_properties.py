from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_input_format_config import S3InputFormatConfig, S3InputFormatConfigDict


class S3SourceProperties(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The Amazon S3 bucket name where the source files are stored."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The object key for the Amazon S3 bucket in which the source files are stored."""

    s3_input_format_config: Optional[S3InputFormatConfig] = Field(default=UNSET, alias="s3InputFormatConfig")


class S3SourcePropertiesDict(TypedDict):
    bucket_name: str
    bucket_prefix: NotRequired[str]
    s3_input_format_config: NotRequired[S3InputFormatConfigDict]
