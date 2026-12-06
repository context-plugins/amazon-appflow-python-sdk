from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_config import AggregationConfig, AggregationConfigDict
from .enums.file_type import FileTypeOrStr
from .prefix_config import PrefixConfig, PrefixConfigDict


class S3OutputFormatConfig(SdkBaseModel):
    file_type: Optional[FileTypeOrStr] = Field(default=UNSET, alias="fileType")
    """Indicates the file type that Amazon AppFlow places in the Amazon S3 bucket."""

    prefix_config: Optional[PrefixConfig] = Field(default=UNSET, alias="prefixConfig")
    aggregation_config: Optional[AggregationConfig] = Field(default=UNSET, alias="aggregationConfig")
    preserve_source_data_typing: Optional[bool] = Field(default=UNSET, alias="preserveSourceDataTyping")
    """If your file output format is Parquet, use this parameter to set whether Amazon AppFlow preserves the data types
    in your source data when it writes the output to Amazon S3. true: Amazon AppFlow preserves the data types when it
    writes to Amazon S3. For example, an integer or 1 in your source data is still an integer in your output. false:
    Amazon AppFlow converts all of the source data into strings when it writes to Amazon S3. For example, an integer of
    1 in your source data becomes the string "1" in the output."""


class S3OutputFormatConfigDict(TypedDict):
    file_type: NotRequired[FileTypeOrStr]
    prefix_config: NotRequired[PrefixConfigDict]
    aggregation_config: NotRequired[AggregationConfigDict]
    preserve_source_data_typing: NotRequired[bool]
