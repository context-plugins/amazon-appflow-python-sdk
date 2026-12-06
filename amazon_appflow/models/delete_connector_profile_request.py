from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteConnectorProfileRequest(SdkBaseModel):
    connector_profile_name: str = Field(alias="connectorProfileName")
    """The name of the connector profile. The name is unique for each ConnectorProfile in your account."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="forceDelete")
    """Indicates whether Amazon AppFlow should delete the profile, even if it is currently in use in one or more
    flows."""


class DeleteConnectorProfileRequestDict(TypedDict):
    connector_profile_name: str
    force_delete: NotRequired[bool]
