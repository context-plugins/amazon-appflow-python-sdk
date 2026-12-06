from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorServerException(SdkBaseModel):
    message: Optional[str] = UNSET


class ConnectorServerExceptionDict(TypedDict):
    message: NotRequired[str]
