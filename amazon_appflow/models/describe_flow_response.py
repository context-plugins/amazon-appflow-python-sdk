from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination_flow_config import DestinationFlowConfig, DestinationFlowConfigDict
from .enums.flow_status import FlowStatusOrStr
from .execution_details import ExecutionDetails, ExecutionDetailsDict
from .metadata_catalog_config import MetadataCatalogConfig, MetadataCatalogConfigDict
from .metadata_catalog_detail import MetadataCatalogDetail, MetadataCatalogDetailDict
from .source_flow_config import SourceFlowConfig, SourceFlowConfigDict
from .task import Task, TaskDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class DescribeFlowResponse(SdkBaseModel):
    flow_arn: Optional[str] = Field(default=UNSET, alias="flowArn")
    """The flow's Amazon Resource Name (ARN)."""

    description: Optional[str] = UNSET
    """A description of the flow."""

    flow_name: Optional[str] = Field(default=UNSET, alias="flowName")
    """The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only."""

    kms_arn: Optional[str] = Field(default=UNSET, alias="kmsArn")
    """The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is
    required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon
    AppFlow uses the Amazon AppFlow-managed KMS key."""

    flow_status: Optional[FlowStatusOrStr] = Field(default=UNSET, alias="flowStatus")
    """Indicates the current status of the flow."""

    flow_status_message: Optional[str] = Field(default=UNSET, alias="flowStatusMessage")
    """Contains an error message if the flow status is in a suspended or error state. This applies only to scheduled or
    event-triggered flows."""

    source_flow_config: Optional[SourceFlowConfig] = Field(default=UNSET, alias="sourceFlowConfig")
    destination_flow_config_list: Optional[list[DestinationFlowConfig]] = Field(
        default=UNSET, alias="destinationFlowConfigList"
    )
    """The configuration that controls how Amazon AppFlow transfers data to the destination connector."""

    last_run_execution_details: Optional[ExecutionDetails] = Field(default=UNSET, alias="lastRunExecutionDetails")
    trigger_config: Optional[TriggerConfig] = Field(default=UNSET, alias="triggerConfig")
    tasks: Optional[list[Task]] = UNSET
    """A list of tasks that Amazon AppFlow performs while transferring the data in the flow run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Specifies when the flow was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Specifies when the flow was last updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The ARN of the user who created the flow."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """Specifies the user name of the account that performed the most recent update."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for your flow."""

    metadata_catalog_config: Optional[MetadataCatalogConfig] = Field(default=UNSET, alias="metadataCatalogConfig")
    last_run_metadata_catalog_details: Optional[list[MetadataCatalogDetail]] = Field(
        default=UNSET, alias="lastRunMetadataCatalogDetails"
    )
    """Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated
    flow run."""

    schema_version: Optional[int] = Field(default=UNSET, alias="schemaVersion")
    """The version number of your data schema. Amazon AppFlow assigns this version number. The version number increases
    by one when you change any of the following settings in your flow configuration: Source-to-destination field
    mappings Field data types Partition keys"""


class DescribeFlowResponseDict(TypedDict):
    flow_arn: NotRequired[str]
    description: NotRequired[str]
    flow_name: NotRequired[str]
    kms_arn: NotRequired[str]
    flow_status: NotRequired[FlowStatusOrStr]
    flow_status_message: NotRequired[str]
    source_flow_config: NotRequired[SourceFlowConfigDict]
    destination_flow_config_list: NotRequired[list[DestinationFlowConfigDict]]
    last_run_execution_details: NotRequired[ExecutionDetailsDict]
    trigger_config: NotRequired[TriggerConfigDict]
    tasks: NotRequired[list[TaskDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_updated_by: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    metadata_catalog_config: NotRequired[MetadataCatalogConfigDict]
    last_run_metadata_catalog_details: NotRequired[list[MetadataCatalogDetailDict]]
    schema_version: NotRequired[int]
