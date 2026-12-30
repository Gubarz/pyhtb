from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineSubmission")


@_attrs_define
class MachineSubmission:
    """
    Attributes:
        name (str | Unset): Machine submission name.
        difficulty (str | Unset): Selected difficulty name.
        hypervisor (str | Unset): Selected hypervisor name.
        os (str | Unset): Selected operating-system name.
        avatar_design (str | Unset): Avatar design details.
        user (str | Unset): User account name for the submitted machine.
        user_password (str | Unset): Password for the submitted machine user account.
        user_hash (str | Unset): Hash for the submitted machine user account.
        admin (str | Unset): Administrative account name for the submitted machine.
        admin_password (str | Unset): Password for the submitted machine administrative account.
        admin_hash (str | Unset): Hash for the submitted machine administrative account.
        download_link (str | Unset): Download URL for the submitted machine.
        writeup_link (str | Unset): URL for the accompanying writeup.
        cocreators (list[float] | Unset): IDs of the machine’s co-creators.
        accept_terms (bool | Unset): Whether the submitter accepts the submission terms.
    """

    name: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    hypervisor: str | Unset = UNSET
    os: str | Unset = UNSET
    avatar_design: str | Unset = UNSET
    user: str | Unset = UNSET
    user_password: str | Unset = UNSET
    user_hash: str | Unset = UNSET
    admin: str | Unset = UNSET
    admin_password: str | Unset = UNSET
    admin_hash: str | Unset = UNSET
    download_link: str | Unset = UNSET
    writeup_link: str | Unset = UNSET
    cocreators: list[float] | Unset = UNSET
    accept_terms: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        difficulty = self.difficulty

        hypervisor = self.hypervisor

        os = self.os

        avatar_design = self.avatar_design

        user = self.user

        user_password = self.user_password

        user_hash = self.user_hash

        admin = self.admin

        admin_password = self.admin_password

        admin_hash = self.admin_hash

        download_link = self.download_link

        writeup_link = self.writeup_link

        cocreators: list[float] | Unset = UNSET
        if not isinstance(self.cocreators, Unset):
            cocreators = self.cocreators

        accept_terms = self.accept_terms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if hypervisor is not UNSET:
            field_dict["hypervisor"] = hypervisor
        if os is not UNSET:
            field_dict["os"] = os
        if avatar_design is not UNSET:
            field_dict["avatar_design"] = avatar_design
        if user is not UNSET:
            field_dict["user"] = user
        if user_password is not UNSET:
            field_dict["user_password"] = user_password
        if user_hash is not UNSET:
            field_dict["user_hash"] = user_hash
        if admin is not UNSET:
            field_dict["admin"] = admin
        if admin_password is not UNSET:
            field_dict["admin_password"] = admin_password
        if admin_hash is not UNSET:
            field_dict["admin_hash"] = admin_hash
        if download_link is not UNSET:
            field_dict["download_link"] = download_link
        if writeup_link is not UNSET:
            field_dict["writeup_link"] = writeup_link
        if cocreators is not UNSET:
            field_dict["cocreators"] = cocreators
        if accept_terms is not UNSET:
            field_dict["accept_terms"] = accept_terms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        hypervisor = d.pop("hypervisor", UNSET)

        os = d.pop("os", UNSET)

        avatar_design = d.pop("avatar_design", UNSET)

        user = d.pop("user", UNSET)

        user_password = d.pop("user_password", UNSET)

        user_hash = d.pop("user_hash", UNSET)

        admin = d.pop("admin", UNSET)

        admin_password = d.pop("admin_password", UNSET)

        admin_hash = d.pop("admin_hash", UNSET)

        download_link = d.pop("download_link", UNSET)

        writeup_link = d.pop("writeup_link", UNSET)

        cocreators = cast(list[float], d.pop("cocreators", UNSET))

        accept_terms = d.pop("accept_terms", UNSET)

        machine_submission = cls(
            name=name,
            difficulty=difficulty,
            hypervisor=hypervisor,
            os=os,
            avatar_design=avatar_design,
            user=user,
            user_password=user_password,
            user_hash=user_hash,
            admin=admin,
            admin_password=admin_password,
            admin_hash=admin_hash,
            download_link=download_link,
            writeup_link=writeup_link,
            cocreators=cocreators,
            accept_terms=accept_terms,
        )

        machine_submission.additional_properties = d
        return machine_submission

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
