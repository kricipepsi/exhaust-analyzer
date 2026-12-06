"""Phase-span tests for the v2 path of `FaultAtlasRouter.route()` (T-W-JAEGER-3).

The rank span carries the expected rule tags, and the prune span carries `rule_pruned` events.

The exporter swap mirrors `test_composition_spans.py` — we patch
`comlab.observability._tracer._initialise_provider_once` to use
`SimpleSpanProcessor` + `InMemorySpanExporter` so we never need a live
Jaeger collector.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import pytest


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


def _spans_by_name(exporter: Any) -> dict[str, list[Any]]:
    """Group finished spans by name."""
    out: dict[str, list[Any]] = {}
    for span in exporter.get_finished_spans():
        out.setdefault(span.name, []).append(span)
    return out


# ---------------------------------------------------------------------------
# Singleton reset
# ---------------------------------------------------------------------------


@pytest.fixture
def _reset_tracer() -> Iterator[None]:
    """Reset the COMLab tracer singleton before and after each test."""
    from comlab.observability import _tracer
    _tracer._reset_for_tests()
    yield
    _tracer._reset_for_tests()


# ---------------------------------------------------------------------------
# Env-var fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def _otel_env_set(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set the env vars that turn on real tracing."""
    monkeypatch.setenv("OTEL_TRACES_EXPORTER", "otlp")
    monkeypatch.setenv("OTEL_SERVICE_NAME", "test-comlab-router-spans")


