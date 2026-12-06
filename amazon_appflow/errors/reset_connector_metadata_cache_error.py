from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

ResetConnectorMetadataCacheErrorBody: TypeAlias = (
    ValidationException | ResourceNotFoundException | ConflictException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ResetConnectorMetadataCacheError:
    def map(self, status_code: int, content: bytes) -> ResetConnectorMetadataCacheErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


reset_connector_metadata_cache_error_mapper: Final[
    ErrorMapper[ResetConnectorMetadataCacheErrorBody]
] = _ResetConnectorMetadataCacheError()
