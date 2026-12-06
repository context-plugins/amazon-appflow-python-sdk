from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorHandlingConfig(SdkBaseModel):
    fail_on_first_destination_error: Optional[bool] = Field(default=UNSET, alias="failOnFirstDestinationError")
    """Specifies if the flow should fail after the first instance of a failure when attempting to place data in the
    destination."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """Specifies the Amazon S3 bucket prefix."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """Specifies the name of the Amazon S3 bucket."""


class ErrorHandlingConfigDict(TypedDict):
    fail_on_first_destination_error: NotRequired[bool]
    bucket_prefix: NotRequired[str]
    bucket_name: NotRequired[str]
