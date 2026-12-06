from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomerProfilesDestinationProperties(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The unique name of the Connect Customer Customer Profiles domain."""

    object_type_name: Optional[str] = Field(default=UNSET, alias="objectTypeName")
    """The object specified in the Connect Customer Customer Profiles flow destination."""


class CustomerProfilesDestinationPropertiesDict(TypedDict):
    domain_name: str
    object_type_name: NotRequired[str]
