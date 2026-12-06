from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_detail import ConnectorDetail, ConnectorDetailDict


class ListConnectorsResponse(SdkBaseModel):
    connectors: Optional[list[ConnectorDetail]] = UNSET
    """Contains information about the connectors supported by Amazon AppFlow."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data. If nextToken=null, this means that all records have been
    fetched."""


class ListConnectorsResponseDict(TypedDict):
    connectors: NotRequired[list[ConnectorDetailDict]]
    next_token: NotRequired[str]
