from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType(str, Enum):
    """Specifies the particular task implementation that Amazon AppFlow performs."""

    ARITHMETIC = "Arithmetic"
    FILTER = "Filter"
    MAP = "Map"
    MAP_ALL = "Map_all"
    MASK = "Mask"
    MERGE = "Merge"
    PASSTHROUGH = "Passthrough"
    TRUNCATE = "Truncate"
    VALIDATE = "Validate"
    PARTITION = "Partition"

    __str__ = str.__str__


TaskTypeOrStr: TypeAlias = Annotated[TaskType | str, open_enum_validator(TaskType)]
