from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_data_catalog_config import GlueDataCatalogConfig, GlueDataCatalogConfigDict


class MetadataCatalogConfig(SdkBaseModel):
    glue_data_catalog: Optional[GlueDataCatalogConfig] = Field(default=UNSET, alias="glueDataCatalog")


class MetadataCatalogConfigDict(TypedDict):
    glue_data_catalog: NotRequired[GlueDataCatalogConfigDict]
