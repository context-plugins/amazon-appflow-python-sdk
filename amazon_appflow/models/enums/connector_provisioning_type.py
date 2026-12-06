from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorProvisioningType(str, Enum):
    """The provisioning type used to register the connector."""

    LAMBDA = "LAMBDA"

    __str__ = str.__str__


ConnectorProvisioningTypeOrStr: TypeAlias = Annotated[
    ConnectorProvisioningType | str, open_enum_validator(ConnectorProvisioningType)
]
