from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="SourceUniversityCreateRequest")


@_attrs_define
class SourceUniversityCreateRequest:
    """
    Attributes:
        authform (File | Unset): University authorization document.
        name (Any | Unset):
        admin_id (str | Unset): ID of the university administrator.
        acceptauth (str | Unset): Whether the submitter accepts the authorization terms.
        description (Any | Unset):
        faculty_name (Any | Unset):
        faculty_email (Any | Unset):
        url (Any | Unset):
        discord (Any | Unset):
        twitter (Any | Unset):
        facebook (Any | Unset):
        logo (File | Unset): University logo file.
        country (Any | Unset):
    """

    authform: File | Unset = UNSET
    name: Any | Unset = UNSET
    admin_id: str | Unset = UNSET
    acceptauth: str | Unset = UNSET
    description: Any | Unset = UNSET
    faculty_name: Any | Unset = UNSET
    faculty_email: Any | Unset = UNSET
    url: Any | Unset = UNSET
    discord: Any | Unset = UNSET
    twitter: Any | Unset = UNSET
    facebook: Any | Unset = UNSET
    logo: File | Unset = UNSET
    country: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authform: FileTypes | Unset = UNSET
        if not isinstance(self.authform, Unset):
            authform = self.authform.to_tuple()

        name = self.name

        admin_id = self.admin_id

        acceptauth = self.acceptauth

        description = self.description

        faculty_name = self.faculty_name

        faculty_email = self.faculty_email

        url = self.url

        discord = self.discord

        twitter = self.twitter

        facebook = self.facebook

        logo: FileTypes | Unset = UNSET
        if not isinstance(self.logo, Unset):
            logo = self.logo.to_tuple()

        country = self.country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if authform is not UNSET:
            field_dict["authform"] = authform
        if name is not UNSET:
            field_dict["name"] = name
        if admin_id is not UNSET:
            field_dict["admin_id"] = admin_id
        if acceptauth is not UNSET:
            field_dict["acceptauth"] = acceptauth
        if description is not UNSET:
            field_dict["description"] = description
        if faculty_name is not UNSET:
            field_dict["faculty_name"] = faculty_name
        if faculty_email is not UNSET:
            field_dict["faculty_email"] = faculty_email
        if url is not UNSET:
            field_dict["url"] = url
        if discord is not UNSET:
            field_dict["discord"] = discord
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if logo is not UNSET:
            field_dict["logo"] = logo
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.authform, Unset):
            files.append(("authform", self.authform.to_tuple()))

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.admin_id, Unset):
            files.append(
                ("admin_id", (None, str(self.admin_id).encode(), "text/plain"))
            )

        if not isinstance(self.acceptauth, Unset):
            files.append(
                ("acceptauth", (None, str(self.acceptauth).encode(), "text/plain"))
            )

        if not isinstance(self.description, Unset):
            files.append(
                ("description", (None, str(self.description).encode(), "text/plain"))
            )

        if not isinstance(self.faculty_name, Unset):
            files.append(
                ("faculty_name", (None, str(self.faculty_name).encode(), "text/plain"))
            )

        if not isinstance(self.faculty_email, Unset):
            files.append(
                (
                    "faculty_email",
                    (None, str(self.faculty_email).encode(), "text/plain"),
                )
            )

        if not isinstance(self.url, Unset):
            files.append(("url", (None, str(self.url).encode(), "text/plain")))

        if not isinstance(self.discord, Unset):
            files.append(("discord", (None, str(self.discord).encode(), "text/plain")))

        if not isinstance(self.twitter, Unset):
            files.append(("twitter", (None, str(self.twitter).encode(), "text/plain")))

        if not isinstance(self.facebook, Unset):
            files.append(
                ("facebook", (None, str(self.facebook).encode(), "text/plain"))
            )

        if not isinstance(self.logo, Unset):
            files.append(("logo", self.logo.to_tuple()))

        if not isinstance(self.country, Unset):
            files.append(("country", (None, str(self.country).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _authform = d.pop("authform", UNSET)
        authform: File | Unset
        if isinstance(_authform, Unset):
            authform = UNSET
        else:
            authform = File(payload=BytesIO(_authform))

        name = d.pop("name", UNSET)

        admin_id = d.pop("admin_id", UNSET)

        acceptauth = d.pop("acceptauth", UNSET)

        description = d.pop("description", UNSET)

        faculty_name = d.pop("faculty_name", UNSET)

        faculty_email = d.pop("faculty_email", UNSET)

        url = d.pop("url", UNSET)

        discord = d.pop("discord", UNSET)

        twitter = d.pop("twitter", UNSET)

        facebook = d.pop("facebook", UNSET)

        _logo = d.pop("logo", UNSET)
        logo: File | Unset
        if isinstance(_logo, Unset):
            logo = UNSET
        else:
            logo = File(payload=BytesIO(_logo))

        country = d.pop("country", UNSET)

        source_university_create_request = cls(
            authform=authform,
            name=name,
            admin_id=admin_id,
            acceptauth=acceptauth,
            description=description,
            faculty_name=faculty_name,
            faculty_email=faculty_email,
            url=url,
            discord=discord,
            twitter=twitter,
            facebook=facebook,
            logo=logo,
            country=country,
        )

        source_university_create_request.additional_properties = d
        return source_university_create_request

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
