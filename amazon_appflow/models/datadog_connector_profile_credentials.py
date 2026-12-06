from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatadogConnectorProfileCredentials(SdkBaseModel):
    api_key: str = Field(alias="apiKey")
    """A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API."""

    application_key: str = Field(alias="applicationKey")
    """Application keys, in conjunction with your API key, give you full access to Datadog’s programmatic API.
    Application keys are associated with the user account that created them. The application key is used to log all
    requests made to the API."""


class DatadogConnectorProfileCredentialsDict(TypedDict):
    api_key: str
    application_key: str
