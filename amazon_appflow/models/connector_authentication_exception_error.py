from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorAuthenticationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ConnectorAuthenticationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
