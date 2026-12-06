from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorServerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ConnectorServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
