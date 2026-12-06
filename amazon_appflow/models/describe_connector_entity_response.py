from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connector_entity_field import ConnectorEntityField, ConnectorEntityFieldDict


class DescribeConnectorEntityResponse(SdkBaseModel):
    connector_entity_fields: list[ConnectorEntityField] = Field(alias="connectorEntityFields")
    """Describes the fields for that connector entity. For example, for an account entity, the fields would be account
    name, account ID, and so on."""


class DescribeConnectorEntityResponseDict(TypedDict):
    connector_entity_fields: list[ConnectorEntityFieldDict]
