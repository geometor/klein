"""Idempotence, folio coverage, and SVG verification tests for ``geometor.klein.assemble``."""

from __future__ import annotations

import json
import re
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


def _parse_frontmatter_and_headings(rst_path: Path) -> tuple[dict[str, str], list[tuple[str, str]]]:
    lines = rst_path.read_text(encoding="utf-8").splitlines()
    fm: dict[str, str] = {}
    headings: list[tuple[str, str]] = []
    in_fm = True
    for i, ln in enumerate(lines):
        s = ln.strip()
        if in_fm:
            if not s:
                if fm:
                    in_fm = False
                continue
            m = re.match(r"^:([a-zA-Z0-9_-]+):\s*(.*)$", s)
            if m:
                fm[m.group(1)] = m.group(2)
                continue
            in_fm = False
        if i + 1 < len(lines):
            nxt = lines[i + 1].strip()
            if s and not s.startswith((":", "..")) and nxt and set(nxt) <= {"=", "-", "~", "^"} and len(nxt) >= 3:
                assert len(nxt) >= len(s), f"Underline shorter than heading in {rst_path}: {s!r}"
                headings.append((nxt[0], s))
    return fm, headings


def test_dual_codex_title_parity_track_language_and_provenance_colophons() -> None:
    """Enforce publication-grade H1 parity, track-language breadcrumbs, and provenance colophons."""
    forbidden_h1_patterns = (
        re.compile(r":math:"),
        re.compile(r"\(\*[^*]+\*\)"),
        re.compile(r"\((?:1872|1895|Deutsch|1895 Editio Princeps|Tafel I & Tafel II|Lithographierte Figurentafeln)"),
        re.compile(r"^(?:SUMMARY|NOTES|CHAPTER|PART|SECTION)\b"),
    )
    english_leak_on_de = re.compile(r"\b(?:Introduction|Intro|Chapter|Part\s+I|Part\s+II|Contents|Plates)\b")
    german_bc_leak_on_en = re.compile(r"\b(?:Inhaltsverzeichnis|Tafel|Einleitung|Vorwort|Kapitel|Titelblatt)\b")

    for edition in ("erlangen_program", "famous_problems"):
        smap = json.loads((REPO_ROOT / "resources" / edition / "structure_map.json").read_text(encoding="utf-8"))
        book_docsrc = REPO_ROOT / "docsrc" / edition

        for rst_file in sorted(book_docsrc.rglob("*.rst")):
            txt = rst_file.read_text(encoding="utf-8")
            fm, headings = _parse_frontmatter_and_headings(rst_file)
            h1s = [h for ch, h in headings if ch == "="]
            assert len(h1s) == 1, f"Expected exactly 1 H1 in {rst_file}, got {h1s}"
            h1 = h1s[0]

            for pat in forbidden_h1_patterns:
                assert not pat.search(h1), f"Forbidden H1 pattern {pat.pattern!r} in {rst_file}: {h1!r}"

            bc = fm.get("breadcrumb_title", "")
            if rst_file.name in ("de.rst", "title-de.rst"):
                assert fm.get("language") == "de", f"Missing :language: de in {rst_file}"
                assert not english_leak_on_de.search(h1), f"English leak in German H1 {rst_file}: {h1!r}"
                assert not english_leak_on_de.search(bc), f"English leak in German breadcrumb {rst_file}: {bc!r}"
                assert not bc.startswith("Ch."), f"English 'Ch.' breadcrumb on German track {rst_file}: {bc!r}"
            elif rst_file.name == "index.rst":
                assert not german_bc_leak_on_en.search(bc), f"German leak in English breadcrumb {rst_file}: {bc!r}"
            elif rst_file.name == "notes.rst":
                assert ".. container:: provenance-colophon" in txt, f"Missing provenance-colophon in {rst_file}"
                assert "Folio Audit Trail & Scholarly Provenance" not in txt, f"Legacy table in {rst_file}"

        for unit_path, umeta in smap["units"].items():
            _, en_heads = _parse_frontmatter_and_headings(book_docsrc / unit_path / "index.rst")
            _, de_heads = _parse_frontmatter_and_headings(book_docsrc / unit_path / "de.rst")
            en_h1 = next(h for ch, h in en_heads if ch == "=")
            de_h1 = next(h for ch, h in de_heads if ch == "=")
            assert en_h1 == umeta["title_en"], f"EN H1 mismatch in {edition}/{unit_path}"
            assert de_h1 == umeta["title_de"], f"DE H1 mismatch in {edition}/{unit_path}"
            # Ensure folio-assembled German pages never stack a duplicate H2 matching the unit heading
            if len(de_heads) > 1 and de_heads[1][0] == "-":
                assert not de_heads[1][1].rstrip(".").endswith(de_h1.split(". ", 1)[-1]), (
                    f"Duplicate leading H2 in {edition}/{unit_path}/de.rst: {de_heads[1][1]!r}"
                )

    assert list((REPO_ROOT / "docsrc" / "sources").rglob("_stats.rst.inc")) == []
