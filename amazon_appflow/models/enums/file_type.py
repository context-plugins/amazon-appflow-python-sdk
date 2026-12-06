from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileType(str, Enum):
    """Indicates the file type that Amazon AppFlow places in the Amazon S3 bucket."""

    CSV = "CSV"
    JSON = "JSON"
    PARQUET = "PARQUET"

    __str__ = str.__str__


FileTypeOrStr: TypeAlias = Annotated[FileType | str, open_enum_validator(FileType)]
