from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnsupportedOperationException(SdkBaseModel):
    message: Optional[str] = UNSET


class UnsupportedOperationExceptionDict(TypedDict):
    message: NotRequired[str]
