from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.s3_input_file_type import S3InputFileTypeOrStr


class S3InputFormatConfig(SdkBaseModel):
    s3_input_file_type: Optional[S3InputFileTypeOrStr] = Field(default=UNSET, alias="s3InputFileType")
    """The file type that Amazon AppFlow gets from your Amazon S3 bucket."""


class S3InputFormatConfigDict(TypedDict):
    s3_input_file_type: NotRequired[S3InputFileTypeOrStr]
