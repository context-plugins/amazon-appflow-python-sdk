from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_type_details import FieldTypeDetails, FieldTypeDetailsDict


class SupportedFieldTypeDetails(SdkBaseModel):
    v1: FieldTypeDetails


class SupportedFieldTypeDetailsDict(TypedDict):
    v1: FieldTypeDetailsDict
