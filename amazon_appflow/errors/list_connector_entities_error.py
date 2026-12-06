from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connector_authentication_exception import ConnectorAuthenticationException
from ..models.connector_server_exception import ConnectorServerException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException

ListConnectorEntitiesErrorBody: TypeAlias = (
    ConnectorServerException
    | ConnectorAuthenticationException
    | ResourceNotFoundException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListConnectorEntitiesError:
    def map(self, status_code: int, content: bytes) -> ListConnectorEntitiesErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectorServerException](content)
            case 401:
                return decode_json[ConnectorAuthenticationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_connector_entities_error_mapper: Final[ErrorMapper[ListConnectorEntitiesErrorBody]] = _ListConnectorEntitiesError()
