from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionModeCreateConnectorProfileRequest(str, Enum):
    """Indicates the connection mode and specifies whether it is public or private. Private flows use Amazon Web
    Services PrivateLink to route data over Amazon Web Services infrastructure without exposing it to the public
    internet."""

    PUBLIC = "Public"
    PRIVATE = "Private"

    __str__ = str.__str__


ConnectionModeCreateConnectorProfileRequestOrStr: TypeAlias = Annotated[
    ConnectionModeCreateConnectorProfileRequest | str, open_enum_validator(ConnectionModeCreateConnectorProfileRequest)
]
