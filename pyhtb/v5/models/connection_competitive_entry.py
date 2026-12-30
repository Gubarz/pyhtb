from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.connection_competitive_entry_type import ConnectionCompetitiveEntryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_assigned_server_type_0 import ConnectionAssignedServerType0
    from ..models.connection_machine import ConnectionMachine


T = TypeVar("T", bound="ConnectionCompetitiveEntry")


@_attrs_define
class ConnectionCompetitiveEntry:
    """
    Attributes:
        type_ (ConnectionCompetitiveEntryType):
        available (bool):
        location_type_friendly (None | str | Unset):
        assigned_server (ConnectionAssignedServerType0 | None | Unset):
        machine (ConnectionMachine | Unset):
        available_at (datetime.datetime | Unset):
    """

    type_: ConnectionCompetitiveEntryType
    available: bool
    location_type_friendly: None | str | Unset = UNSET
    assigned_server: ConnectionAssignedServerType0 | None | Unset = UNSET
    machine: ConnectionMachine | Unset = UNSET
    available_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_assigned_server_type_0 import (
            ConnectionAssignedServerType0,
        )

        type_ = self.type_.value

        available = self.available

        location_type_friendly: None | str | Unset
        if isinstance(self.location_type_friendly, Unset):
            location_type_friendly = UNSET
        else:
            location_type_friendly = self.location_type_friendly

        assigned_server: dict[str, Any] | None | Unset
        if isinstance(self.assigned_server, Unset):
            assigned_server = UNSET
        elif isinstance(self.assigned_server, ConnectionAssignedServerType0):
            assigned_server = self.assigned_server.to_dict()
        else:
            assigned_server = self.assigned_server

        machine: dict[str, Any] | Unset = UNSET
        if not isinstance(self.machine, Unset):
            machine = self.machine.to_dict()

        available_at: str | Unset = UNSET
        if not isinstance(self.available_at, Unset):
            available_at = self.available_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "available": available,
            }
        )
        if location_type_friendly is not UNSET:
            field_dict["location_type_friendly"] = location_type_friendly
        if assigned_server is not UNSET:
            field_dict["assigned_server"] = assigned_server
        if machine is not UNSET:
            field_dict["machine"] = machine
        if available_at is not UNSET:
            field_dict["available_at"] = available_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_assigned_server_type_0 import (
            ConnectionAssignedServerType0,
        )
        from ..models.connection_machine import ConnectionMachine

        d = dict(src_dict)
        type_ = ConnectionCompetitiveEntryType(d.pop("type"))

        available = d.pop("available")

        def _parse_location_type_friendly(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_type_friendly = _parse_location_type_friendly(
            d.pop("location_type_friendly", UNSET)
        )

        def _parse_assigned_server(
            data: object,
        ) -> ConnectionAssignedServerType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_connection_assigned_server_type_0 = (
                    ConnectionAssignedServerType0.from_dict(data)
                )

                return componentsschemas_connection_assigned_server_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionAssignedServerType0 | None | Unset, data)

        assigned_server = _parse_assigned_server(d.pop("assigned_server", UNSET))

        _machine = d.pop("machine", UNSET)
        machine: ConnectionMachine | Unset
        if isinstance(_machine, Unset):
            machine = UNSET
        else:
            machine = ConnectionMachine.from_dict(_machine)

        _available_at = d.pop("available_at", UNSET)
        available_at: datetime.datetime | Unset
        if isinstance(_available_at, Unset):
            available_at = UNSET
        else:
            available_at = datetime.datetime.fromisoformat(_available_at)

        connection_competitive_entry = cls(
            type_=type_,
            available=available,
            location_type_friendly=location_type_friendly,
            assigned_server=assigned_server,
            machine=machine,
            available_at=available_at,
        )

        connection_competitive_entry.additional_properties = d
        return connection_competitive_entry

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
