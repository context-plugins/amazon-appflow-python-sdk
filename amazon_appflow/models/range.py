from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Range(SdkBaseModel):
    maximum: Optional[float] = UNSET
    """Maximum value supported by the field."""

    minimum: Optional[float] = UNSET
    """Minimum value supported by the field."""


class RangeDict(TypedDict):
    maximum: NotRequired[float]
    minimum: NotRequired[float]
