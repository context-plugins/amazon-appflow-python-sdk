from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_profile_credentials import ConnectorProfileCredentials, ConnectorProfileCredentialsDict
from .connector_profile_properties import ConnectorProfileProperties, ConnectorProfilePropertiesDict


class ConnectorProfileConfig(SdkBaseModel):
    connector_profile_properties: ConnectorProfileProperties = Field(alias="connectorProfileProperties")
    connector_profile_credentials: Optional[ConnectorProfileCredentials] = Field(
        default=UNSET, alias="connectorProfileCredentials"
    )


class ConnectorProfileConfigDict(TypedDict):
    connector_profile_properties: ConnectorProfilePropertiesDict
    connector_profile_credentials: NotRequired[ConnectorProfileCredentialsDict]
