from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataTransferApiSalesforceDestinationProperties(str, Enum):
    """Specifies which Salesforce API is used by Amazon AppFlow when your flow transfers data to Salesforce. AUTOMATIC
    The default. Amazon AppFlow selects which API to use based on the number of records that your flow transfers to
    Salesforce. If your flow transfers fewer than 1,000 records, Amazon AppFlow uses Salesforce REST API. If your flow
    transfers 1,000 records or more, Amazon AppFlow uses Salesforce Bulk API 2.0. Each of these Salesforce APIs
    structures data differently. If Amazon AppFlow selects the API automatically, be aware that, for recurring flows,
    the data output might vary from one flo"""

    AUTOMATIC = "AUTOMATIC"
    BULKV2 = "BULKV2"
    REST_SYNC = "REST_SYNC"

    __str__ = str.__str__


DataTransferApiSalesforceDestinationPropertiesOrStr: TypeAlias = Annotated[
    DataTransferApiSalesforceDestinationProperties | str,
    open_enum_validator(DataTransferApiSalesforceDestinationProperties),
]
