from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_connector_provisioning_config import (
    LambdaConnectorProvisioningConfig,
    LambdaConnectorProvisioningConfigDict,
)


class ConnectorProvisioningConfig(SdkBaseModel):
    lambda_: Optional[LambdaConnectorProvisioningConfig] = Field(default=UNSET, alias="lambda")


class ConnectorProvisioningConfigDict(TypedDict):
    lambda_: NotRequired[LambdaConnectorProvisioningConfigDict]
