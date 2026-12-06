from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Pardot(str, Enum):
    """The operation to be performed on the provided Salesforce Pardot source fields."""

    PROJECTION = "PROJECTION"
    EQUAL_TO = "EQUAL_TO"
    NO_OP = "NO_OP"
    ADDITION = "ADDITION"
    MULTIPLICATION = "MULTIPLICATION"
    DIVISION = "DIVISION"
    SUBTRACTION = "SUBTRACTION"
    MASK_ALL = "MASK_ALL"
    MASK_FIRST_N = "MASK_FIRST_N"
    MASK_LAST_N = "MASK_LAST_N"
    VALIDATE_NON_NULL = "VALIDATE_NON_NULL"
    VALIDATE_NON_ZERO = "VALIDATE_NON_ZERO"
    VALIDATE_NON_NEGATIVE = "VALIDATE_NON_NEGATIVE"
    VALIDATE_NUMERIC = "VALIDATE_NUMERIC"

    __str__ = str.__str__


PardotOrStr: TypeAlias = Annotated[Pardot | str, open_enum_validator(Pardot)]
