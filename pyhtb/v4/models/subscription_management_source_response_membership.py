from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_management_source_response_membership_annual_upgrade_type_0 import (
        SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0,
    )
    from ..models.subscription_management_source_response_membership_current_plan import (
        SubscriptionManagementSourceResponseMembershipCurrentPlan,
    )
    from ..models.subscription_management_source_response_membership_upgrades_item import (
        SubscriptionManagementSourceResponseMembershipUpgradesItem,
    )


T = TypeVar("T", bound="SubscriptionManagementSourceResponseMembership")


@_attrs_define
class SubscriptionManagementSourceResponseMembership:
    """
    Attributes:
        allowed_actions (list[str] | Unset):
        annual_upgrade (None | SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0 | Unset):
        created_at (Any | Unset):
        current_plan (SubscriptionManagementSourceResponseMembershipCurrentPlan | Unset):
        ends_at (Any | Unset):
        id (Any | Unset):
        interval (Any | Unset):
        paused_at (Any | Unset):
        renews_at (Any | Unset):
        resume_at (Any | Unset):
        state (None | str | Unset):
        upgrades (list[SubscriptionManagementSourceResponseMembershipUpgradesItem] | Unset):
    """

    allowed_actions: list[str] | Unset = UNSET
    annual_upgrade: (
        None | SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0 | Unset
    ) = UNSET
    created_at: Any | Unset = UNSET
    current_plan: SubscriptionManagementSourceResponseMembershipCurrentPlan | Unset = (
        UNSET
    )
    ends_at: Any | Unset = UNSET
    id: Any | Unset = UNSET
    interval: Any | Unset = UNSET
    paused_at: Any | Unset = UNSET
    renews_at: Any | Unset = UNSET
    resume_at: Any | Unset = UNSET
    state: None | str | Unset = UNSET
    upgrades: (
        list[SubscriptionManagementSourceResponseMembershipUpgradesItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.subscription_management_source_response_membership_annual_upgrade_type_0 import (
            SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0,
        )

        allowed_actions: list[str] | Unset = UNSET
        if not isinstance(self.allowed_actions, Unset):
            allowed_actions = self.allowed_actions

        annual_upgrade: dict[str, Any] | None | Unset
        if isinstance(self.annual_upgrade, Unset):
            annual_upgrade = UNSET
        elif isinstance(
            self.annual_upgrade,
            SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0,
        ):
            annual_upgrade = self.annual_upgrade.to_dict()
        else:
            annual_upgrade = self.annual_upgrade

        created_at = self.created_at

        current_plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_plan, Unset):
            current_plan = self.current_plan.to_dict()

        ends_at = self.ends_at

        id = self.id

        interval = self.interval

        paused_at = self.paused_at

        renews_at = self.renews_at

        resume_at = self.resume_at

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        upgrades: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.upgrades, Unset):
            upgrades = []
            for upgrades_item_data in self.upgrades:
                upgrades_item = upgrades_item_data.to_dict()
                upgrades.append(upgrades_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_actions is not UNSET:
            field_dict["allowedActions"] = allowed_actions
        if annual_upgrade is not UNSET:
            field_dict["annualUpgrade"] = annual_upgrade
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if current_plan is not UNSET:
            field_dict["currentPlan"] = current_plan
        if ends_at is not UNSET:
            field_dict["endsAt"] = ends_at
        if id is not UNSET:
            field_dict["id"] = id
        if interval is not UNSET:
            field_dict["interval"] = interval
        if paused_at is not UNSET:
            field_dict["pausedAt"] = paused_at
        if renews_at is not UNSET:
            field_dict["renewsAt"] = renews_at
        if resume_at is not UNSET:
            field_dict["resumeAt"] = resume_at
        if state is not UNSET:
            field_dict["state"] = state
        if upgrades is not UNSET:
            field_dict["upgrades"] = upgrades

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_management_source_response_membership_annual_upgrade_type_0 import (
            SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0,
        )
        from ..models.subscription_management_source_response_membership_current_plan import (
            SubscriptionManagementSourceResponseMembershipCurrentPlan,
        )
        from ..models.subscription_management_source_response_membership_upgrades_item import (
            SubscriptionManagementSourceResponseMembershipUpgradesItem,
        )

        d = dict(src_dict)
        allowed_actions = cast(list[str], d.pop("allowedActions", UNSET))

        def _parse_annual_upgrade(
            data: object,
        ) -> (
            None
            | SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                annual_upgrade_type_0 = SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0.from_dict(
                    data
                )

                return annual_upgrade_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SubscriptionManagementSourceResponseMembershipAnnualUpgradeType0
                | Unset,
                data,
            )

        annual_upgrade = _parse_annual_upgrade(d.pop("annualUpgrade", UNSET))

        created_at = d.pop("createdAt", UNSET)

        _current_plan = d.pop("currentPlan", UNSET)
        current_plan: SubscriptionManagementSourceResponseMembershipCurrentPlan | Unset
        if isinstance(_current_plan, Unset):
            current_plan = UNSET
        else:
            current_plan = (
                SubscriptionManagementSourceResponseMembershipCurrentPlan.from_dict(
                    _current_plan
                )
            )

        ends_at = d.pop("endsAt", UNSET)

        id = d.pop("id", UNSET)

        interval = d.pop("interval", UNSET)

        paused_at = d.pop("pausedAt", UNSET)

        renews_at = d.pop("renewsAt", UNSET)

        resume_at = d.pop("resumeAt", UNSET)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        _upgrades = d.pop("upgrades", UNSET)
        upgrades: (
            list[SubscriptionManagementSourceResponseMembershipUpgradesItem] | Unset
        ) = UNSET
        if _upgrades is not UNSET:
            upgrades = []
            for upgrades_item_data in _upgrades:
                upgrades_item = SubscriptionManagementSourceResponseMembershipUpgradesItem.from_dict(
                    upgrades_item_data
                )

                upgrades.append(upgrades_item)

        subscription_management_source_response_membership = cls(
            allowed_actions=allowed_actions,
            annual_upgrade=annual_upgrade,
            created_at=created_at,
            current_plan=current_plan,
            ends_at=ends_at,
            id=id,
            interval=interval,
            paused_at=paused_at,
            renews_at=renews_at,
            resume_at=resume_at,
            state=state,
            upgrades=upgrades,
        )

        subscription_management_source_response_membership.additional_properties = d
        return subscription_management_source_response_membership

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
