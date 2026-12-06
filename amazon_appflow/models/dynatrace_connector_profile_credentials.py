from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DynatraceConnectorProfileCredentials(SdkBaseModel):
    api_token: str = Field(alias="apiToken")
    """The API tokens used by Dynatrace API to authenticate various API calls."""


class DynatraceConnectorProfileCredentialsDict(TypedDict):
    api_token: str
