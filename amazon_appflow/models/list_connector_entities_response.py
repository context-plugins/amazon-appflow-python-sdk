from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListConnectorEntitiesResponse(SdkBaseModel):
    connector_entity_map: dict[str, Any] = Field(alias="connectorEntityMap")
    """The response of ListConnectorEntities lists entities grouped by category. This map's key represents the group
    name, and its value contains the list of entities belonging to that group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that you specify in your next ListConnectorEntities operation to get the next page of results in
    paginated response. The ListConnectorEntities operation provides this token if the response is too big for the page
    size."""


class ListConnectorEntitiesResponseDict(TypedDict):
    connector_entity_map: dict[str, Any]
    next_token: NotRequired[str]
