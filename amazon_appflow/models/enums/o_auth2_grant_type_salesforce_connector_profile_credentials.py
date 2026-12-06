from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OAuth2GrantTypeSalesforceConnectorProfileCredentials(str, Enum):
    """Specifies the OAuth 2.0 grant type that Amazon AppFlow uses when it requests an access token from Salesforce.
    Amazon AppFlow requires an access token each time it attempts to access your Salesforce records. You can specify one
    of the following values: AUTHORIZATION_CODE Amazon AppFlow passes an authorization code when it requests the access
    token from Salesforce. Amazon AppFlow receives the authorization code from Salesforce after you log in to your
    Salesforce account and authorize Amazon AppFlow to access your records. JWT_BEARER Amazon AppFlow passes a JSON web
    token (JWT) when it requests t"""

    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    JWT_BEARER = "JWT_BEARER"

    __str__ = str.__str__


OAuth2GrantTypeSalesforceConnectorProfileCredentialsOrStr: TypeAlias = Annotated[
    OAuth2GrantTypeSalesforceConnectorProfileCredentials | str,
    open_enum_validator(OAuth2GrantTypeSalesforceConnectorProfileCredentials),
]
