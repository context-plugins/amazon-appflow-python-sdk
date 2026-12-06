from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Oauth2GrantTypesSupported(str, Enum):
    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    JWT_BEARER = "JWT_BEARER"

    __str__ = str.__str__


Oauth2GrantTypesSupportedOrStr: TypeAlias = Annotated[
    Oauth2GrantTypesSupported | str, open_enum_validator(Oauth2GrantTypesSupported)
]
