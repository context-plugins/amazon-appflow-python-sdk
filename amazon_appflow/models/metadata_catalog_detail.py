from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.catalog_type import CatalogTypeOrStr
from .registration_output import RegistrationOutput, RegistrationOutputDict


class MetadataCatalogDetail(SdkBaseModel):
    catalog_type: Optional[CatalogTypeOrStr] = Field(default=UNSET, alias="catalogType")
    """The type of metadata catalog that Amazon AppFlow used for the associated flow run. This parameter returns the
    following value: GLUE The metadata catalog is provided by the Glue Data Catalog. Glue includes the Glue Data Catalog
    as a component."""

    table_name: Optional[str] = Field(default=UNSET, alias="tableName")
    """The name of the table that stores the metadata for the associated flow run. The table stores metadata that
    represents the data that the flow transferred. Amazon AppFlow stores the table in the metadata catalog."""

    table_registration_output: Optional[RegistrationOutput] = Field(default=UNSET, alias="tableRegistrationOutput")
    partition_registration_output: Optional[RegistrationOutput] = Field(
        default=UNSET, alias="partitionRegistrationOutput"
    )


class MetadataCatalogDetailDict(TypedDict):
    catalog_type: NotRequired[CatalogTypeOrStr]
    table_name: NotRequired[str]
    table_registration_output: NotRequired[RegistrationOutputDict]
    partition_registration_output: NotRequired[RegistrationOutputDict]
