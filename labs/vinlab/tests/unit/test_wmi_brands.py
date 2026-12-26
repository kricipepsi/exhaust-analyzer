"""T-VINA-5 and T-VINA-12: WMIs that wmi.csv gave to the wrong make (F-C6-2, F-R3-2), and the engine-map keys."""

import re
from pathlib import Path

import pytest

from vinlab import VINDecodeError, YearOutOfScopeError
from vinlab.decoder import _YEAR_MAX, _YEAR_MIN

# The real VINs quoted in labs/vinlab/*.md|*.csv: the same corpus as audit/scratch/C6/c6_lib.py::real_vins.
LAB_DIR = Path(__file__).resolve().parents[2]
VIN_RE = re.compile(r"\b[A-HJ-NPR-Z0-9]{17}\b")

TRUE_MAKE_VINS = [
    ("WDB1290601F037844", "MERCEDES-BENZ"),  # R129 SL, real OPSI VIN (was "Maybach")
    ("KMHJG21RPVU047784", "HYUNDAI"),  # 1997, real C6 VIN (was "Genesis")
    ("JSAEAB35S00110744", "SUZUKI"),  # 1.3 Swift, real OPSI VIN (was "Kawasaki")
    ("JN1BCAN1480756536", "NISSAN"),  # 2008 Note 1.4, real OPSI VIN (was "Datsun")
    ("SAXXNNAZRWD148244", "ROVER"),  # 1998 Rover, real OPSI VIN (was "Sterling Motor Car")
    # T-VINA-12: the make the Slovenian registry assigns (D1-Znamka majority, files 1+2).
    ("JTMBD31V005157989", "TOYOTA"),  # real C6 VIN (was "Subaru")
    ("JTEBU11F470048645", "TOYOTA"),  # real C6 VIN (was "Subaru")
    ("KNEDA2322WK092123", "KIA"),  # real C6 VIN (was "Hyundai")
    ("VF8DE0T0626385395", "RENAULT"),  # real C6 VIN (was "MATRA")
    ("5TDLB3CH70S077701", "TOYOTA"),  # registry file 1 (was "Lexus")
    ("ZACNJEC14APR78826", "JEEP"),  # registry file 1, year code M set to A (T-AUD-1331; was "Ram")
    ("1C4GCB4L9YU518831", "JEEP"),  # 2000, real C6 VIN (was "Lancia")
    ("3C4NJCBH0AT120685", "JEEP"),  # registry file 2, year code L set to A (T-AUD-1331; was "Lancia")
    ("1C3ANE9L34X009518", "CHRYSLER"),  # registry file 1 (was "Lancia")
    ("3N1FCAC11UK431122", "NISSAN"),  # registry file 1 (was "Infiniti")
    ("LSJA24U96AN032073", "MG"),  # registry file 1, year code P set to A (T-AUD-1331; WMI was absent)
]

# P3 (task T-VINA-5) and P4 (task T-VINA-12): decoded VINs per WMI, and engine-resolved VINs before the fix.
DECODED = {"WDB": 26, "KMH": 40, "JSA": 19, "JN1": 10, "SAX": 9, "JTM": 5, "JTE": 5, "KNE": 13, "VF8": 8}
RESOLVED_FLOOR = {"WDB": 25, "KMH": 40, "JSA": 19, "JN1": 8, "SAX": 9, "JTM": 3, "JTE": 4, "KNE": 13, "VF8": 6}

