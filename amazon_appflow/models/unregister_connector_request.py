from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnregisterConnectorRequest(SdkBaseModel):
    connector_label: str = Field(alias="connectorLabel")
    """The label of the connector. The label is unique for each ConnectorRegistration in your Amazon Web Services
    account."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="forceDelete")
    """Indicates whether Amazon AppFlow should unregister the connector, even if it is currently in use in one or more
    connector profiles. The default value is false."""


class UnregisterConnectorRequestDict(TypedDict):
    connector_label: str
    force_delete: NotRequired[bool]
