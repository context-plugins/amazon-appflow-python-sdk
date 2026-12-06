from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftConnectorProfileProperties(SdkBaseModel):
    database_url: Optional[str] = Field(default=UNSET, alias="databaseUrl")
    """The JDBC URL of the Amazon Redshift cluster."""

    bucket_name: str = Field(alias="bucketName")
    """A name for the associated Amazon S3 bucket."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="bucketPrefix")
    """The object key for the destination bucket in which Amazon AppFlow places the files."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of IAM role that grants Amazon Redshift read-only access to Amazon S3. For more
    information, and for the polices that you attach to this role, see Allow Amazon Redshift to access your Amazon
    AppFlow data in Amazon S3."""

    data_api_role_arn: Optional[str] = Field(default=UNSET, alias="dataApiRoleArn")
    """The Amazon Resource Name (ARN) of an IAM role that permits Amazon AppFlow to access your Amazon Redshift database
    through the Data API. For more information, and for the polices that you attach to this role, see Allow Amazon
    AppFlow to access Amazon Redshift databases with the Data API."""

    is_redshift_serverless: Optional[bool] = Field(default=UNSET, alias="isRedshiftServerless")
    """Indicates whether the connector profile defines a connection to an Amazon Redshift Serverless data warehouse."""

    cluster_identifier: Optional[str] = Field(default=UNSET, alias="clusterIdentifier")
    """The unique ID that's assigned to an Amazon Redshift cluster."""

    workgroup_name: Optional[str] = Field(default=UNSET, alias="workgroupName")
    """The name of an Amazon Redshift workgroup."""

    database_name: Optional[str] = Field(default=UNSET, alias="databaseName")
    """The name of an Amazon Redshift database."""


class RedshiftConnectorProfilePropertiesDict(TypedDict):
    database_url: NotRequired[str]
    bucket_name: str
    bucket_prefix: NotRequired[str]
    role_arn: str
    data_api_role_arn: NotRequired[str]
    is_redshift_serverless: NotRequired[bool]
    cluster_identifier: NotRequired[str]
    workgroup_name: NotRequired[str]
    database_name: NotRequired[str]
