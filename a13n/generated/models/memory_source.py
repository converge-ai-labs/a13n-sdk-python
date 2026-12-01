from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.memory_source_kind import MemorySourceKind
from ..models.memory_source_status import MemorySourceStatus
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.file_source import FileSource
    from ..models.record_source import RecordSource


T = TypeVar("T", bound="MemorySource")


@_attrs_define(repr=False)
class MemorySource:
    """One automatic delivery in this Run; content remains in the memory or execution archive.

    Attributes:
        kind (MemorySourceKind):
        memory (str):
        status (MemorySourceStatus):
        cursor (None | str | Omit):
        files (list[FileSource] | Omit):
        memory_id (None | str | Omit):
        records (list[RecordSource] | Omit):
        sources_truncated (bool | Omit):
    """

    kind: MemorySourceKind
    memory: str
    status: MemorySourceStatus
    cursor: str | Omit | None = OMIT
    files: list[FileSource] | Omit = OMIT
    memory_id: str | Omit | None = OMIT
    records: list[RecordSource] | Omit = OMIT
    sources_truncated: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        memory = self.memory

        status = self.status.value

        cursor: str | Omit | None
        if isinstance(self.cursor, Omit):
            cursor = OMIT
        else:
            cursor = self.cursor

        files: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.files, Omit):
            files = []
            for files_item_data in self.files:
                files_item = files_item_data.to_dict()
                files.append(files_item)

        memory_id: str | Omit | None
        if isinstance(self.memory_id, Omit):
            memory_id = OMIT
        else:
            memory_id = self.memory_id

        records: list[dict[str, Any]] | Omit = OMIT
        if not isinstance(self.records, Omit):
            records = []
            for records_item_data in self.records:
                records_item = records_item_data.to_dict()
                records.append(records_item)

        sources_truncated = self.sources_truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "memory": memory,
                "status": status,
            }
        )
        if cursor is not OMIT:
            field_dict["cursor"] = cursor
        if files is not OMIT:
            field_dict["files"] = files
        if memory_id is not OMIT:
            field_dict["memory_id"] = memory_id
        if records is not OMIT:
            field_dict["records"] = records
        if sources_truncated is not OMIT:
            field_dict["sources_truncated"] = sources_truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_source import FileSource
        from ..models.record_source import RecordSource

        d = dict(src_dict)
        kind = MemorySourceKind(d.pop("kind"))

        memory = d.pop("memory")

        status = MemorySourceStatus(d.pop("status"))

        def _parse_cursor(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        cursor = _parse_cursor(d.pop("cursor", OMIT))

        _files = d.pop("files", OMIT)
        files: list[FileSource] | Omit = OMIT
        if _files is not OMIT:
            files = []
            for files_item_data in _files:
                files_item = FileSource.from_dict(files_item_data)

                files.append(files_item)

        def _parse_memory_id(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        memory_id = _parse_memory_id(d.pop("memory_id", OMIT))

        _records = d.pop("records", OMIT)
        records: list[RecordSource] | Omit = OMIT
        if _records is not OMIT:
            records = []
            for records_item_data in _records:
                records_item = RecordSource.from_dict(records_item_data)

                records.append(records_item)

        sources_truncated = d.pop("sources_truncated", OMIT)

        memory_source = cls(
            kind=kind,
            memory=memory,
            status=status,
            cursor=cursor,
            files=files,
            memory_id=memory_id,
            records=records,
            sources_truncated=sources_truncated,
        )

        return memory_source
