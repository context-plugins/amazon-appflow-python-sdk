from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorProvisioningTypeConnectorDetail(str, Enum):
    """The provisioning type that the connector uses."""

    LAMBDA = "LAMBDA"

    __str__ = str.__str__


ConnectorProvisioningTypeConnectorDetailOrStr: TypeAlias = Annotated[
    ConnectorProvisioningTypeConnectorDetail | str, open_enum_validator(ConnectorProvisioningTypeConnectorDetail)
]
