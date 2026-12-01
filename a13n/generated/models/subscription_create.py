from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.lifecycle_kind import LifecycleKind
from ..types import OMIT, Omit

if TYPE_CHECKING:
    from ..models.subscription_filter import SubscriptionFilter


T = TypeVar("T", bound="SubscriptionCreate")


@_attrs_define(repr=False)
class SubscriptionCreate:
    """The supplied or generated signing secret is returned only at creation.

    Attributes:
        kinds (list[LifecycleKind]):
        name (str):
        url (str):
        enabled (bool | Omit):
        filter_ (SubscriptionFilter | Omit): Absent fields match every event; a specified identity must exist and
            match.
        signing_secret (None | str | Omit):
    """

    kinds: list[LifecycleKind]
    name: str
    url: str
    enabled: bool | Omit = OMIT
    filter_: SubscriptionFilter | Omit = OMIT
    signing_secret: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        kinds = []
        for kinds_item_data in self.kinds:
            kinds_item = kinds_item_data.value
            kinds.append(kinds_item)

        name = self.name

        url = self.url

        enabled = self.enabled

        filter_: dict[str, Any] | Omit = OMIT
        if not isinstance(self.filter_, Omit):
            filter_ = self.filter_.to_dict()

        signing_secret: str | Omit | None
        if isinstance(self.signing_secret, Omit):
            signing_secret = OMIT
        else:
            signing_secret = self.signing_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kinds": kinds,
                "name": name,
                "url": url,
            }
        )
        if enabled is not OMIT:
            field_dict["enabled"] = enabled
        if filter_ is not OMIT:
            field_dict["filter"] = filter_
        if signing_secret is not OMIT:
            field_dict["signing_secret"] = signing_secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.subscription_filter import SubscriptionFilter

        d = dict(src_dict)
        kinds = []
        _kinds = d.pop("kinds")
        for kinds_item_data in _kinds:
            kinds_item = LifecycleKind(kinds_item_data)

            kinds.append(kinds_item)

        name = d.pop("name")

        url = d.pop("url")

        enabled = d.pop("enabled", OMIT)

        _filter_ = d.pop("filter", OMIT)
        filter_: SubscriptionFilter | Omit
        if isinstance(_filter_, Omit):
            filter_ = OMIT
        else:
            filter_ = SubscriptionFilter.from_dict(_filter_)

        def _parse_signing_secret(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        signing_secret = _parse_signing_secret(d.pop("signing_secret", OMIT))

        subscription_create = cls(
            kinds=kinds,
            name=name,
            url=url,
            enabled=enabled,
            filter_=filter_,
            signing_secret=signing_secret,
        )

        return subscription_create
