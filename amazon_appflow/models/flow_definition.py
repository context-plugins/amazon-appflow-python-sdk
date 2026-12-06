from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.destination_connector_type import DestinationConnectorTypeOrStr
from .enums.flow_status import FlowStatusOrStr
from .enums.source_connector_type import SourceConnectorTypeOrStr
from .enums.trigger_type import TriggerTypeOrStr
from .execution_details import ExecutionDetails, ExecutionDetailsDict


class FlowDefinition(SdkBaseModel):
    flow_arn: Optional[str] = Field(default=UNSET, alias="flowArn")
    """The flow's Amazon Resource Name (ARN)."""

    description: Optional[str] = UNSET
    """A user-entered description of the flow."""

    flow_name: Optional[str] = Field(default=UNSET, alias="flowName")
    """The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only."""

    flow_status: Optional[FlowStatusOrStr] = Field(default=UNSET, alias="flowStatus")
    """Indicates the current status of the flow."""

    source_connector_type: Optional[SourceConnectorTypeOrStr] = Field(default=UNSET, alias="sourceConnectorType")
    """Specifies the source connector type, such as Salesforce, Amazon S3, Amplitude, and so on."""

    source_connector_label: Optional[str] = Field(default=UNSET, alias="sourceConnectorLabel")
    """The label of the source connector in the flow."""

    destination_connector_type: Optional[DestinationConnectorTypeOrStr] = Field(
        default=UNSET, alias="destinationConnectorType"
    )
    """Specifies the destination connector type, such as Salesforce, Amazon S3, Amplitude, and so on."""

    destination_connector_label: Optional[str] = Field(default=UNSET, alias="destinationConnectorLabel")
    """The label of the destination connector in the flow."""

    trigger_type: Optional[TriggerTypeOrStr] = Field(default=UNSET, alias="triggerType")
    """Specifies the type of flow trigger. This can be OnDemand, Scheduled, or Event."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Specifies when the flow was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Specifies when the flow was last updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The ARN of the user who created the flow."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """Specifies the account user name that most recently updated the flow."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for your flow."""

    last_run_execution_details: Optional[ExecutionDetails] = Field(default=UNSET, alias="lastRunExecutionDetails")


class FlowDefinitionDict(TypedDict):
    flow_arn: NotRequired[str]
    description: NotRequired[str]
    flow_name: NotRequired[str]
    flow_status: NotRequired[FlowStatusOrStr]
    source_connector_type: NotRequired[SourceConnectorTypeOrStr]
    source_connector_label: NotRequired[str]
    destination_connector_type: NotRequired[DestinationConnectorTypeOrStr]
    destination_connector_label: NotRequired[str]
    trigger_type: NotRequired[TriggerTypeOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_updated_by: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    last_run_execution_details: NotRequired[ExecutionDetailsDict]
