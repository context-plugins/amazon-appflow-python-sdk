from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upsolver_s3_output_format_config import UpsolverS3OutputFormatConfig, UpsolverS3OutputFormatConfigDict


class UpsolverDestinationProperties(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The Upsolver Amazon S3 bucket name in which Amazon AppFlow places the transferred data."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The object key for the destination Upsolver Amazon S3 bucket in which Amazon AppFlow places the files."""

    s3_output_format_config: UpsolverS3OutputFormatConfig = Field(alias="s3OutputFormatConfig")


class UpsolverDestinationPropertiesDict(TypedDict):
    bucket_name: str
    bucket_prefix: NotRequired[str]
    s3_output_format_config: UpsolverS3OutputFormatConfigDict
