from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type_describe_connector_request import ConnectorTypeDescribeConnectorRequestOrStr


class DescribeConnectorRequest(SdkBaseModel):
    connector_type: ConnectorTypeDescribeConnectorRequestOrStr = Field(alias="connectorType")
    """The connector type, such as CUSTOMCONNECTOR, Saleforce, Marketo. Please choose CUSTOMCONNECTOR for Lambda based
    custom connectors."""

    connector_label: Optional[str] = Field(default=UNSET, alias="connectorLabel")
    """The label of the connector. The label is unique for each ConnectorRegistration in your Amazon Web Services
    account. Only needed if calling for CUSTOMCONNECTOR connector type/."""


class DescribeConnectorRequestDict(TypedDict):
    connector_type: ConnectorTypeDescribeConnectorRequestOrStr
    connector_label: NotRequired[str]
