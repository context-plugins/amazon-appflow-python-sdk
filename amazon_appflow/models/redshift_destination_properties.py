from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict


class RedshiftDestinationProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Amazon Redshift flow destination."""

    intermediate_bucket_name: str = Field(alias="intermediateBucketName")
    """The intermediate bucket that Amazon AppFlow uses when moving data into Amazon Redshift."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The object key for the bucket in which Amazon AppFlow places the destination files."""

    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")


class RedshiftDestinationPropertiesDict(TypedDict):
    object_: str
    intermediate_bucket_name: str
    bucket_prefix: NotRequired[str]
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
