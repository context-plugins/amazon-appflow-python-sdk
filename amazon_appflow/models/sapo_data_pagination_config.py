from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SapoDataPaginationConfig(SdkBaseModel):
    max_page_size: int = Field(alias="maxPageSize")
    """The maximum number of records that Amazon AppFlow receives in each page of the response from your SAP
    application. For transfers of OData records, the maximum page size is 3,000. For transfers of data that comes from
    an ODP provider, the maximum page size is 10,000."""


class SapoDataPaginationConfigDict(TypedDict):
    max_page_size: int
