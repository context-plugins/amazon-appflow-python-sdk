from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_transfer_api import DataTransferApi, DataTransferApiDict


class CustomConnectorSourceProperties(SdkBaseModel):
    entity_name: str = Field(alias="entityName")
    """The entity specified in the custom connector as a source in the flow."""

    custom_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="customProperties")
    """Custom properties that are required to use the custom connector as a source."""

    data_transfer_api: Optional[DataTransferApi] = Field(default=UNSET, alias="dataTransferApi")


class CustomConnectorSourcePropertiesDict(TypedDict):
    entity_name: str
    custom_properties: NotRequired[dict[str, str]]
    data_transfer_api: NotRequired[DataTransferApiDict]
