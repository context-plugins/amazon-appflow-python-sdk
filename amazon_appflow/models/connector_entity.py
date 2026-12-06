from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorEntity(SdkBaseModel):
    name: str
    """The name of the connector entity."""

    label: Optional[str] = UNSET
    """The label applied to the connector entity."""

    has_nested_entities: Optional[bool] = Field(default=UNSET, alias="hasNestedEntities")
    """Specifies whether the connector entity is a parent or a category and has more entities nested underneath it. If
    another call is made with entitiesPath = "the_current_entity_name_with_hasNestedEntities_true", then it returns the
    nested entities underneath it. This provides a way to retrieve all supported entities in a recursive fashion."""


class ConnectorEntityDict(TypedDict):
    name: str
    label: NotRequired[str]
    has_nested_entities: NotRequired[bool]
