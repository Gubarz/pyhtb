from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PwnboxVPNSelection")


@_attrs_define
class PwnboxVPNSelection:
    """VPN connection settings for Pwnbox.

    Attributes:
        vpn_server_id (Any | Unset): VPN server ID.
        kill_other_pwnbox_connections (bool | Unset): Whether to replace other Pwnbox VPN connections.
    """

    vpn_server_id: Any | Unset = UNSET
    kill_other_pwnbox_connections: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vpn_server_id = self.vpn_server_id

        kill_other_pwnbox_connections = self.kill_other_pwnbox_connections

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vpn_server_id is not UNSET:
            field_dict["vpn_server_id"] = vpn_server_id
        if kill_other_pwnbox_connections is not UNSET:
            field_dict["kill_other_pwnbox_connections"] = kill_other_pwnbox_connections

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vpn_server_id = d.pop("vpn_server_id", UNSET)

        kill_other_pwnbox_connections = d.pop("kill_other_pwnbox_connections", UNSET)

        pwnbox_vpn_selection = cls(
            vpn_server_id=vpn_server_id,
            kill_other_pwnbox_connections=kill_other_pwnbox_connections,
        )

        pwnbox_vpn_selection.additional_properties = d
        return pwnbox_vpn_selection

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
