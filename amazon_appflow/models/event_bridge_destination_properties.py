from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict


class EventBridgeDestinationProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Amazon EventBridge flow destination."""

    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")


class EventBridgeDestinationPropertiesDict(TypedDict):
    object_: str
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
