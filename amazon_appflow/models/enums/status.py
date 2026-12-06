from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Specifies the private connection provisioning status."""

    FAILED = "FAILED"
    PENDING = "PENDING"
    CREATED = "CREATED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
