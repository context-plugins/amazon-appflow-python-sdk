from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnowflakeConnectorProfileProperties(SdkBaseModel):
    warehouse: str
    """The name of the Snowflake warehouse."""

    stage: str
    """The name of the Amazon S3 stage that was created while setting up an Amazon S3 stage in the Snowflake account.
    This is written in the following format: ."""

    bucket_name: str = Field(alias="bucketName")
    """The name of the Amazon S3 bucket associated with Snowflake."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The bucket path that refers to the Amazon S3 bucket associated with Snowflake."""

    private_link_service_name: Optional[str] = Field(default=UNSET, alias="privateLinkServiceName")
    """The Snowflake Private Link service name to be used for private data transfers."""

    account_name: Optional[str] = Field(default=UNSET, alias="accountName")
    """The name of the account."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region of the Snowflake account."""


class SnowflakeConnectorProfilePropertiesDict(TypedDict):
    warehouse: str
    stage: str
    bucket_name: str
    bucket_prefix: NotRequired[str]
    private_link_service_name: NotRequired[str]
    account_name: NotRequired[str]
    region: NotRequired[str]
