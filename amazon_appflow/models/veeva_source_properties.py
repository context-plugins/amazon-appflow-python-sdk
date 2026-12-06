from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VeevaSourceProperties(SdkBaseModel):
    object_: str = Field(alias="object")
    """The object specified in the Veeva flow source."""

    document_type: Optional[str] = Field(default=UNSET, alias="documentType")
    """The document type specified in the Veeva document extract flow."""

    include_source_files: Optional[bool] = Field(default=UNSET, alias="includeSourceFiles")
    """Boolean value to include source files in Veeva document extract flow."""

    include_renditions: Optional[bool] = Field(default=UNSET, alias="includeRenditions")
    """Boolean value to include file renditions in Veeva document extract flow."""

    include_all_versions: Optional[bool] = Field(default=UNSET, alias="includeAllVersions")
    """Boolean value to include All Versions of files in Veeva document extract flow."""


class VeevaSourcePropertiesDict(TypedDict):
    object_: str
    document_type: NotRequired[str]
    include_source_files: NotRequired[bool]
    include_renditions: NotRequired[bool]
    include_all_versions: NotRequired[bool]
