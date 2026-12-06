from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.path_prefix_hierarchy import PathPrefixHierarchyOrStr
from .enums.prefix_format import PrefixFormatOrStr
from .enums.prefix_type import PrefixTypeOrStr


class PrefixConfig(SdkBaseModel):
    prefix_type: Optional[PrefixTypeOrStr] = Field(default=UNSET, alias="prefixType")
    """Determines the format of the prefix, and whether it applies to the file name, file path, or both."""

    prefix_format: Optional[PrefixFormatOrStr] = Field(default=UNSET, alias="prefixFormat")
    """Determines the level of granularity for the date and time that's included in the prefix."""

    path_prefix_hierarchy: Optional[list[PathPrefixHierarchyOrStr]] = Field(default=UNSET, alias="pathPrefixHierarchy")
    """Specifies whether the destination file path includes either or both of the following elements: EXECUTION_ID The
    ID that Amazon AppFlow assigns to the flow run. SCHEMA_VERSION The version number of your data schema. Amazon
    AppFlow assigns this version number. The version number increases by one when you change any of the following
    settings in your flow configuration: Source-to-destination field mappings Field data types Partition keys"""


class PrefixConfigDict(TypedDict):
    prefix_type: NotRequired[PrefixTypeOrStr]
    prefix_format: NotRequired[PrefixFormatOrStr]
    path_prefix_hierarchy: NotRequired[list[PathPrefixHierarchyOrStr]]
