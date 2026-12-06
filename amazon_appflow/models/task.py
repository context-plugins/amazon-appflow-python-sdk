from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_operator import ConnectorOperator, ConnectorOperatorDict
from .enums.task_type import TaskTypeOrStr


class Task(SdkBaseModel):
    source_fields: list[str] = Field(alias="sourceFields")
    """The source fields to which a particular task is applied."""

    connector_operator: Optional[ConnectorOperator] = Field(default=UNSET, alias="connectorOperator")
    destination_field: Optional[str] = Field(default=UNSET, alias="destinationField")
    """A field in a destination connector, or a field value against which Amazon AppFlow validates a source field."""

    task_type: TaskTypeOrStr = Field(alias="taskType")
    """Specifies the particular task implementation that Amazon AppFlow performs."""

    task_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="taskProperties")
    """A map used to store task-related information. The execution service looks for particular information based on the
    TaskType."""


class TaskDict(TypedDict):
    source_fields: list[str]
    connector_operator: NotRequired[ConnectorOperatorDict]
    destination_field: NotRequired[str]
    task_type: TaskTypeOrStr
    task_properties: NotRequired[dict[str, str]]
