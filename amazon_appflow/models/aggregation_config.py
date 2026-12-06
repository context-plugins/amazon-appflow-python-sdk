from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_type import AggregationTypeOrStr


class AggregationConfig(SdkBaseModel):
    aggregation_type: Optional[AggregationTypeOrStr] = Field(default=UNSET, alias="aggregationType")
    """Specifies whether Amazon AppFlow aggregates the flow records into a single file, or leave them unaggregated."""

    target_file_size: Optional[int] = Field(default=UNSET, alias="targetFileSize")
    """The desired file size, in MB, for each output file that Amazon AppFlow writes to the flow destination. For each
    file, Amazon AppFlow attempts to achieve the size that you specify. The actual file sizes might differ from this
    target based on the number and size of the records that each file contains."""


class AggregationConfigDict(TypedDict):
    aggregation_type: NotRequired[AggregationTypeOrStr]
    target_file_size: NotRequired[int]
