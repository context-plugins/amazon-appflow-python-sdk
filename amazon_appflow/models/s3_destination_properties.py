from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_output_format_config import S3OutputFormatConfig, S3OutputFormatConfigDict


class S3DestinationProperties(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The Amazon S3 bucket name in which Amazon AppFlow places the transferred data."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The object key for the destination bucket in which Amazon AppFlow places the files."""

    s3_output_format_config: Optional[S3OutputFormatConfig] = Field(default=UNSET, alias="s3OutputFormatConfig")


class S3DestinationPropertiesDict(TypedDict):
    bucket_name: str
    bucket_prefix: NotRequired[str]
    s3_output_format_config: NotRequired[S3OutputFormatConfigDict]
