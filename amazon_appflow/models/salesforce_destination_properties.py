from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_transfer_api_salesforce_destination_properties import (
    DataTransferApiSalesforceDestinationPropertiesOrStr,
)
from .enums.write_operation_type_salesforce_destination_properties import (
    WriteOperationTypeSalesforceDestinationPropertiesOrStr,
)
from .error_handling_config import ErrorHandlingConfig, ErrorHandlingConfigDict


class SalesforceDestinationProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Salesforce flow destination."""

    id_field_names: Optional[list[str]] = Field(default=UNSET, alias="idFieldNames")
    """The name of the field that Amazon AppFlow uses as an ID when performing a write operation such as update or
    delete."""

    error_handling_config: Optional[ErrorHandlingConfig] = Field(default=UNSET, alias="errorHandlingConfig")
    write_operation_type: Optional[WriteOperationTypeSalesforceDestinationPropertiesOrStr] = Field(
        default=UNSET, alias="writeOperationType"
    )
    """This specifies the type of write operation to be performed in Salesforce. When the value is UPSERT, then
    idFieldNames is required."""

    data_transfer_api: Optional[DataTransferApiSalesforceDestinationPropertiesOrStr] = Field(
        default=UNSET, alias="dataTransferApi"
    )
    """Specifies which Salesforce API is used by Amazon AppFlow when your flow transfers data to Salesforce. AUTOMATIC
    The default. Amazon AppFlow selects which API to use based on the number of records that your flow transfers to
    Salesforce. If your flow transfers fewer than 1,000 records, Amazon AppFlow uses Salesforce REST API. If your flow
    transfers 1,000 records or more, Amazon AppFlow uses Salesforce Bulk API 2.0. Each of these Salesforce APIs
    structures data differently. If Amazon AppFlow selects the API automatically, be aware that, for recurring flows,
    the data output might vary from one flo"""


class SalesforceDestinationPropertiesDict(TypedDict):
    object_: str
    id_field_names: NotRequired[list[str]]
    error_handling_config: NotRequired[ErrorHandlingConfigDict]
    write_operation_type: NotRequired[WriteOperationTypeSalesforceDestinationPropertiesOrStr]
    data_transfer_api: NotRequired[DataTransferApiSalesforceDestinationPropertiesOrStr]
