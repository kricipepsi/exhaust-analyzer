"""Per-vehicle stress_idle_rpm_target derivation.

Sources: IDLE_RPM_SOLUTION.md decision 3 and UNECE R51 03 Annex 3 3.2.5.3.2.1.
"""

from __future__ import annotations

__all__ = ["STRESS_DEFAULT", "STRESS_MAX", "STRESS_MIN", "stress_idle_rpm"]

# source: labs/comlab/comlab/schemas/ingestion.py stress_idle_rpm_target Field(ge=2800, le=5000)
STRESS_MIN = 2800  # wiki: 11_engine_resolution.md §11.7
STRESS_MAX = 5000  # wiki: 11_engine_resolution.md §11.7
# source: IDLE_RPM_SOLUTION.md decision 3
STRESS_DEFAULT = 3750  # wiki: 11_engine_resolution.md §11.7


def stress_idle_rpm(noise_rpm: int | None, rated_rpm: int | None) -> int:
    """Return the per-vehicle stress-idle RPM target bounded to [STRESS_MIN, STRESS_MAX].

    Order:
    1. U.2 stationary noise-test speed (``noise_rpm``) if inside [STRESS_MIN, STRESS_MAX].
    2. UNECE R51 03 Annex 3 3.2.5.3.2.1 target from ``rated_rpm`` if inside [STRESS_MIN, STRESS_MAX].
    3. ``STRESS_DEFAULT`` (3750).
    """
    if noise_rpm is not None and STRESS_MIN <= noise_rpm <= STRESS_MAX:
        return noise_rpm

    if rated_rpm is not None and rated_rpm > 0:
        # source: UNECE R51 03 Annex 3 3.2.5.3.2.1
        if rated_rpm <= 5000:  # wiki: 11_engine_resolution.md §11.7
            r51 = round(0.75 * rated_rpm)
        elif rated_rpm < 7500:  # wiki: 11_engine_resolution.md §11.7
            r51 = 3750
        else:
            r51 = round(0.5 * rated_rpm)
        if STRESS_MIN <= r51 <= STRESS_MAX:
            return r51

    return STRESS_DEFAULT
