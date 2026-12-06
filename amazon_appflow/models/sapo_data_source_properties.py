from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sapo_data_pagination_config import SapoDataPaginationConfig, SapoDataPaginationConfigDict
from .sapo_data_parallelism_config import SapoDataParallelismConfig, SapoDataParallelismConfigDict


class SapoDataSourceProperties(SdkBaseModel):
    object_path: Optional[str] = Field(default=UNSET, alias="objectPath")
    """The object path specified in the SAPOData flow source."""

    parallelism_config: Optional[SapoDataParallelismConfig] = Field(default=UNSET, alias="parallelismConfig")
    pagination_config: Optional[SapoDataPaginationConfig] = Field(default=UNSET, alias="paginationConfig")


class SapoDataSourcePropertiesDict(TypedDict):
    object_path: NotRequired[str]
    parallelism_config: NotRequired[SapoDataParallelismConfigDict]
    pagination_config: NotRequired[SapoDataPaginationConfigDict]
