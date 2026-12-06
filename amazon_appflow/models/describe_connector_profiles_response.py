from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_profile import ConnectorProfile, ConnectorProfileDict


class DescribeConnectorProfilesResponse(SdkBaseModel):
    connector_profile_details: Optional[list[ConnectorProfile]] = Field(default=UNSET, alias="connectorProfileDetails")
    """Returns information about the connector profiles associated with the flow."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data. If nextToken=null, this means that all records have been
    fetched."""


class DescribeConnectorProfilesResponseDict(TypedDict):
    connector_profile_details: NotRequired[list[ConnectorProfileDict]]
    next_token: NotRequired[str]
