from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataTransferApiSalesforceMetadata(str, Enum):
    AUTOMATIC = "AUTOMATIC"
    BULKV2 = "BULKV2"
    REST_SYNC = "REST_SYNC"

    __str__ = str.__str__


DataTransferApiSalesforceMetadataOrStr: TypeAlias = Annotated[
    DataTransferApiSalesforceMetadata | str, open_enum_validator(DataTransferApiSalesforceMetadata)
]
