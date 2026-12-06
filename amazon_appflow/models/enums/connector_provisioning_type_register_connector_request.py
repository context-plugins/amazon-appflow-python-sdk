from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorProvisioningTypeRegisterConnectorRequest(str, Enum):
    """The provisioning type of the connector. Currently the only supported value is LAMBDA."""

    LAMBDA = "LAMBDA"

    __str__ = str.__str__


ConnectorProvisioningTypeRegisterConnectorRequestOrStr: TypeAlias = Annotated[
    ConnectorProvisioningTypeRegisterConnectorRequest | str,
    open_enum_validator(ConnectorProvisioningTypeRegisterConnectorRequest),
]
