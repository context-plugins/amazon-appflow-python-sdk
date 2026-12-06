from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_transfer_api_salesforce_metadata import DataTransferApiSalesforceMetadataOrStr
from .enums.oauth2_grant_types_supported import Oauth2GrantTypesSupportedOrStr


class SalesforceMetadata(SdkBaseModel):
    o_auth_scopes: Optional[list[str]] = Field(default=UNSET, alias="oAuthScopes")
    """The desired authorization scope for the Salesforce account."""

    data_transfer_apis: Optional[list[DataTransferApiSalesforceMetadataOrStr]] = Field(
        default=UNSET, alias="dataTransferApis"
    )
    """The Salesforce APIs that you can have Amazon AppFlow use when your flows transfers data to or from Salesforce."""

    oauth2_grant_types_supported: Optional[list[Oauth2GrantTypesSupportedOrStr]] = Field(
        default=UNSET, alias="oauth2GrantTypesSupported"
    )
    """The OAuth 2.0 grant types that Amazon AppFlow can use when it requests an access token from Salesforce. Amazon
    AppFlow requires an access token each time it attempts to access your Salesforce records. AUTHORIZATION_CODE Amazon
    AppFlow passes an authorization code when it requests the access token from Salesforce. Amazon AppFlow receives the
    authorization code from Salesforce after you log in to your Salesforce account and authorize Amazon AppFlow to
    access your records. JWT_BEARER Amazon AppFlow passes a JSON web token (JWT) when it requests the access token from
    Salesforce. You provide the JW"""


class SalesforceMetadataDict(TypedDict):
    o_auth_scopes: NotRequired[list[str]]
    data_transfer_apis: NotRequired[list[DataTransferApiSalesforceMetadataOrStr]]
    oauth2_grant_types_supported: NotRequired[list[Oauth2GrantTypesSupportedOrStr]]
