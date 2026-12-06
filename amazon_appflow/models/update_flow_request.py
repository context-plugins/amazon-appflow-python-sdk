from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_flow_config import DestinationFlowConfig, DestinationFlowConfigDict
from .metadata_catalog_config import MetadataCatalogConfig, MetadataCatalogConfigDict
from .source_flow_config import SourceFlowConfig, SourceFlowConfigDict
from .task import Task, TaskDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class UpdateFlowRequest(SdkBaseModel):
    flow_name: str = Field(alias="flowName")
    """The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only."""

    description: Optional[str] = UNSET
    """A description of the flow."""

    trigger_config: TriggerConfig = Field(alias="triggerConfig")
    source_flow_config: SourceFlowConfig = Field(alias="sourceFlowConfig")
    destination_flow_config_list: list[DestinationFlowConfig] = Field(alias="destinationFlowConfigList")
    """The configuration that controls how Amazon AppFlow transfers data to the destination connector."""

    tasks: list[Task]
    """A list of tasks that Amazon AppFlow performs while transferring the data in the flow run."""

    metadata_catalog_config: Optional[MetadataCatalogConfig] = Field(default=UNSET, alias="metadataCatalogConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The clientToken parameter is an idempotency token. It ensures that your UpdateFlow request completes only once.
    You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry
    the request with the same clientToken parameter value. If you omit a clientToken value, the Amazon Web Services SDK
    that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a
    network error. You must provide your own value for other use cases. If you specify input parameters that differ from
    your first request, an error"""


class UpdateFlowRequestDict(TypedDict):
    flow_name: str
    description: NotRequired[str]
    trigger_config: TriggerConfigDict
    source_flow_config: SourceFlowConfigDict
    destination_flow_config_list: list[DestinationFlowConfigDict]
    tasks: list[TaskDict]
    metadata_catalog_config: NotRequired[MetadataCatalogConfigDict]
    client_token: NotRequired[str]
