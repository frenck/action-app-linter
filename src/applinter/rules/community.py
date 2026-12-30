"""Checks for the Home Assistant Community Apps project, in community mode only."""

from __future__ import annotations

from typing import TYPE_CHECKING

from applinter.findings import Finding, Level, define_rule

from .registry import check

if TYPE_CHECKING:
    from collections.abc import Iterator

    from applinter.app import App

COMMUNITY_VERSION = define_rule(
    "community-version",
    Level.ERROR,
    "The version of a community app is 'dev'; releases set the real one.",
)


@check
def community_version(app: App) -> Iterator[Finding]:
    """Check the version is dev, which the release workflow replaces."""
    if not app.community:
        return

    version = app.config.data.get("version")
    if version is not None and version != "dev":
        yield app.config.finding(
            COMMUNITY_VERSION,
            f"'version' is {version!r}; community apps use 'dev'",
            ("version",),
        )
