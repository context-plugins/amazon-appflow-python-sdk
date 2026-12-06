from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileTypeUpsolverS3OutputFormatConfig(str, Enum):
    """Indicates the file type that Amazon AppFlow places in the Upsolver Amazon S3 bucket."""

    CSV = "CSV"
    JSON = "JSON"
    PARQUET = "PARQUET"

    __str__ = str.__str__


FileTypeUpsolverS3OutputFormatConfigOrStr: TypeAlias = Annotated[
    FileTypeUpsolverS3OutputFormatConfig | str, open_enum_validator(FileTypeUpsolverS3OutputFormatConfig)
]
