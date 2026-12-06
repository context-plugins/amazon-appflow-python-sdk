from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_transfer_api_salesforce_source_properties import DataTransferApiSalesforceSourcePropertiesOrStr


class SalesforceSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Salesforce flow source."""

    enable_dynamic_field_update: Optional[bool] = Field(default=UNSET, alias="enableDynamicFieldUpdate")
    """The flag that enables dynamic fetching of new (recently added) fields in the Salesforce objects while running a
    flow."""

    include_deleted_records: Optional[bool] = Field(default=UNSET, alias="includeDeletedRecords")
    """Indicates whether Amazon AppFlow includes deleted files in the flow run."""

    data_transfer_api: Optional[DataTransferApiSalesforceSourcePropertiesOrStr] = Field(
        default=UNSET, alias="dataTransferApi"
    )
    """Specifies which Salesforce API is used by Amazon AppFlow when your flow transfers data from Salesforce. AUTOMATIC
    The default. Amazon AppFlow selects which API to use based on the number of records that your flow transfers from
    Salesforce. If your flow transfers fewer than 1,000,000 records, Amazon AppFlow uses Salesforce REST API. If your
    flow transfers 1,000,000 records or more, Amazon AppFlow uses Salesforce Bulk API 2.0. Each of these Salesforce APIs
    structures data differently. If Amazon AppFlow selects the API automatically, be aware that, for recurring flows,
    the data output might vary"""


class SalesforceSourcePropertiesDict(TypedDict):
    object_: str
    enable_dynamic_field_update: NotRequired[bool]
    include_deleted_records: NotRequired[bool]
    data_transfer_api: NotRequired[DataTransferApiSalesforceSourcePropertiesOrStr]
