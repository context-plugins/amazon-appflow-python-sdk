from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GlueDataCatalogConfig(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM role that grants Amazon AppFlow the permissions it needs to create Data
    Catalog tables, databases, and partitions. For an example IAM policy that has the required permissions, see
    Identity-based policy examples for Amazon AppFlow."""

    database_name: str = Field(alias="databaseName")
    """The name of the Data Catalog database that stores the metadata tables that Amazon AppFlow creates in your Amazon
    Web Services account. These tables contain metadata for the data that's transferred by the flow that you configure
    with this parameter. When you configure a new flow with this parameter, you must specify an existing database."""

    table_prefix: str = Field(alias="tablePrefix")
    """A naming prefix for each Data Catalog table that Amazon AppFlow creates for the flow that you configure with this
    setting. Amazon AppFlow adds the prefix to the beginning of the each table name."""


class GlueDataCatalogConfigDict(TypedDict):
    role_arn: str
    database_name: str
    table_prefix: str
