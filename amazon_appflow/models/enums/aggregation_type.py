from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationType(str, Enum):
    """Specifies whether Amazon AppFlow aggregates the flow records into a single file, or leave them unaggregated."""

    NONE = "None"
    SINGLE_FILE = "SingleFile"

    __str__ = str.__str__


AggregationTypeOrStr: TypeAlias = Annotated[AggregationType | str, open_enum_validator(AggregationType)]
