from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3InputFileType(str, Enum):
    """The file type that Amazon AppFlow gets from your Amazon S3 bucket."""

    CSV = "CSV"
    JSON = "JSON"

    __str__ = str.__str__


S3InputFileTypeOrStr: TypeAlias = Annotated[S3InputFileType | str, open_enum_validator(S3InputFileType)]
