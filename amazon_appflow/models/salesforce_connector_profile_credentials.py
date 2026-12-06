from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_o_auth_request import ConnectorOAuthRequest, ConnectorOAuthRequestDict
from .enums.o_auth2_grant_type_salesforce_connector_profile_credentials import (
    OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr,
)


class SalesforceConnectorProfileCredentials(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The credentials used to access protected Salesforce resources."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """The credentials used to acquire new access tokens."""

    o_auth_request: Optional[ConnectorOAuthRequest] = Field(default=UNSET, alias="oAuthRequest")
    client_credentials_arn: Optional[str] = Field(default=UNSET, alias="clientCredentialsArn")
    """The secret manager ARN, which contains the client ID and client secret of the connected app."""

    o_auth2_grant_type: Optional[OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr] = Field(
        default=UNSET, alias="oAuth2GrantType"
    )
    """Specifies the OAuth 2.0 grant type that Amazon AppFlow uses when it requests an access token from Salesforce.
    Amazon AppFlow requires an access token each time it attempts to access your Salesforce records. You can specify one
    of the following values: AUTHORIZATION_CODE Amazon AppFlow passes an authorization code when it requests the access
    token from Salesforce. Amazon AppFlow receives the authorization code from Salesforce after you log in to your
    Salesforce account and authorize Amazon AppFlow to access your records. JWT_BEARER Amazon AppFlow passes a JSON web
    token (JWT) when it requests t"""

    jwt_token: Optional[str] = Field(default=UNSET, alias="jwtToken")
    """A JSON web token (JWT) that authorizes Amazon AppFlow to access your Salesforce records."""


class SalesforceConnectorProfileCredentialsDict(TypedDict):
    access_token: NotRequired[str]
    refresh_token: NotRequired[str]
    o_auth_request: NotRequired[ConnectorOAuthRequestDict]
    client_credentials_arn: NotRequired[str]
    o_auth2_grant_type: NotRequired[OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr]
    jwt_token: NotRequired[str]
