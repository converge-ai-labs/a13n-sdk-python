from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import OMIT, Omit

T = TypeVar("T", bound="ImageInputPolicy")


@_attrs_define(repr=False)
class ImageInputPolicy:
    """Preparation limits for one model's image input, not native ModelSettings.

    Attributes:
        image_retention_ratio (float | Omit): Fraction of max_images retained at the first overflow; one evicts only
            the excess images.
        image_split_max_height (int | Omit):
        image_split_overlap (int | Omit):
        max_image_bytes (int | Omit): Maximum base64-encoded bytes per image; zero disables this byte limit.
        max_image_dimension (int | Omit): Maximum image axis; zero disables this limit.
        max_images (int | Omit): Maximum retained images; zero removes all image input.
        split_large_images (bool | Omit):
        support_gif (bool | Omit):
    """

    image_retention_ratio: float | Omit = OMIT
    image_split_max_height: int | Omit = OMIT
    image_split_overlap: int | Omit = OMIT
    max_image_bytes: int | Omit = OMIT
    max_image_dimension: int | Omit = OMIT
    max_images: int | Omit = OMIT
    split_large_images: bool | Omit = OMIT
    support_gif: bool | Omit = OMIT

    def to_dict(self) -> dict[str, Any]:
        image_retention_ratio = self.image_retention_ratio

        image_split_max_height = self.image_split_max_height

        image_split_overlap = self.image_split_overlap

        max_image_bytes = self.max_image_bytes

        max_image_dimension = self.max_image_dimension

        max_images = self.max_images

        split_large_images = self.split_large_images

        support_gif = self.support_gif

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if image_retention_ratio is not OMIT:
            field_dict["image_retention_ratio"] = image_retention_ratio
        if image_split_max_height is not OMIT:
            field_dict["image_split_max_height"] = image_split_max_height
        if image_split_overlap is not OMIT:
            field_dict["image_split_overlap"] = image_split_overlap
        if max_image_bytes is not OMIT:
            field_dict["max_image_bytes"] = max_image_bytes
        if max_image_dimension is not OMIT:
            field_dict["max_image_dimension"] = max_image_dimension
        if max_images is not OMIT:
            field_dict["max_images"] = max_images
        if split_large_images is not OMIT:
            field_dict["split_large_images"] = split_large_images
        if support_gif is not OMIT:
            field_dict["support_gif"] = support_gif

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        image_retention_ratio = d.pop("image_retention_ratio", OMIT)

        image_split_max_height = d.pop("image_split_max_height", OMIT)

        image_split_overlap = d.pop("image_split_overlap", OMIT)

        max_image_bytes = d.pop("max_image_bytes", OMIT)

        max_image_dimension = d.pop("max_image_dimension", OMIT)

        max_images = d.pop("max_images", OMIT)

        split_large_images = d.pop("split_large_images", OMIT)

        support_gif = d.pop("support_gif", OMIT)

        image_input_policy = cls(
            image_retention_ratio=image_retention_ratio,
            image_split_max_height=image_split_max_height,
            image_split_overlap=image_split_overlap,
            max_image_bytes=max_image_bytes,
            max_image_dimension=max_image_dimension,
            max_images=max_images,
            split_large_images=split_large_images,
            support_gif=support_gif,
        )

        return image_input_policy
