from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_variant_cpezpl import ConnectorTypeVariantCpezplOrStr


class DescribeConnectorProfilesRequest(SdkBaseModel):
    connector_profile_names: Optional[list[str]] = Field(default=UNSET, alias="connectorProfileNames")
    """The name of the connector profile. The name is unique for each ConnectorProfile in the Amazon Web Services
    account."""

    connector_type: Optional[ConnectorTypeVariantCpezplOrStr] = Field(default=UNSET, alias="connectorType")
    """The type of connector, such as Salesforce, Amplitude, and so on."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The name of the connector. The name is unique for each ConnectorRegistration in your Amazon Web Services account.
    Only needed if calling for CUSTOMCONNECTOR connector type/."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Specifies the maximum number of items that should be returned in the result set. The default for maxResults is 20
    (for all paginated API operations)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of data."""


class DescribeConnectorProfilesRequestDict(TypedDict):
    connector_profile_names: NotRequired[list[str]]
    connector_type: NotRequired[ConnectorTypeVariantCpezplOrStr]
    connector_label: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
