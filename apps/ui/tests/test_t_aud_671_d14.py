"""T-AUD-671 D14: the cold-start notice claims no down-weight, because no code applies one."""
from __future__ import annotations

from types import SimpleNamespace as NS

import ui_payload as U

FLAGS = {f: False for f, _ in U.ROUTING_NOTICES}


def test_cold_start_notice_claims_no_down_weight() -> None:
    notices = U.routing_notices(NS(**dict(FLAGS, cold_start_mode=True)))
    assert len(notices) == 1
    assert "down-weighted" not in notices[0]
    assert "no rule was re-weighted" in notices[0]


def test_no_notice_without_cold_start() -> None:
    assert U.routing_notices(NS(**FLAGS)) == []
