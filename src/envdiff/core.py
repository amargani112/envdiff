"""Parsing and comparison of .env files."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


def parse_env(text: str) -> dict[str, str]:
    """Parse the contents of a .env file into a dict.

    Supports comments, blank lines, an optional ``export`` prefix and
    single/double quoted values. Inline comments are stripped from unquoted
    values only.
    """
    result: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        if not key:
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        else:
            hash_at = value.find(" #")
            if hash_at != -1:
                value = value[:hash_at].rstrip()
        result[key] = value
    return result


def load_env(path: str | Path) -> dict[str, str]:
    return parse_env(Path(path).read_text(encoding="utf-8"))


@dataclass
class Diff:
    """Result of comparing a reference env file against a target."""

    missing: list[str] = field(default_factory=list)  # in reference, not target
    extra: list[str] = field(default_factory=list)  # in target, not reference
    empty: list[str] = field(default_factory=list)  # in target but blank

    @property
    def ok(self) -> bool:
        return not self.missing and not self.extra and not self.empty


def compare(reference: dict[str, str], target: dict[str, str]) -> Diff:
    missing = sorted(k for k in reference if k not in target)
    extra = sorted(k for k in target if k not in reference)
    empty = sorted(k for k, v in target.items() if k in reference and v == "")
    return Diff(missing=missing, extra=extra, empty=empty)
