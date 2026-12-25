"""T-AUD-819 (T-AUD-671 D1): the NOT_ASSESSED severity of an aborted session has a grey info banner.

Tags: NEW fails on the base (no NOT_ASSESSED key in SEVERITY_BANNER).
"""

from __future__ import annotations

import ui_payload as U


def test_not_assessed_banner_is_info() -> None:
    """NEW: severity_banner("NOT_ASSESSED") is the info call with the not-assessed copy."""
    assert U.severity_banner("NOT_ASSESSED") == ("info", "Not assessed: the readings match no known fault or healthy pattern.")
