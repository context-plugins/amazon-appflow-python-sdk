from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SalesforceConnectorProfileProperties(SdkBaseModel):
    instance_url: Optional[str] = Field(default=UNSET, alias="instanceUrl")
    """The location of the Salesforce resource."""

    is_sandbox_environment: Optional[bool] = Field(default=UNSET, alias="isSandboxEnvironment")
    """Indicates whether the connector profile applies to a sandbox or production environment."""

    use_private_link_for_metadata_and_authorization: Optional[bool] = Field(
        default=UNSET, alias="usePrivateLinkForMetadataAndAuthorization"
    )
    """If the connection mode for the connector profile is private, this parameter sets whether Amazon AppFlow uses the
    private network to send metadata and authorization calls to Salesforce. Amazon AppFlow sends private calls through
    Amazon Web Services PrivateLink. These calls travel through Amazon Web Services infrastructure without being exposed
    to the public internet. Set either of the following values: true Amazon AppFlow sends all calls to Salesforce over
    the private network. These private calls are: Calls to get metadata about your Salesforce records. This metadata
    describes your Salesforce o"""


class SalesforceConnectorProfilePropertiesDict(TypedDict):
    instance_url: NotRequired[str]
    is_sandbox_environment: NotRequired[bool]
    use_private_link_for_metadata_and_authorization: NotRequired[bool]
