from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Indicates whether custom parameter is used with TokenUrl or AuthUrl."""

    TOKEN_URL = "TOKEN_URL"
    AUTH_URL = "AUTH_URL"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
