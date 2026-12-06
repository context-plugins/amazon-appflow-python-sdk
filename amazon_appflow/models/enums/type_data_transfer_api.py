from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDataTransferApi(str, Enum):
    """You can specify one of the following types: AUTOMATIC The default. Optimizes a flow for datasets that fluctuate
    in size from small to large. For each flow run, Amazon AppFlow chooses to use the SYNC or ASYNC API type based on
    the amount of data that the run transfers. SYNC A synchronous API. This type of API optimizes a flow for small to
    medium-sized datasets. ASYNC An asynchronous API. This type of API optimizes a flow for large datasets."""

    SYNC = "SYNC"
    ASYNC = "ASYNC"
    AUTOMATIC = "AUTOMATIC"

    __str__ = str.__str__


TypeDataTransferApiOrStr: TypeAlias = Annotated[TypeDataTransferApi | str, open_enum_validator(TypeDataTransferApi)]
