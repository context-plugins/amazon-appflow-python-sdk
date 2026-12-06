from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException

DeleteConnectorProfileErrorBody: TypeAlias = (
    ResourceNotFoundException | ConflictException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteConnectorProfileError:
    def map(self, status_code: int, content: bytes) -> DeleteConnectorProfileErrorBody:
        match status_code:
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_connector_profile_error_mapper: Final[
    ErrorMapper[DeleteConnectorProfileErrorBody]
] = _DeleteConnectorProfileError()
