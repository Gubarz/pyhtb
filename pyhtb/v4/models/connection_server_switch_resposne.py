from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.server_connection_type_0 import ServerConnectionType0


T = TypeVar("T", bound="ConnectionServerSwitchResposne")


@_attrs_define
class ConnectionServerSwitchResposne:
    """Schema definition for Connection Server Switch Response

    Attributes:
        data (None | ServerConnectionType0 | Unset): Schema definition for Assigned Server
        message (str | Unset):  Example: VPN server switched.
        status (bool | Unset):  Example: True.
    """

    data: None | ServerConnectionType0 | Unset = UNSET
    message: str | Unset = UNSET
    status: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.server_connection_type_0 import ServerConnectionType0

        data: dict[str, Any] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, ServerConnectionType0):
            data = self.data.to_dict()
        else:
            data = self.data

        message = self.message

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.server_connection_type_0 import ServerConnectionType0

        d = dict(src_dict)

        def _parse_data(data: object) -> None | ServerConnectionType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_server_connection_type_0 = (
                    ServerConnectionType0.from_dict(data)
                )

                return componentsschemas_server_connection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServerConnectionType0 | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        message = d.pop("message", UNSET)

        status = d.pop("status", UNSET)

        connection_server_switch_resposne = cls(
            data=data,
            message=message,
            status=status,
        )

        connection_server_switch_resposne.additional_properties = d
        return connection_server_switch_resposne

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
