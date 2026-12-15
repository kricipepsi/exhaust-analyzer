"""T-AUD-777 D2 (one badge per DTC in the fallback split) and D8 (search handler uses JS trim())."""

from __future__ import annotations

import re

from registry.tools.render_case_library import main


def _card(html: str, case_id: str) -> str:
    start = html.index(case_id)
    return html[start : html.index("</div>", html.index("dtc-badge", start))]


def test_one_badge_per_code(tmp_path) -> None:
    html_path = tmp_path / "case_library.html"
    main(output_path=html_path)
    html = html_path.read_text(encoding="utf-8")
    badges = re.findall(r'<span class="dtc-badge">([^<]*)</span>', _card(html, "case_018"))
    assert badges[:2] == ["P0171", "P0300"]
    assert not re.search(r'class="dtc-badge">[^<]*[|;,][^<]*<', html)


def test_search_uses_trim(tmp_path) -> None:
    html_path = tmp_path / "case_library.html"
    main(output_path=html_path)
    html = html_path.read_text(encoding="utf-8")
    assert ".toLowerCase().trim()" in html
    assert ".strip()" not in html
