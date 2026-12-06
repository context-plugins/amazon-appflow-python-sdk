from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GoogleAnalytics(str, Enum):
    """The operation to be performed on the provided Google Analytics source fields."""

    PROJECTION = "PROJECTION"
    BETWEEN = "BETWEEN"

    __str__ = str.__str__


GoogleAnalyticsOrStr: TypeAlias = Annotated[GoogleAnalytics | str, open_enum_validator(GoogleAnalytics)]
