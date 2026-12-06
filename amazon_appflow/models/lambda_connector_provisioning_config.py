from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaConnectorProvisioningConfig(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """Lambda ARN of the connector being registered."""


class LambdaConnectorProvisioningConfigDict(TypedDict):
    lambda_arn: str
