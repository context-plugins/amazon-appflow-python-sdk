from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionMode(str, Enum):
    """Indicates the connection mode and if it is public or private."""

    PUBLIC = "Public"
    PRIVATE = "Private"

    __str__ = str.__str__


ConnectionModeOrStr: TypeAlias = Annotated[ConnectionMode | str, open_enum_validator(ConnectionMode)]
