from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CatalogType(str, Enum):
    """The type of metadata catalog that Amazon AppFlow used for the associated flow run. This parameter returns the
    following value: GLUE The metadata catalog is provided by the Glue Data Catalog. Glue includes the Glue Data Catalog
    as a component."""

    GLUE = "GLUE"

    __str__ = str.__str__


CatalogTypeOrStr: TypeAlias = Annotated[CatalogType | str, open_enum_validator(CatalogType)]
