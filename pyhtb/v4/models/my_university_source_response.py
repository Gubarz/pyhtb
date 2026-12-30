from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.my_university_source_response_data_type_1 import (
        MyUniversitySourceResponseDataType1,
    )


T = TypeVar("T", bound="MyUniversitySourceResponse")


@_attrs_define
class MyUniversitySourceResponse:
    """My university.

    Attributes:
        data (list[Any] | MyUniversitySourceResponseDataType1 | Unset):
        message (str | Unset):
        section (str | Unset):
    """

    data: list[Any] | MyUniversitySourceResponseDataType1 | Unset = UNSET
    message: str | Unset = UNSET
    section: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] | list[Any] | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, list):
            data = self.data

        else:
            data = self.data.to_dict()

        message = self.message

        section = self.section

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if message is not UNSET:
            field_dict["message"] = message
        if section is not UNSET:
            field_dict["section"] = section

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.my_university_source_response_data_type_1 import (
            MyUniversitySourceResponseDataType1,
        )

        d = dict(src_dict)

        def _parse_data(
            data: object,
        ) -> list[Any] | MyUniversitySourceResponseDataType1 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = cast(list[Any], data)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            data_type_1 = MyUniversitySourceResponseDataType1.from_dict(data)

            return data_type_1

        data = _parse_data(d.pop("data", UNSET))

        message = d.pop("message", UNSET)

        section = d.pop("section", UNSET)

        my_university_source_response = cls(
            data=data,
            message=message,
            section=section,
        )

        my_university_source_response.additional_properties = d
        return my_university_source_response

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
