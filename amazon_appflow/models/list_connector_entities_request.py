from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr


class ListConnectorEntitiesRequest(SdkBaseModel):
    connector_profile_name: Optional[str] = Field(default=UNSET, alias="connectorProfileName")
    """The name of the connector profile. The name is unique for each ConnectorProfile in the Amazon Web Services
    account, and is used to query the downstream connector."""

    connector_type: Optional[ConnectorTypeVariantCpezplOrStr] = Field(default=UNSET, alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    entities_path: Optional[str] = Field(default=UNSET, alias="entitiesPath")
    """This optional parameter is specific to connector implementation. Some connectors support multiple levels or
    categories of entities. You can find out the list of roots for such providers by sending a request without the
    entitiesPath parameter. If the connector supports entities at different roots, this initial request returns the list
    of roots. Otherwise, this request returns all entities supported by the provider."""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The version of the API that's used by the connector."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items that the operation returns in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that was provided by your prior ListConnectorEntities operation if the response was too big for the page
    size. You specify this token to get the next page of results in paginated response."""


class ListConnectorEntitiesRequestDict(TypedDict):
    connector_profile_name: NotRequired[str]
    connector_type: NotRequired[ConnectorTypeVariantCpezplOrStr]
    entities_path: NotRequired[str]
    api_version: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