@pytest.fixture
def _threshold_relaxed(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set MIN_CONFIDENCE_THRESHOLD to 0.0 so rules always pass the gate."""
    import comlab.core.fault_atlas_router as router_mod
    monkeypatch.setattr(router_mod, "MIN_CONFIDENCE_THRESHOLD", 0.0)


# ---------------------------------------------------------------------------
# In-memory exporter setup — mirrors test_composition_spans.py pattern
# ---------------------------------------------------------------------------


@pytest.fixture
def in_memory_exporter(
    _otel_env_set: None,
    _reset_tracer: Iterator[None],
    _threshold_relaxed: None,
    monkeypatch: pytest.MonkeyPatch,
) -> Any:
    """Patch the COMLab tracer init to use SimpleSpanProcessor + InMemorySpanExporter.

    Returns the exporter so tests can call `.get_finished_spans()`.
    """
    pytest.importorskip("opentelemetry")
    from opentelemetry import trace
    from opentelemetry.sdk.resources import Resource
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import SimpleSpanProcessor
    from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
        InMemorySpanExporter,
    )

    from comlab.observability import _tracer

    exporter = InMemorySpanExporter()

    def _fake_init() -> bool:
        if _tracer._init_done:
            return _tracer._real_tracing_active
        _tracer._init_done = True
        current: Any = trace.get_tracer_provider()
        if type(current).__name__ == "ProxyTracerProvider":
            provider = TracerProvider(
                resource=Resource.create({"service.name": "test-router-spans"})
            )
            provider.add_span_processor(SimpleSpanProcessor(exporter))
            trace.set_tracer_provider(provider)
        elif hasattr(current, "add_span_processor"):
            current.add_span_processor(SimpleSpanProcessor(exporter))
        _tracer._real_tracing_active = True
        return True

    monkeypatch.setattr(_tracer, "_initialise_provider_once", _fake_init)

    return exporter


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_v2_route_emits_rank_span_with_expected_rule_tags(
    in_memory_exporter: Any,
    registry_path: Any,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The REG-V2 route mirrors scored rules into phase.rank diagnostics."""
    pytest.importorskip("opentelemetry")
    from opentelemetry import baggage, context

    from comlab.analytics.power_loss_analytics import PowerLossAnalytics
    from comlab.core.fault_atlas_kg import FaultAtlasKG
    from comlab.core.fault_atlas_router import FaultAtlasRouter

    router = FaultAtlasRouter(
        str(registry_path),
        FaultAtlasKG(),
        PowerLossAnalytics(),
        use_v2_registry=True,
    )
    payload = {
        "gas_lab_output": {
            "chemical_state": "RICH_MIXTURE",
            "sample_validity": "VALID",
            "gas_co": 1.5,
            "gas_hc": 250,
            "gas_co2": 12.0,
            "gas_o2": 0.3,
            "gas_nox": 50,
        },
        "obd_live_data": {
            "normalized_obd_lambda": 0.94,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": ["P0172"],
            "freeze_frame": {
                "short_term_ft1": -8.0,
                "long_term_ft1": -15.0,
                "manifold_pressure_kpa": 45.0,
                "engine_rpm": 800.0,
                "coolant_temp_c": 90.0,
                "maf_gps": 4.0,
                "o2_voltage_b1s1": 0.8,
                "fuel_pressure_kpa": 2500.0,
            },
        },
    }

    token = context.attach(
        baggage.set_baggage("harness.expected_family", "rich_mixture")
    )
    try:
        router.route(payload)
    finally:
        context.detach(token)

    by_name = _spans_by_name(in_memory_exporter)
    rank_spans = by_name.get("phase.rank", [])
    assert len(rank_spans) == 1
    rank_span = rank_spans[0]
    attrs = rank_span.attributes or {}
    assert attrs["router.expected_rule_present"] is True
    assert attrs["router.expected_rule_rank"] == 1
    assert attrs["router.winner_id"] != "__NONE__"

    scored_events = [
        event for event in (rank_span.events or []) if event.name == "rule_scored"
    ]
    assert scored_events
    first_attrs = scored_events[0].attributes or {}
    assert first_attrs["rule_id"]
    assert isinstance(first_attrs["score"], float)


def test_v2_route_emits_prune_span_with_rule_pruned_events(
    in_memory_exporter: Any,
    registry_path: Any,
) -> None:
    """FT-3. The REG-V2 route emits a phase.prune span replaying the shim's
    pre-scoring prune attributions as rule_pruned events, with the same keys the
    Jaeger analyser consumes (rule_id, prune_reason, failed_gating_key).
    """
    pytest.importorskip("opentelemetry")

    from comlab.analytics.power_loss_analytics import PowerLossAnalytics
    from comlab.core.fault_atlas_kg import FaultAtlasKG
    from comlab.core.fault_atlas_router import FaultAtlasRouter

    router = FaultAtlasRouter(
        str(registry_path),
        FaultAtlasKG(),
        PowerLossAnalytics(),
        use_v2_registry=True,
    )
    # RICH_MIXTURE chemistry: rich rules fire; lean/misfire/etc. GATING rules
    # are pruned. Guarantees a non-empty prune bucket alongside a non-empty
    # scored set.
    payload = {
        "gas_lab_output": {
            "chemical_state": "RICH_MIXTURE",
            "sample_validity": "VALID",
            "gas_co": 1.5,
            "gas_hc": 250,
            "gas_co2": 12.0,
            "gas_o2": 0.3,
            "gas_nox": 50,
        },
        "obd_live_data": {"normalized_obd_lambda": 0.94},
        "dtc_lab_output": {
            "confirmed_dtcs": ["P0172"],
            "freeze_frame": {
                "short_term_ft1": -8.0,
                "long_term_ft1": -15.0,
                "manifold_pressure_kpa": 45.0,
                "engine_rpm": 800.0,
                "coolant_temp_c": 90.0,
                "maf_gps": 4.0,
                "o2_voltage_b1s1": 0.8,
                "fuel_pressure_kpa": 2500.0,
            },
        },
    }
    router.route(payload)

    by_name = _spans_by_name(in_memory_exporter)
    prune_spans = by_name.get("phase.prune", [])
    assert len(prune_spans) == 1, f"Expected 1 prune span, got {len(prune_spans)}"
    prune_span = prune_spans[0]

    # Prune is a sibling of rank under the v2 route (both present, prune first).
    attrs = prune_span.attributes or {}
    assert isinstance(attrs.get("router.candidates_in"), int)
    assert isinstance(attrs.get("router.candidates_out"), int)
    # candidates_in == total rules; out == scored survivors; in > out (some pruned).
    assert attrs["router.candidates_in"] > attrs["router.candidates_out"]

    pruned_events = [
        event for event in (prune_span.events or []) if event.name == "rule_pruned"
    ]
    assert pruned_events, "Expected at least one rule_pruned event on the v2 path"

    reasons = set()
    for event in pruned_events:
        ev_attrs = event.attributes or {}
        assert ev_attrs["rule_id"]
        assert "prune_reason" in ev_attrs
        assert "failed_gating_key" in ev_attrs
        reasons.add(ev_attrs["prune_reason"])
    # REG-V2 has no horizon gate — only the chemistry / missing_evidence vocab.
    assert reasons <= {"chemistry", "missing_evidence", "override"}  # T-AUD-111
