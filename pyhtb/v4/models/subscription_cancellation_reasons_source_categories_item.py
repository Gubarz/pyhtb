from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_cancellation_reasons_source_categories_item_children_item import (
        SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem,
    )


T = TypeVar("T", bound="SubscriptionCancellationReasonsSourceCategoriesItem")


@_attrs_define
class SubscriptionCancellationReasonsSourceCategoriesItem:
    """A cancellation reason category and its options.

    Attributes:
        freetext (bool | Unset):
        id (int | Unset):
        name (str | Unset):
        children (list[SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem] | Unset):
    """

    freetext: bool | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    children: (
        list[SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        freetext = self.freetext

        id = self.id

        name = self.name

        children: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = []
            for children_item_data in self.children:
                children_item = children_item_data.to_dict()
                children.append(children_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if freetext is not UNSET:
            field_dict["freetext"] = freetext
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_cancellation_reasons_source_categories_item_children_item import (
            SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem,
        )

        d = dict(src_dict)
        freetext = d.pop("freetext", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _children = d.pop("children", UNSET)
        children: (
            list[SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem]
            | Unset
        ) = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = SubscriptionCancellationReasonsSourceCategoriesItemChildrenItem.from_dict(
                    children_item_data
                )

                children.append(children_item)

        subscription_cancellation_reasons_source_categories_item = cls(
            freetext=freetext,
            id=id,
            name=name,
            children=children,
        )

        subscription_cancellation_reasons_source_categories_item.additional_properties = d
        return subscription_cancellation_reasons_source_categories_item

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
