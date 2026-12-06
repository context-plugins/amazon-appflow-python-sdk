from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorAuthenticationException(SdkBaseModel):
    message: Optional[str] = UNSET


class ConnectorAuthenticationExceptionDict(TypedDict):
    message: NotRequired[str]