# Keys where the wrong-brand row and the right-brand row disagree; the winner is the Nio files 1+2 vote
# (tie -> right-brand row). Votes are (wrong-row code : right-row code).
CONFLICT_WINNERS = [
    ("WDB", "MERCEDES-BENZ", "20102", "102962"),  # wrong row, 28:7
    ("WDB", "MERCEDES-BENZ", "24523", "266.940"),  # right row, 42:213
    ("KMH", "HYUNDAI", "BT51H", "G4EA"),  # wrong row, 753:1
    ("KMH", "HYUNDAI", "VF21M", "G4DGL"),  # right row, tie 1:1
    ("JSA", "SUZUKI", "FTA03", "G16B"),  # wrong row, 172:2
    ("JSA", "SUZUKI", "EAK35", "G13BA310796"),  # right row, tie 1:1
    ("JN1", "NISSAN", "BCAN1", "GA14"),  # wrong row, 20:1
    ("JN1", "NISSAN", "BAAN1", "QG15"),  # right row, 56:61
    ("SAX", "ROVER", "XWYLM", "D16Z2"),  # wrong row, 7:1 (no key went to the right row)
]


def _real_vins(wmi: str) -> list[str]:
    vins: set[str] = set()
    for path in sorted(LAB_DIR.glob("*.md")) + sorted(LAB_DIR.glob("*.csv")):
        vins |= set(VIN_RE.findall(path.read_text(errors="ignore")))
    return sorted(v for v in vins if v.startswith(wmi))


YEARLESS_TRUE_MAKE_VINS = frozenset({
    "WDB1290601F037844",  # Mercedes type code (no model year; T-AUD-858 R2)
    "JSAEAB35S00110744",  # pos[9]='0' passthrough (T-AUD-858 R2)
    "JTMBD31V005157989",  # pos[9]='0' passthrough (T-AUD-858 R2)
    "5TDLB3CH70S077701",  # pos[9]='0' passthrough (T-AUD-858 R2)
    "3N1FCAC11UK431122",  # pos[9]='U' passthrough (T-AUD-858 R2)
})


@pytest.mark.parametrize("vin,make", TRUE_MAKE_VINS, ids=[v[:3] for v, _ in TRUE_MAKE_VINS])
def test_real_vin_decodes_true_make(decoder, vin, make):
    if vin in YEARLESS_TRUE_MAKE_VINS:
        assert decoder._resolve_wmi(vin)["brand"] == make
        with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
            decoder.decode_vin_payload(vin)
    else:
        assert decoder.decode_vin_payload(vin).make == make


@pytest.mark.parametrize("wmi", sorted(DECODED))
def test_engine_resolved_not_below_base(decoder, wmi):
    decoded = resolved = 0
    for vin in _real_vins(wmi):
        try:
            dna = decoder.decode_vin_payload(vin)
        except YearOutOfScopeError:
            # T-AUD-858 C1: unknown-year VINs now raise YearOutOfScopeError; engine resolution does not
            # read the year, so keep counting unknown-year VINs against the BASE floor.
            # T-AUD-1331: the same holds for an unresolved L-T cycle, whose older year is in scope.
            wmi_rec = decoder._resolve_wmi(vin)
            year = decoder._resolve_year(vin, wmi_rec)[0]
            if year is not None and not _YEAR_MIN <= year <= _YEAR_MAX:
                continue
            decoded += 1
            row = decoder._resolve_engine(vin, wmi_rec["brand"], [])
        except VINDecodeError:
            continue
        else:
            decoded += 1
            row = decoder._resolve_engine(dna.vin, dna.make, [])
        if row and row.get("engine_code"):
            resolved += 1
    assert decoded == DECODED[wmi], f"{wmi}: decoded {decoded}, P3 {DECODED[wmi]}"
    assert resolved >= RESOLVED_FLOOR[wmi], f"{wmi}: resolved {resolved}/{decoded}, floor {RESOLVED_FLOOR[wmi]}"


@pytest.mark.parametrize(
    "wmi,brand,vds,engine_code", CONFLICT_WINNERS, ids=[f"{b}_{v}" for _, b, v, _ in CONFLICT_WINNERS]
)
def test_conflict_key_winner(decoder, wmi, brand, vds, engine_code):
    row = decoder._resolve_engine(f"{wmi}{vds}000000000", brand, [])
    assert row is not None
    assert row["engine_code"] == engine_code
