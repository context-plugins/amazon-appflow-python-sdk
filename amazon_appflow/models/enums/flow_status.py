from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowStatus(str, Enum):
    """Indicates the current status of the flow."""

    ACTIVE = "Active"
    DEPRECATED = "Deprecated"
    DELETED = "Deleted"
    DRAFT = "Draft"
    ERRORED = "Errored"
    SUSPENDED = "Suspended"

    __str__ = str.__str__


FlowStatusOrStr: TypeAlias = Annotated[FlowStatus | str, open_enum_validator(FlowStatus)]
