from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_describe_connectors_request import ConnectorTypeDescribeConnectorsRequestOrStr


class DescribeConnectorsRequest(SdkBaseModel):
    connector_types: Optional[list[ConnectorTypeDescribeConnectorsRequestOrStr]] = Field(
        default=UNSET, alias="connectorTypes"
    )
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items that should be returned in the result set. The default is 20."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data."""


class DescribeConnectorsRequestDict(TypedDict):
    connector_types: NotRequired[list[ConnectorTypeDescribeConnectorsRequestOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
