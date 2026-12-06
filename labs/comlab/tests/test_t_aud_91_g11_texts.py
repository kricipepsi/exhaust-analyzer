"""T-AUD-91 (fix plan G11, sourcing T-AUD-90; P005 P009 P012): KG check texts state the sourced or wiki bounds."""

import pathlib

KG = pathlib.Path(__file__).resolve().parent.parent / "comlab" / "config" / "kg"


def test_g11_texts() -> None:
    ecu = (KG / "ecu_fault.json").read_text(encoding="utf-8")
    sensor = (KG / "sensor_fault.json").read_text(encoding="utf-8")
    assert r"13.5\u201314.8 V at 2000 RPM" in ecu and r"13.5\u201314.5 V" not in ecu
    assert r"coolant temp \u2265 70 \u00b0C" in sensor and r"coolant temp > 80" not in sensor
    assert "trim only 0 to +8 %" in sensor and "trim > +15 %), suspect MAF" not in sensor
