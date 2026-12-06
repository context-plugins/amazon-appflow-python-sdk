from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

DescribeConnectorsErrorBody: TypeAlias = ValidationException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeConnectorsError:
    def map(self, status_code: int, content: bytes) -> DescribeConnectorsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_connectors_error_mapper: Final[ErrorMapper[DescribeConnectorsErrorBody]] = _DescribeConnectorsError()
