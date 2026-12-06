from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteOperationTypeSalesforceDestinationProperties(str, Enum):
    """This specifies the type of write operation to be performed in Salesforce. When the value is UPSERT, then
    idFieldNames is required."""

    INSERT = "INSERT"
    UPSERT = "UPSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    __str__ = str.__str__


WriteOperationTypeSalesforceDestinationPropertiesOrStr: TypeAlias = Annotated[
    WriteOperationTypeSalesforceDestinationProperties | str,
    open_enum_validator(WriteOperationTypeSalesforceDestinationProperties),
]
