from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        enabled (bool | None | Omit):
        filter_ (None | SubscriptionFilter | Omit):
        kinds (list[LifecycleKind] | None | Omit):
        name (None | str | Omit):
        signing_secret (None | str | Omit):
        url (None | str | Omit):
    """

    enabled: bool | Omit | None = OMIT
    filter_: SubscriptionFilter | Omit | None = OMIT
    kinds: list[LifecycleKind] | Omit | None = OMIT
    name: str | Omit | None = OMIT
    signing_secret: str | Omit | None = OMIT
    url: str | Omit | None = OMIT

    def to_dict(self) -> dict[str, Any]:
        from ..models.subscription_filter import SubscriptionFilter

        enabled: bool | Omit | None
        if isinstance(self.enabled, Omit):
            enabled = OMIT
        else:
            enabled = self.enabled

        filter_: dict[str, Any] | Omit | None
        if isinstance(self.filter_, Omit):
            filter_ = OMIT
        elif isinstance(self.filter_, SubscriptionFilter):
            filter_ = self.filter_.to_dict()
        else:
            filter_ = self.filter_

        kinds: list[str] | Omit | None
        if isinstance(self.kinds, Omit):
            kinds = OMIT
        elif isinstance(self.kinds, list):
            kinds = []
            for kinds_type_0_item_data in self.kinds:
                kinds_type_0_item = kinds_type_0_item_data.value
                kinds.append(kinds_type_0_item)

        else:
            kinds = self.kinds

        name: str | Omit | None
        if isinstance(self.name, Omit):
            name = OMIT
        else:
            name = self.name

        signing_secret: str | Omit | None
        if isinstance(self.signing_secret, Omit):
            signing_secret = OMIT
        else:
            signing_secret = self.signing_secret

        url: str | Omit | None
        if isinstance(self.url, Omit):
            url = OMIT
        else:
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

        def _parse_enabled(data: object) -> bool | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(bool | Omit | None, data)

        enabled = _parse_enabled(d.pop("enabled", OMIT))

        def _parse_filter_(data: object) -> SubscriptionFilter | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filter_type_0 = SubscriptionFilter.from_dict(data)

                return filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SubscriptionFilter | Omit | None, data)

        filter_ = _parse_filter_(d.pop("filter", OMIT))

        def _parse_kinds(data: object) -> list[LifecycleKind] | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kinds_type_0 = []
                _kinds_type_0 = data
                for kinds_type_0_item_data in _kinds_type_0:
                    kinds_type_0_item = LifecycleKind(kinds_type_0_item_data)

                    kinds_type_0.append(kinds_type_0_item)

                return kinds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LifecycleKind] | Omit | None, data)

        kinds = _parse_kinds(d.pop("kinds", OMIT))

        def _parse_name(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        name = _parse_name(d.pop("name", OMIT))

        def _parse_signing_secret(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        signing_secret = _parse_signing_secret(d.pop("signing_secret", OMIT))

        def _parse_url(data: object) -> str | Omit | None:
            if data is None:
                return data
            if isinstance(data, Omit):
                return data
            return cast(str | Omit | None, data)

        url = _parse_url(d.pop("url", OMIT))

        subscription_update = cls(
            enabled=enabled,
            filter_=filter_,
            kinds=kinds,
            name=name,
            signing_secret=signing_secret,
            url=url,
        )

        return subscription_update
