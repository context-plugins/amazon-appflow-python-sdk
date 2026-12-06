from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureCause(str, Enum):
    """Specifies the private connection provisioning failure cause."""

    CONNECTOR_AUTHENTICATION = "CONNECTOR_AUTHENTICATION"
    CONNECTOR_SERVER = "CONNECTOR_SERVER"
    INTERNAL_SERVER = "INTERNAL_SERVER"
    ACCESS_DENIED = "ACCESS_DENIED"
    VALIDATION = "VALIDATION"

    __str__ = str.__str__


FailureCauseOrStr: TypeAlias = Annotated[FailureCause | str, open_enum_validator(FailureCause)]
