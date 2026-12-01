"""Typed AG-UI citation payloads carried in open stream content fields."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class CitationAnchor(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)

    kind: Literal["content", "marker"]
    start: int
    end: int


class WebCitationSource(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)

    kind: Literal["web"] = "web"
    url: str = Field(repr=False)
    title: str | None = Field(default=None, repr=False)
    excerpts: tuple[str, ...] = Field(default=(), repr=False)


class DocumentCitationSource(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)

    kind: Literal["document"] = "document"
    document_id: str | None = Field(default=None, repr=False)
    title: str | None = Field(default=None, repr=False)
    excerpts: tuple[str, ...] = Field(default=(), repr=False)


class Citation(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)

    sources: tuple[Annotated[WebCitationSource | DocumentCitationSource, Field(discriminator="kind")], ...]
    anchor: CitationAnchor | None = None
