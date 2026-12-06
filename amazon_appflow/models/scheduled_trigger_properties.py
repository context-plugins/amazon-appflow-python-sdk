from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.data_pull_mode import DataPullModeOrStr


class ScheduledTriggerProperties(SdkBaseModel):
    schedule_expression: str = Field(alias="scheduleExpression")
    """The scheduling expression that determines the rate at which the schedule will run, for example rate(5minutes)."""

    data_pull_mode: Optional[DataPullModeOrStr] = Field(default=UNSET, alias="dataPullMode")
    """Specifies whether a scheduled flow has an incremental data transfer or a complete data transfer for each flow
    run."""

    schedule_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduleStartTime")
    """The time at which the scheduled flow starts. The time is formatted as a timestamp that follows the ISO 8601
    standard, such as 2022-04-26T13:00:00-07:00."""

    schedule_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="scheduleEndTime")
    """The time at which the scheduled flow ends. The time is formatted as a timestamp that follows the ISO 8601
    standard, such as 2022-04-27T13:00:00-07:00."""

    timezone: Optional[str] = UNSET
    """Specifies the time zone used when referring to the dates and times of a scheduled flow, such as America/New_York.
    This time zone is only a descriptive label. It doesn't affect how Amazon AppFlow interprets the timestamps that you
    specify to schedule the flow. If you want to schedule a flow by using times in a particular time zone, indicate the
    time zone as a UTC offset in your timestamps. For example, the UTC offsets for the America/New_York timezone are
    -04:00 EDT and -05:00 EST."""

    schedule_offset: Optional[int] = Field(default=UNSET, alias="scheduleOffset")
    """Specifies the optional offset that is added to the time interval for a schedule-triggered flow."""

    first_execution_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstExecutionFrom")
    """Specifies the date range for the records to import from the connector in the first flow run."""

    flow_error_deactivation_threshold: Optional[int] = Field(default=UNSET, alias="flowErrorDeactivationThreshold")
    """Defines how many times a scheduled flow fails consecutively before Amazon AppFlow deactivates it."""


class ScheduledTriggerPropertiesDict(TypedDict):
    schedule_expression: str
    data_pull_mode: NotRequired[DataPullModeOrStr]
    schedule_start_time: NotRequired[RFC3339DateTime]
    schedule_end_time: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    schedule_offset: NotRequired[int]
    first_execution_from: NotRequired[RFC3339DateTime]
    flow_error_deactivation_threshold: NotRequired[int]
