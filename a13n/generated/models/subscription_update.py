from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.lifecycle_kind import LifecycleKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.subscription_filter import SubscriptionFilter


T = TypeVar("T", bound="SubscriptionUpdate")


@_attrs_define(repr=False)
class SubscriptionUpdate:
    """Secret replacement applies only to newly queued deliveries.

    Attributes:
        enabled (bool | Omit):
        filter_ (SubscriptionFilter | Omit): Absent fields match every event; a specified identity must exist and
            match.
        kinds (list[LifecycleKind] | Omit):
        name (str | Omit):
        signing_secret (str | Omit):
        url (str | Omit):
    """

    enabled: bool | Omit = OMIT
    filter_: SubscriptionFilter | Omit = OMIT
    kinds: list[LifecycleKind] | Omit = OMIT
    name: str | Omit = OMIT
    signing_secret: str | Omit = OMIT
    url: str | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        filter_: dict[str, Any] | Omit = OMIT
        if not isinstance(self.filter_, Omit):
            filter_ = self.filter_.to_dict()

        kinds: list[str] | Omit = OMIT
        if not isinstance(self.kinds, Omit):
            kinds = []
            for kinds_item_data in self.kinds:
                kinds_item = kinds_item_data.value
                kinds.append(kinds_item)

        name = self.name

        signing_secret = self.signing_secret

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if filter_ is not OMIT:
            field_dict["filter"] = filter_
        if kinds is not OMIT:
            field_dict["kinds"] = kinds
        if name is not OMIT:
            field_dict["name"] = name
        if signing_secret is not OMIT:
            field_dict["signing_secret"] = signing_secret
        if url is not OMIT:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.subscription_filter import SubscriptionFilter

        d = dict(src_dict)
        enabled = d.pop("enabled", OMIT)

        _filter_ = d.pop("filter", OMIT)
        filter_: SubscriptionFilter | Omit
        if isinstance(_filter_, Omit):
            filter_ = OMIT
        else:
            filter_ = SubscriptionFilter.from_dict(_filter_)

        _kinds = d.pop("kinds", OMIT)
        kinds: list[LifecycleKind] | Omit = OMIT
        if _kinds is not OMIT:
            kinds = []
            for kinds_item_data in _kinds:
                kinds_item = LifecycleKind(kinds_item_data)

                kinds.append(kinds_item)

        name = d.pop("name", OMIT)

        signing_secret = d.pop("signing_secret", OMIT)

        url = d.pop("url", OMIT)

        subscription_update = cls(
            enabled=enabled,
            filter_=filter_,
            kinds=kinds,
            name=name,
            signing_secret=signing_secret,
            url=url,
        )

        return subscription_update
