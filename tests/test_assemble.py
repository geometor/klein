"""Idempotence, folio coverage, and SVG verification tests for ``geometor.klein.assemble``."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.klein.assemble import EDITIONS, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]

KNOWN_PENDING_FAMOUS_PROBLEMS_FOLIOS = [
    "0009",
    "0013",
    "0014",
    "0015",
    "0022",
    "0023",
    "0025",
    "0073",
    "0074",
    "0075",
    "0076",
    "0077",
    "0078",
]


def test_erlangen_program_assembly_is_idempotent_and_audit_clean() -> None:
    """Erlangen Program (1872) compiles 100% from 48 vision-transcribed folios with 0 diffs."""
    assert "erlangen_program" in EDITIONS
    res = assemble_edition("erlangen_program", repo_root=REPO_ROOT, write=False)
    assert res["diffs"] == []
    assert res["collections_count"] == 2
    assert len(res["units"]) == 18
    aud = res["audit"]
    assert aud["ok"] is True
    assert aud["total_scans"] == 52
    assert aud["content_folios"] == 48
    assert aud["stub_rst"] == []
    assert aud["missing_rst"] == []


def test_famous_problems_assembly_is_idempotent_with_all_25_graphics() -> None:
    """Famous Problems (1895) compiles idempotently with all 25 calibrated graphics & explicit pending folios."""
    assert "famous_problems" in EDITIONS
    res = assemble_edition("famous_problems", repo_root=REPO_ROOT, write=False)
    assert res["diffs"] == []
    assert res["collections_count"] == 3
    assert len(res["units"]) == 12
    aud = res["audit"]
    assert aud["total_scans"] == 88
    assert aud["content_folios"] == 73
    assert aud["total_graphics"] == 25
    assert aud["stub_rst"] == []
    assert aud["missing_notes"] == []
    assert aud["missing_graphic_json"] == []
    assert aud["missing_crops"] == []
    assert aud["missing_svgs"] == []
    assert aud["missing_rst"] == KNOWN_PENDING_FAMOUS_PROBLEMS_FOLIOS


def test_all_22_calibrated_famous_problems_svgs_are_valid_euclid_graphics() -> None:
    """Every calibrated 1895 SVG in docsrc/famous_problems/ is a clean .euclid-graphic vector."""
    folios_dir = REPO_ROOT / "resources" / "famous_problems" / "folios"
    expected = {p.name for p in folios_dir.glob("[0-9][0-9][0-9][0-9].g*.svg")}
    assert len(expected) == 22

    assembled = sorted((REPO_ROOT / "docsrc" / "famous_problems").rglob("[0-9][0-9][0-9][0-9].g*.svg"))
    assert {p.name for p in assembled} == expected
    for svg in assembled:
        raw = svg.read_text(encoding="utf-8")
        assert "<script" not in raw.lower()
        root = ET.fromstring(raw)
        assert "euclid-graphic" in root.attrib.get("class", "")
