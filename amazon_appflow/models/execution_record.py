from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr
from .execution_result import ExecutionResult, ExecutionResultDict
from .metadata_catalog_detail import MetadataCatalogDetail, MetadataCatalogDetailDict


class ExecutionRecord(SdkBaseModel):
    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """Specifies the identifier of the given flow run."""

    execution_status: Optional[ExecutionStatusOrStr] = Field(default=UNSET, alias="executionStatus")
    """Specifies the flow run status and whether it is in progress, has completed successfully, or has failed."""

    execution_result: Optional[ExecutionResult] = Field(default=UNSET, alias="executionResult")
    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """Specifies the start time of the flow run."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Specifies the time of the most recent update."""

    data_pull_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dataPullStartTime")
    """The timestamp that determines the first new or updated record to be transferred in the flow run."""

    data_pull_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dataPullEndTime")
    """The timestamp that indicates the last new or updated record to be transferred in the flow run."""

    metadata_catalog_details: Optional[list[MetadataCatalogDetail]] = Field(
        default=UNSET, alias="metadataCatalogDetails"
    )
    """Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated
    flow run."""


class ExecutionRecordDict(TypedDict):
    execution_id: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusOrStr]
    execution_result: NotRequired[ExecutionResultDict]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    data_pull_start_time: NotRequired[RFC3339DateTime]
    data_pull_end_time: NotRequired[RFC3339DateTime]
    metadata_catalog_details: NotRequired[list[MetadataCatalogDetailDict]]
