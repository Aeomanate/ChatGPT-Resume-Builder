"""Validated semantic resume content model."""
from __future__ import annotations

import ipaddress
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

PARAGRAPH_STYLES = {
    "identity": {"identity"},
    "headline": {"headline"},
    "contacts": {"contacts"},
    "section_heading": {"section_heading", "section_heading_spaced", "section_heading_after"},
    "summary": {"summary"},
    "skill": {"skill"},
    "experience_heading": {"experience_heading", "experience_heading_spaced", "experience_heading_after"},
    "list_item": {"list_item", "list_item_end"},
    "education": {"education"},
}
RUN_FIELDS = {"text", "style", "link"}
INLINE_FIELDS = {"type"}
IDENTIFIER = re.compile(r"[A-Za-z0-9_.-]+")
BOOKMARK = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,39}")
DNS_LABEL = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")


def _valid_hostname(host: str, authority: str) -> bool:
    if authority.startswith("["):
        try:
            return isinstance(ipaddress.ip_address(host), ipaddress.IPv6Address)
        except ValueError:
            return False
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        pass
    hostname = host[:-1] if host.endswith(".") else host
    if not hostname or len(hostname) > 253:
        return False
    try:
        ascii_hostname = hostname.encode("idna").decode("ascii")
    except UnicodeError:
        return False
    return all(DNS_LABEL.fullmatch(label) for label in ascii_hostname.split("."))


@dataclass(frozen=True)
class ResumeParagraph:
    data: dict[str, Any]

    @property
    def id(self) -> str:
        return self.data["id"]


