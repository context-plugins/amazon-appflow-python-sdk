from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_data_transfer_api import TypeDataTransferApiOrStr


class DataTransferApi(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the connector application API."""

    type_: Optional[TypeDataTransferApiOrStr] = Field(default=UNSET, alias="Type")
    """You can specify one of the following types: AUTOMATIC The default. Optimizes a flow for datasets that fluctuate
    in size from small to large. For each flow run, Amazon AppFlow chooses to use the SYNC or ASYNC API type based on
    the amount of data that the run transfers. SYNC A synchronous API. This type of API optimizes a flow for small to
    medium-sized datasets. ASYNC An asynchronous API. This type of API optimizes a flow for large datasets."""


class DataTransferApiDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeDataTransferApiOrStr]
