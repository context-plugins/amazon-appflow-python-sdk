from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PathPrefixHierarchy(str, Enum):
    EXECUTION_ID = "EXECUTION_ID"
    SCHEMA_VERSION = "SCHEMA_VERSION"

    __str__ = str.__str__


PathPrefixHierarchyOrStr: TypeAlias = Annotated[PathPrefixHierarchy | str, open_enum_validator(PathPrefixHierarchy)]