@dataclass
class ResumeDocument:
    paragraphs: list[ResumeParagraph]
    source_path: Path

    @classmethod
    def load(cls, path: Path, formatting: dict[str, Any]) -> "ResumeDocument":
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"Cannot load resume content from {path}: {error}") from error
        if not isinstance(raw, dict):
            raise ValueError("Resume content must be a JSON object")
        if set(raw) != {"schema_version", "paragraphs"}:
            raise ValueError("Resume content must contain only schema_version and paragraphs")
        if type(raw.get("schema_version")) is not int or raw["schema_version"] != 3:
            raise ValueError("Expected content schema version 3")
        paragraphs = raw.get("paragraphs")
        if not isinstance(paragraphs, list) or not paragraphs:
            raise ValueError("paragraphs must be a non-empty array")
        if any(not isinstance(item, dict) for item in paragraphs):
            raise ValueError("Every paragraph must be an object")
        model = cls([ResumeParagraph(item) for item in paragraphs], path)
        model.validate(formatting)
        return model

    @staticmethod
    def _validate_runs(items: Any, paragraph_id: str, field: str,
                       run_styles: dict[str, Any], *, text_only: bool = False) -> None:
        if not isinstance(items, list) or not items:
            raise ValueError(f"{paragraph_id}: {field} must be a non-empty array")
        for index, item in enumerate(items):
            where = f"{paragraph_id}.{field}[{index}]"
            if not isinstance(item, dict):
                raise ValueError(f"{where} must be an object")
            if "text" in item:
                unknown = set(item) - RUN_FIELDS
                if unknown:
                    raise ValueError(f"{where} has unsupported fields: {sorted(unknown)}")
                if not isinstance(item["text"], str) or not item["text"]:
                    raise ValueError(f"{where}.text must be a non-empty string")
                if field == "label" and any(char in item["text"] for char in "\n\r\t"):
                    raise ValueError(f"{where}.text must stay on one line")
                if any(not (char in "\t\n\r" or 0x20 <= ord(char) <= 0xD7FF
                            or 0xE000 <= ord(char) <= 0xFFFD
                            or 0x10000 <= ord(char) <= 0x10FFFF)
                       for char in item["text"]):
                    raise ValueError(f"{where}.text contains a character forbidden by XML 1.0")
                style = item.get("style")
                if not isinstance(style, str) or style not in run_styles:
                    raise ValueError(f"{where}: unknown or missing run style")
                if "link" in item:
                    target = item["link"]
                    if (not isinstance(target, str) or not target
                            or any(char.isspace() for char in target)
                            or re.search(r"%(?![0-9A-Fa-f]{2})", target)):
                        raise ValueError(f"{where}.link must be a valid URL")
                    try:
                        parsed = urlsplit(target)
                        port = parsed.port
                    except ValueError as error:
                        raise ValueError(f"{where}.link is malformed: {error}") from error
                    valid_web = (
                        parsed.scheme in ("http", "https")
                        and bool(parsed.hostname)
                        and _valid_hostname(parsed.hostname, parsed.netloc)
                        and parsed.username is None
                        and parsed.password is None
                        and (port is None or 1 <= port <= 65535)
                    )
                    valid_mail = (
                        parsed.scheme == "mailto"
                        and not parsed.netloc
                        and not parsed.fragment
                        and bool(re.fullmatch(r"[^@/?#]+@[^@/?#]+", parsed.path))
                    )
                    if not (valid_web or valid_mail):
                        raise ValueError(f"{where}.link must be a valid http, https, or mailto URL")
            elif not text_only and set(item) == INLINE_FIELDS and item["type"] in ("tab", "break"):
                continue
            else:
                raise ValueError(f"{where}: unsupported inline element")

    def validate(self, formatting: dict[str, Any]) -> None:
        paragraph_styles = formatting.get("paragraph_styles")
        run_styles = formatting.get("run_styles")
        if not isinstance(paragraph_styles, dict) or not isinstance(run_styles, dict):
            raise ValueError("Formatting styles must be validated before resume content")
        ids: set[str] = set()
        bookmarks: set[str] = set()
        for paragraph in self.paragraphs:
            data = paragraph.data
            paragraph_id = data.get("id")
            if not isinstance(paragraph_id, str) or not IDENTIFIER.fullmatch(paragraph_id):
                raise ValueError(f"Invalid paragraph id: {paragraph_id!r}")
            if paragraph_id in ids:
                raise ValueError(f"Duplicate paragraph id: {paragraph_id!r}")
            ids.add(paragraph_id)

            kind = data.get("kind")
            if not isinstance(kind, str) or kind not in PARAGRAPH_STYLES:
                raise ValueError(f"{paragraph_id}: unsupported paragraph kind {kind!r}")
            allowed_styles = PARAGRAPH_STYLES[kind]
            style = data.get("style")
            if not isinstance(style, str) or style not in allowed_styles or style not in paragraph_styles:
                raise ValueError(f"{paragraph_id}: style {style!r} is invalid for kind {kind!r}")

            expected_fields = {"id", "kind", "style"}
            optional_fields = {"bookmarks"}
            if kind == "skill":
                if "bookmarks" in data:
                    raise ValueError(f"{paragraph_id}: bookmarks are not supported on skill rows")
                expected_fields |= {"label", "value"}
                self._validate_runs(data.get("label"), paragraph_id, "label", run_styles, text_only=True)
                self._validate_runs(data.get("value"), paragraph_id, "value", run_styles, text_only=True)
            else:
                expected_fields.add("runs")
                self._validate_runs(data.get("runs"), paragraph_id, "runs", run_styles)
            if kind == "list_item":
                expected_fields.add("list")
                spec = data.get("list")
                if not isinstance(spec, dict) or set(spec) - {"group", "level"}:
                    raise ValueError(f"{paragraph_id}: list must contain only group and level")
                group = spec.get("group")
                if not isinstance(group, str) or not IDENTIFIER.fullmatch(group):
                    raise ValueError(f"{paragraph_id}: list.group must be a non-empty identifier")
                level = spec.get("level", 0)
                if isinstance(level, bool) or not isinstance(level, int) or level != 0:
                    raise ValueError(f"{paragraph_id}: only numbering level 0 is supported")
            elif "list" in data:
                raise ValueError(f"{paragraph_id}: only list_item paragraphs may define list")
            unknown = set(data) - expected_fields - optional_fields
            missing = expected_fields - set(data)
            if unknown:
                raise ValueError(f"{paragraph_id} has unsupported fields: {sorted(unknown)}")
            if missing:
                raise ValueError(f"{paragraph_id} is missing fields: {sorted(missing)}")

            names = data.get("bookmarks", [])
            if not isinstance(names, list):
                raise ValueError(f"{paragraph_id}: bookmarks must be an array")
            for name in names:
                if not isinstance(name, str) or not BOOKMARK.fullmatch(name):
                    raise ValueError(f"{paragraph_id}: invalid bookmark name {name!r}")
                if name in bookmarks:
                    raise ValueError(f"Duplicate bookmark: {name}")
                bookmarks.add(name)

        closed_groups: set[str] = set()
        active_group: str | None = None
        for paragraph in self.paragraphs:
            spec = paragraph.data.get("list")
            group = spec["group"] if spec else None
            if group != active_group:
                if group is not None and group in closed_groups:
                    raise ValueError(
                        f"{paragraph.id}: list group {group!r} must be contiguous"
                    )
                if active_group is not None:
                    closed_groups.add(active_group)
                active_group = group

    def by_id(self, paragraph_id: str) -> ResumeParagraph:
        for paragraph in self.paragraphs:
            if paragraph.id == paragraph_id:
                return paragraph
        raise KeyError(paragraph_id)

    def save(self) -> None:
        self.source_path.write_text(
            json.dumps({"schema_version": 3, "paragraphs": [paragraph.data for paragraph in self.paragraphs]},
                       ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
