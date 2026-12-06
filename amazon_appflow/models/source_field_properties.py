from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceFieldProperties(SdkBaseModel):
    is_retrievable: Optional[bool] = Field(default=UNSET, alias="isRetrievable")
    """Indicates whether the field can be returned in a search result."""

    is_queryable: Optional[bool] = Field(default=UNSET, alias="isQueryable")
    """Indicates if the field can be queried."""

    is_timestamp_field_for_incremental_queries: Optional[bool] = Field(
        default=UNSET, alias="isTimestampFieldForIncrementalQueries"
    )
    """Indicates if this timestamp field can be used for incremental queries."""


class SourceFieldPropertiesDict(TypedDict):
    is_retrievable: NotRequired[bool]
    is_queryable: NotRequired[bool]
    is_timestamp_field_for_incremental_queries: NotRequired[bool]
