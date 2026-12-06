from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SapoDataParallelismConfig(SdkBaseModel):
    max_parallelism: int = Field(alias="maxParallelism")
    """The maximum number of processes that Amazon AppFlow runs at the same time when it retrieves your data from your
    SAP application."""


class SapoDataParallelismConfigDict(TypedDict):
    max_parallelism: int
