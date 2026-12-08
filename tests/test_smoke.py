"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import killedbyai


def test_version_is_set() -> None:
    assert killedbyai.__version__
