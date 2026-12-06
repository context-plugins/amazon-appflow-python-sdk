from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth_properties import OAuthProperties, OAuthPropertiesDict


class SapoDataConnectorProfileProperties(SdkBaseModel):
    application_host_url: str = Field(alias="applicationHostUrl")
    """The location of the SAPOData resource."""

    application_service_path: str = Field(alias="applicationServicePath")
    """The application path to catalog service."""

    port_number: int = Field(alias="portNumber")
    """The port number of the SAPOData instance."""

    client_number: str = Field(alias="clientNumber")
    """The client number for the client creating the connection."""

    logon_language: Optional[str] = Field(default=UNSET, alias="logonLanguage")
    """The logon language of SAPOData instance."""

    private_link_service_name: Optional[str] = Field(default=UNSET, alias="privateLinkServiceName")
    """The SAPOData Private Link service name to be used for private data transfers."""

    o_auth_properties: Optional[OAuthProperties] = Field(default=UNSET, alias="oAuthProperties")
    disable_sso: Optional[bool] = Field(default=UNSET, alias="disableSSO")
    """If you set this parameter to true, Amazon AppFlow bypasses the single sign-on (SSO) settings in your SAP account
    when it accesses your SAP OData instance. Whether you need this option depends on the types of credentials that you
    applied to your SAP OData connection profile. If your profile uses basic authentication credentials, SAP SSO can
    prevent Amazon AppFlow from connecting to your account with your username and password. In this case, bypassing SSO
    makes it possible for Amazon AppFlow to connect successfully. However, if your profile uses OAuth credentials, this
    parameter has no affect."""


class SapoDataConnectorProfilePropertiesDict(TypedDict):
    application_host_url: str
    application_service_path: str
    port_number: int
    client_number: str
    logon_language: NotRequired[str]
    private_link_service_name: NotRequired[str]
    o_auth_properties: NotRequired[OAuthPropertiesDict]
    disable_sso: NotRequired[bool]
