from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_config import AggregationConfig, AggregationConfigDict
from .enums.file_type_upsolver_s3_output_format_config import FileTypeUpsolverS3OutputFormatConfigOrStr
from .prefix_config import PrefixConfig, PrefixConfigDict


class UpsolverS3OutputFormatConfig(SdkBaseModel):
    file_type: Optional[FileTypeUpsolverS3OutputFormatConfigOrStr] = Field(default=UNSET, alias="fileType")
    """Indicates the file type that Amazon AppFlow places in the Upsolver Amazon S3 bucket."""

    prefix_config: PrefixConfig = Field(alias="prefixConfig")
    aggregation_config: Optional[AggregationConfig] = Field(default=UNSET, alias="aggregationConfig")


class UpsolverS3OutputFormatConfigDict(TypedDict):
    file_type: NotRequired[FileTypeUpsolverS3OutputFormatConfigOrStr]
    prefix_config: PrefixConfigDict
    aggregation_config: NotRequired[AggregationConfigDict]
