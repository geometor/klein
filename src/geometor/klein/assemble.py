"""Deterministic dual-edition Book Codex assembler for Felix Klein.

Assembles 100% of ``docsrc/erlangen_program/`` and ``docsrc/famous_problems/``
directly from ``resources/<edition>/`` on every ``publish assemble`` run:

- **Edition 1 — ``erlangen_program``** (*Vergleichende Betrachtungen über neuere
  geometrische Forschungen*, Erlangen: Andreas Deichert, 1872; BSB MDZ ``bsb11112449``,
  52 archival scans, 48 content folios):
  Synchronized 5-track Codex (``index.rst`` GEOMETOR semantic English translated directly
  from the 1872 *editio princeps*, ``de.rst`` compiled directly from ``folios/0005.rst``–``0050.rst``,
  ``haskell.rst`` M. W. Haskell 1893 historical companion, ``summary.rst``, and ``notes.rst``
  with deterministic archival provenance colophons), plus declarative ``.. collection::``
  containers, ``title-de.rst``, and container summaries.

- **Edition 2 — ``famous_problems``** (*Vorträge über ausgewählte Fragen der
  Elementargeometrie*, Leipzig: B. G. Teubner, 1895; BSB MDZ ``bsb11651203``,
  88 archival scans, 25 graphics including Teubner monogram, 10 in-text calibrated
  ``.euclid-graphic`` SVGs, inverted fold-out lithograph plates *Tafel I*–*II*, and
  12 calibrated plate SVGs):
  Synchronized 4-track Codex across Introduction, Part I (Chapters I–V), Part II
  (Chapters I–IV & Integraph Appendix), authentic 1895 *Inhaltsverzeichnis*, and
  *Tafel I & II* plates, compiling ``de.rst`` directly from ``folios/`` on every
  completely transcribed unit and falling back cleanly to ``de_fallback/`` for units
  containing folios flagged ``pending_manual_review``.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        render_provenance_colophon,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        render_provenance_colophon,
        sync_collection_containers,
    )

EDITIONS: dict[str, dict[str, str]] = {
    "erlangen_program": {
        "title": "Vergleichende Betrachtungen über neuere geometrische Forschungen (Erlangen, 1872)",
        "witness": (
            "Felix Klein, *Vergleichende Betrachtungen über neuere geometrische Forschungen* "
            "(Erlangen: Verlag von Andreas Deichert, 1872; Bayerische Staatsbibliothek München, "
            "MDZ ``bsb11112449``)."
        ),
        "github_base": "https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios",
    },
    "famous_problems": {
        "title": "Vorträge über ausgewählte Fragen der Elementargeometrie (Leipzig, 1895)",
        "witness": (
            "Felix Klein, *Vorträge über ausgewählte Fragen der Elementargeometrie*, "
            "ausgearbeitet von F. Tägert (Leipzig: B. G. Teubner, 1895; Bayerische "
            "Staatsbibliothek München, MDZ ``bsb11651203``)."
        ),
        "github_base": "https://github.com/geometor/klein/blob/main/resources/famous_problems/folios",
    },
}

_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")

_ERLANGEN_DE_ANCHORS: dict[str, list[str]] = {
    "prefatory-intro": ["ep-prefatory-intro-de"],
    "sec_01": ["ep-sec_01-de", "ep-sec-01-de", "ep-sec-01-02-principal-hierarchy-de"],
    "sec_02": ["ep-sec_02-de", "ep-sec-02-de"],
    "sec_03": ["ep-sec_03-de", "ep-sec-03-de", "ep-sec-03-05-projective-transference-de"],
    "sec_04": ["ep-sec_04-de", "ep-sec-04-de"],
    "sec_05": ["ep-sec_05-de", "ep-sec-05-de"],
    "sec_06": ["ep-sec_06-de", "ep-sec-06-de", "ep-sec-06-07-inversion-lie-spheres-de"],
    "sec_07": ["ep-sec_07-de", "ep-sec-07-de"],
    "sec_08": ["ep-sec_08-de", "ep-sec-08-de", "ep-sec-08-10-higher-groups-manifolds-de"],
    "sec_09": ["ep-sec_09-de", "ep-sec-09-de"],
    "sec_10": ["ep-sec_10-de", "ep-sec-10-de"],
    "notes/note_01": ["ep-note_01-de", "ep-note-01-de", "ep-notes-note_01-de", "ep-notes-i-vii-de"],
    "notes/note_02": ["ep-note_02-de", "ep-note-02-de", "ep-notes-note_02-de"],
    "notes/note_03": ["ep-note_03-de", "ep-note-03-de", "ep-notes-note_03-de"],
    "notes/note_04": ["ep-note_04-de", "ep-note-04-de", "ep-notes-note_04-de"],
    "notes/note_05": ["ep-note_05-de", "ep-note-05-de", "ep-notes-note_05-de"],
    "notes/note_06": ["ep-note_06-de", "ep-note-06-de", "ep-notes-note_06-de"],
    "notes/note_07": ["ep-note_07-de", "ep-note-07-de", "ep-notes-note_07-de"],
}

_FAMOUS_DE_ANCHORS: dict[str, list[str]] = {
    "contents": ["fp-contents-de"],
    "intro": ["fp-intro-de"],
    "part_1/ch_01": ["fp-part_1-ch_01-de", "fp-part1-ch_01-de", "fp-part1-ch1-square-roots-de"],
    "part_1/ch_02": ["fp-part_1-ch_02-de", "fp-part1-ch_02-de", "fp-part1-ch2-delian-trisection-de"],
    "part_1/ch_03": ["fp-part_1-ch_03-de", "fp-part1-ch_03-de", "fp-part1-ch3-cyclotomy-de"],
    "part_1/ch_04": ["fp-part_1-ch_04-de", "fp-part1-ch_04-de", "fp-part1-ch4-heptadecagon-de"],
    "part_1/ch_05": ["fp-part_1-ch_05-de", "fp-part1-ch_05-de", "fp-part1-ch5-higher-constructions-de"],
    "part_2/ch_01": ["fp-part_2-ch_01-de", "fp-part2-ch_01-de", "fp-part2-ch1-cantor-de"],
    "part_2/ch_02": ["fp-part_2-ch_02-de", "fp-part2-ch_02-de", "fp-part2-ch2-history-pi-de"],
    "part_2/ch_03": ["fp-part_2-ch_03-de", "fp-part2-ch_03-de", "fp-part2-ch3-hermite-e-de"],
    "part_2/ch_04": ["fp-part_2-ch_04-de", "fp-part2-ch_04-de", "fp-part2-ch4-lindemann-pi-de"],
    "plates": ["fp-plates-de"],
}

_FP_FALLBACK_SVG: dict[str, str] = {
    "contents": "part_1/ch_04/0032.g1.svg",
    "intro": "part_1/ch_04/0079.g2.svg",
    "part_1": "../ch_04/0079.g2.svg",
    "part_2": "../ch_04/0077.g1.svg",
    "plates": "0079.g2.svg",
}

__all__ = ["EDITIONS", "assemble_edition"]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    src_bytes = src.read_bytes()
    if dst.is_file() and dst.read_bytes() == src_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return True


def _invert_plate_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / dst.name
        invert_archival_plate(src, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst.is_file() and dst.read_bytes() == new_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _demote_top_headings(blocks: list[str]) -> list[str]:
    out: list[str] = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
            out.append(f"{lines[0]}\n{'-' * len(lines[1].strip())}")
        elif (
            len(lines) == 3
            and re.fullmatch(r"={3,}", lines[0].strip())
            and re.fullmatch(r"={3,}", lines[2].strip())
        ):
            out.append(f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}")
        else:
            out.append(blk)
    return out


def _normalize_terminal_dashes(blocks: list[str]) -> list[str]:
    """Ensure trailing ``. —`` paragraph markers (e.g. Erlangen p. 4) stay terminal across folio joins."""
    if not blocks:
        return blocks
    last = blocks[-1]
    if re.search(r"[.!?]\s*[—–]\s*$", last):
        blocks = [*blocks[:-1], re.sub(r"([.!?])\s*[—–]\s*$", r"\1", last)]
    return blocks


def _route_footnotes(
    segments: list[tuple[str, list[str]]],
    footnote_blocks: list[str],
) -> list[list[str]]:
    routed: list[list[str]] = [[] for _ in segments]
    if not footnote_blocks or not segments:
        return routed
    seg_texts = ["\n\n".join(blks) for _, blks in segments]
    for fn in footnote_blocks:
        m_lbl = re.match(r"^\.\.\s+\[(#[^\]]+)\]", fn.strip())
        placed = False
        if m_lbl:
            ref_tok = f"[{m_lbl.group(1)}]_"
            for idx, txt in enumerate(seg_texts):
                if ref_tok in txt:
                    routed[idx].append(fn)
                    placed = True
                    break
        if not placed:
            routed[-1].append(fn)
    return routed


def _partition_folios_by_unit(
    edition_slug: str,
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> dict[str, list[FolioRecord]]:
    prefix = f"{edition_slug}/"
    by_unit: dict[str, list[FolioRecord]] = {}
    for fid in sorted(smap_folios.keys()):
        fmeta = smap_folios[fid]
        kind = str(fmeta.get("kind") or "body")
        if kind in ("blank", "archive_boilerplate", "title_page", "bound_with"):
            continue
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            continue
        rec = parse_folio_rst(rst_path, structure_entry=fmeta)
        current_unit = str(rec.unit or fmeta.get("unit") or "").removeprefix(prefix)
        if not current_unit or current_unit == "title-de":
            continue
        segments: list[tuple[str, list[str]]] = []
        buf: list[str] = []
        for blk in rec.body_blocks:
            m_brk = _UNIT_BREAK_RE.match(blk.strip())
            if m_brk:
                if buf:
                    segments.append((current_unit, buf))
                    buf = []
                current_unit = m_brk.group(1).removeprefix(prefix)
            else:
                buf.append(blk)
        if buf:
            segments.append((current_unit, buf))

        routed_fns = _route_footnotes(segments, rec.footnote_blocks)
        for seg_idx, (ukey, seg_blocks) in enumerate(segments):
            clean_blocks = _normalize_terminal_dashes(_demote_top_headings(seg_blocks))
            seg_rec = replace(
                rec,
                unit=ukey,
                body_blocks=clean_blocks,
                footnote_blocks=routed_fns[seg_idx],
            )
            by_unit.setdefault(ukey, []).append(seg_rec)
    return by_unit


def _build_unit_folio_records(
    folios: list[str],
    smap_folios: dict[str, Any],
    folios_dir: Path,
) -> list[FolioRecord]:
    """Construct lightweight ``FolioRecord`` instances for ``render_provenance_colophon``."""
    records: list[FolioRecord] = []
    for fid in folios:
        fmeta = smap_folios.get(fid) or {}
        rst_p = folios_dir / f"{fid}.rst"
        png_p = folios_dir / f"{fid}.png"
        notes_p = folios_dir / f"{fid}.notes.rst"
        json_p = folios_dir / f"{fid}.json"
        records.append(
            FolioRecord(
                folio_id=fid,
                rst_path=rst_p if rst_p.is_file() else None,
                png_path=png_p if png_p.is_file() else None,
                notes_path=notes_p if notes_p.is_file() else None,
                json_path=json_p if json_p.is_file() else None,
                page=str(fmeta.get("printed_page") or ""),
            )
        )
    return records


def _promote_tilde_subheadings(rst_body: str) -> str:
    """Promote ``~~~`` subheadings to ``---`` when no ``---`` subheading remains after stripping leading H2s."""
    lines = rst_body.splitlines()
    has_dash = any(
        i > 0 and lines[i - 1].strip() and re.fullmatch(r"-{3,}", ln.strip())
        for i, ln in enumerate(lines)
    )
    if has_dash:
        return rst_body
    out: list[str] = []
    for i, ln in enumerate(lines):
        if i > 0 and lines[i - 1].strip() and re.fullmatch(r"~{3,}", ln.strip()):
            out.append("-" * len(ln.strip()))
        else:
            out.append(ln)
    return "\n".join(out)


def _strip_single_leading_heading(recs: list[FolioRecord]) -> list[FolioRecord]:
    """Drop only the single top-level title block (e.g. ``Inhaltsverzeichnis.``) on the first folio."""
    if not recs or not recs[0].body_blocks:
        return recs
    first_blk = recs[0].body_blocks[0].strip()
    flines = [ln.rstrip() for ln in first_blk.splitlines() if ln.strip()]
    if len(flines) == 2 and re.fullmatch(r"[=\-~^\"+#*`]{3,}", flines[1].strip()):
        return [replace(recs[0], body_blocks=recs[0].body_blocks[1:]), *recs[1:]]
    return recs


def _render_erlangen_title_de(book_docsrc: Path, *, write: bool) -> list[str]:
    content = (
        ":layout: book\n"
        ":type: book_title\n"
        ":language: de\n"
        ":breadcrumb_title: Titelblatt\n"
        ":folios: 0003, 0004\n"
        ":page: [1]–[2]\n"
        ":tracks: English: index | German (1872): title-de | Summary: summary\n"
        ":excerpt: Original 1872 Erlangen editio princeps title page for Felix Klein's Vergleichende Betrachtungen über neuere geometrische Forschungen.\n\n"
        ".. _ep-title-de:\n\n"
        "Vergleichende Betrachtungen über neuere geometrische Forschungen\n"
        "================================================================\n\n"
        ".. rubric:: *Das Erlanger Programm* — Felix Klein (Erlangen: Andreas Deichert, 1872)\n\n"
        ".. container:: title-page\n\n"
        "   | **Vergleichende Betrachtungen**\n"
        "   | **über**\n"
        "   | **neuere geometrische Forschungen**\n"
        "   |\n"
        "   | von\n"
        "   |\n"
        "   | **Dr. Felix Klein,**\n"
        "   | *o. ö. Professor der Mathematik an der Universität Erlangen.*\n"
        "   |\n"
        "   | **Programm**\n"
        "   | *zum Eintritt in die philosophische Facultät und den Senat*\n"
        "   | *der k. Friedrich-Alexanders-Universität zu Erlangen.*\n"
        "   |\n"
        "   | **Erlangen. Verlag von Andreas Deichert. 1872.**\n"
    )
    return ["title-de.rst"] if _write_if_changed(book_docsrc / "title-de.rst", content, write=write) else []


def _render_famous_title_de(folios_dir: Path, book_docsrc: Path, *, write: bool) -> list[str]:
    changed: list[str] = []
    if _invert_plate_if_changed(folios_dir / "0007.g1.png", book_docsrc / "0007.g1.png", write=write):
        changed.append("0007.g1.png")

    content = (
        ":layout: book\n"
        ":type: book_title\n"
        ":language: de\n"
        ":breadcrumb_title: Titelblatt\n"
        ":folios: 0007, 0008\n"
        ":page: [I]–[II]\n"
        ":tracks: English: index | German (1895): title-de | Summary: summary\n"
        ":excerpt: Original 1895 Leipzig B. G. Teubner title page and publisher monogram for Felix Klein's Vorträge über ausgewählte Fragen der Elementargeometrie.\n\n"
        ".. _fp-title-de:\n\n"
        "Vorträge über ausgewählte Fragen der Elementargeometrie\n"
        "=======================================================\n\n"
        ".. rubric:: Ausgearbeitet von :person:`F. Tägert <taegert>` — Leipzig: B. G. Teubner, 1895\n\n"
        ".. container:: title-page\n\n"
        "   | **VORTRÄGE**\n"
        "   | ÜBER\n"
        "   | **AUSGEWÄHLTE FRAGEN DER ELEMENTARGEOMETRIE**\n"
        "   | VON\n"
        "   | **F. KLEIN.**\n"
        "   |\n"
        "   | AUSGEARBEITET VON **F. TÄGERT.**\n"
        "   |\n"
        "   | *EINE FESTSCHRIFT ZU DER PFINGSTEN 1895 IN GÖTTINGEN STATTFINDENDEN*\n"
        "   | *DRITTEN VERSAMMLUNG DES VEREINS ZUR FÖRDERUNG DES MATHEMATISCHEN*\n"
        "   | *UND NATURWISSENSCHAFTLICHEN UNTERRICHTS.*\n"
        "   |\n"
        "   | *MIT 10 IN DEN TEXT GEDRUCKTEN FIGUREN UND 2 LITHOGRAPHIERTEN TAFELN.*\n"
        "   |\n"
        "   | **LEIPZIG, DRUCK UND VERLAG VON B. G. TEUBNER, 1895.**\n\n"
        ".. picture:: 0007.g1.png\n"
        "   :class: archival-plate\n"
        "   :alt: B. G. Teubner publisher monogram (BGT) from the 1895 Leipzig title page.\n"
        "   :caption: **B. G. Teubner Monogram (1895 Title Page, Folio 0007).** Archival publisher emblem inverted for the Nocturnal Codex.\n"
    )
    if _write_if_changed(book_docsrc / "title-de.rst", content, write=write):
        changed.append("title-de.rst")
    return changed


def _inject_anchors(body: str, anchors: list[str]) -> str:
    missing = [a for a in anchors if f".. _{a}:" not in body]
    if not missing:
        return body
    prefix = "\n".join(f".. _{a}:" for a in missing)
    return f"{prefix}\n\n{body}"


def _clean_duplicate_short_anchors(unit_path: str, body: str) -> str:
    """Remove ambiguous legacy ``.. _fp-ch_0N-<track>:`` labels that collide across Part I and Part II."""
    if unit_path.startswith("part_2/"):
        body = re.sub(r"^\.\.\s+_fp-ch_0\d-(?:en|de|summary|notes):\s*\n", "", body, flags=re.MULTILINE)
    return body


def assemble_edition(
    edition_slug: str,
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble ``docsrc/<edition_slug>/`` deterministically from ``resources/<edition_slug>/``."""
    if edition_slug not in EDITIONS:
        raise ValueError(f"Unknown edition {edition_slug!r}; expected one of {sorted(EDITIONS)}")

    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / edition_slug
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / edition_slug

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: dict[str, Any] = smap.get("units") or {}
    containers: list[dict[str, Any]] = smap.get("collections") or []

    diffs: list[str] = []

    # 1. Sync all declarative .. collection:: containers
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)
    for cr in coll_results:
        if cr.get("changed"):
            diffs.append(str(cr.get("path") or "index.rst"))

    # 2. Title page + Container summaries
    if edition_slug == "erlangen_program":
        diffs.extend(_render_erlangen_title_de(book_docsrc, write=write))
        summary_specs = [
            ("", "book_root.rst", "English: index | German (1872): title-de | Summary: summary", "0003, 0004"),
            ("notes", "notes.rst", "English: index | Summary: summary", "0043, 0044, 0045, 0046, 0047, 0048, 0049, 0050"),
        ]
    else:
        diffs.extend(_render_famous_title_de(folios_dir, book_docsrc, write=write))
        summary_specs = [
            ("", "book_root.rst", "English: index | German (1895): title-de | Summary: summary", "0007, 0008"),
            ("part_1", "part_1.rst", "English: index | Summary: summary", ", ".join(f"{i:04d}" for i in range(16, 50))),
            ("part_2", "part_2.rst", "English: index | Summary: summary", ", ".join(f"{i:04d}" for i in range(50, 79))),
        ]

    sum_dir = ed_dir / "summaries"
    for cname, sfile, tracks_str, f_list in summary_specs:
        src_s = sum_dir / sfile
        if not src_s.is_file():
            continue
        _, sbody = _split_source_meta_and_body(src_s.read_text(encoding="utf-8"))
        hdr = [
            ":layout: book",
            ":type: summary",
            ":breadcrumb_title: Summary",
            f":tracks: {tracks_str}",
        ]
        if f_list:
            hdr.append(f":folios: {f_list}")
        rendered_s = "\n".join(hdr) + "\n\n" + sbody.strip() + "\n"
        dst_s = (book_docsrc / cname / "summary.rst") if cname else (book_docsrc / "summary.rst")
        if _write_if_changed(dst_s, rendered_s, write=write):
            diffs.append(dst_s.relative_to(book_docsrc).as_posix())

    # 3. Partition diplomatic German folio transcriptions across units
    folios_by_unit = _partition_folios_by_unit(edition_slug, folios_dir, smap_folios)
    de_anchors_map = _ERLANGEN_DE_ANCHORS if edition_slug == "erlangen_program" else _FAMOUS_DE_ANCHORS

    en_dir = ed_dir / "en"
    haskell_dir = ed_dir / "haskell"
    de_fallback_dir = ed_dir / "de_fallback"
    notes_dir = ed_dir / "notes"

    units_out: list[dict[str, Any]] = []
    svg_copied = 0
    for unit_path, umeta in smap_units.items():
        slug_fn = unit_path.replace("/", "__") + ".rst"
        unit_dir = book_docsrc / unit_path
        folios: list[str] = list(umeta.get("folios") or [])
        folios_csv = ", ".join(folios)
        pages_str = str(umeta.get("pages") or "")
        order_val = umeta.get("order", 1)
        canon_id = str(umeta.get("canonical_id") or unit_path)
        bc_en = str(umeta.get("breadcrumb_en") or canon_id)
        bc_de = str(umeta.get("breadcrumb_de") or canon_id)
        title_de = str(umeta.get("title_de") or umeta.get("title_en") or unit_path)
        unit_figures: list[dict[str, Any]] = list(umeta.get("figures") or [])
        changed_files: list[str] = []

        # Sync calibrated SVGs & inverted lithograph plates
        for fg in unit_figures:
            svg_name = str(fg.get("svg") or "")
            png_name = str(fg.get("png") or "")
            if svg_name and _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1
                changed_files.append(svg_name)
            if png_name and _invert_plate_if_changed(folios_dir / png_name, unit_dir / png_name, write=write):
                changed_files.append(png_name)

        # Card image
        svg_figs = [fg["svg"] for fg in unit_figures if fg.get("svg")]
        if svg_figs:
            card_img = str(svg_figs[0])
        elif edition_slug == "famous_problems":
            top_key = unit_path.split("/", 1)[0]
            card_img = _FP_FALLBACK_SVG.get(top_key, "")
        else:
            depth = unit_path.count("/") + 1
            card_img = ("../" * depth) + "_static/figures/fig_cayley_klein_metric.svg"

        has_haskell = edition_slug == "erlangen_program" and (haskell_dir / slug_fn).is_file()
        is_contents = unit_path == "contents"
        de_year = "1872" if edition_slug == "erlangen_program" else "1895"
        if has_haskell:
            tracks_val = (
                f"English: index | German ({de_year}): de | Haskell (1893): haskell "
                "| Summary: summary | Notes: notes"
            )
            toctree_entries = ["de", "haskell", "summary", "notes"]
        else:
            tracks_val = f"English: index | German ({de_year}): de | Summary: summary | Notes: notes"
            toctree_entries = ["de", "summary", "notes"]

        # Track 1: Primary English -> index.rst
        en_src = en_dir / slug_fn
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = _clean_duplicate_short_anchors(unit_path, en_body)
            excerpt = en_meta.get("excerpt") or f"{umeta.get('title_en', unit_path)} in Felix Klein's treatise."
            fm = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {bc_en}",
                f":order: {order_val}",
            ]
            if is_contents:
                fm.append(":type: contents")
                fm.append(":historical_toc: true")
            if folios_csv:
                fm.append(f":folios: {folios_csv}")
            if pages_str:
                fm.append(f":page: {pages_str}")
            fm.append(f":tracks: {tracks_val}")
            fm.append(f":excerpt: {excerpt}")
            if card_img:
                fm.append(f":card_image: {card_img}")
                fm.append(":media_style: vector")
            toc_block = (
                "\n\n.. toctree::\n   :hidden:\n\n"
                + "\n".join(f"   {t}" for t in toctree_entries)
                + "\n"
            )
            rendered_en = "\n".join(fm) + "\n\n" + en_body.strip() + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: German primary witness -> de.rst
        de_source_mode = str(umeta.get("de_source") or "folios")
        u_recs = folios_by_unit.get(unit_path) or []
        de_body = ""
        if de_source_mode == "folios" and u_recs:
            if unit_path == "plates":
                skip_hdrs = False
                eff_recs = u_recs
            elif is_contents:
                skip_hdrs = False
                eff_recs = _strip_single_leading_heading(u_recs)
            else:
                skip_hdrs = True
                eff_recs = u_recs
            raw_de = assemble_unit_folios(
                eff_recs,
                edition_slug="",
                heading=title_de,
                canonical_id=canon_id,
                order=int(order_val),
                track_type="de",
                rst_class="german-source",
                skip_leading_headings=skip_hdrs,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            _, de_body = _split_source_meta_and_body(raw_de)
            de_body = _promote_tilde_subheadings(de_body)
        elif (de_fallback_dir / slug_fn).is_file():
            _, de_body = _split_source_meta_and_body((de_fallback_dir / slug_fn).read_text(encoding="utf-8"))

        if de_body:
            de_body = _clean_duplicate_short_anchors(unit_path, de_body)
            de_body = _inject_anchors(de_body, de_anchors_map.get(unit_path, []))
            fm_de = [
                ":layout: book",
                ":type: de",
                ":language: de",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {bc_de}",
                f":order: {order_val}",
            ]
            if is_contents:
                fm_de.append(":historical_toc: true")
            if folios_csv:
                fm_de.append(f":folios: {folios_csv}")
            if pages_str:
                fm_de.append(f":page: {pages_str}")
            fm_de.append(f":tracks: {tracks_val}")
            rendered_de = "\n".join(fm_de) + "\n\n" + de_body.strip() + "\n"
            if _write_if_changed(unit_dir / "de.rst", rendered_de, write=write):
                changed_files.append("de.rst")

        # Track 3 (Erlangen only): Haskell (1893) historical companion -> haskell.rst
        if has_haskell:
            _, hk_body = _split_source_meta_and_body((haskell_dir / slug_fn).read_text(encoding="utf-8"))
            fm_hk = [
                ":layout: book",
                ":type: translation",
                ":language: en",
                f":canonical_id: {canon_id} (Haskell 1893)",
                f":breadcrumb_title: {bc_en} (1893)",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_hk.append(f":folios: {folios_csv}")
            if pages_str:
                fm_hk.append(f":page: {pages_str}")
            fm_hk.append(f":tracks: {tracks_val}")
            rendered_hk = "\n".join(fm_hk) + "\n\n" + hk_body.strip() + "\n"
            if _write_if_changed(unit_dir / "haskell.rst", rendered_hk, write=write):
                changed_files.append("haskell.rst")

        # Track 4: Summary -> summary.rst
        sum_src = sum_dir / slug_fn
        if sum_src.is_file():
            _, sum_body = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            sum_body = _clean_duplicate_short_anchors(unit_path, sum_body)
            fm_sum = [
                ":layout: book",
                ":type: summary",
                f":canonical_id: {canon_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_sum.append(f":folios: {folios_csv}")
            fm_sum.append(f":tracks: {tracks_val}")
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body.strip() + "\n"
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=write):
                changed_files.append("summary.rst")

        # Track 5: Notes + deterministic archival provenance colophon -> notes.rst
        not_src = notes_dir / slug_fn
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
            not_body = _clean_duplicate_short_anchors(unit_path, not_body)
        else:
            not_title = f"{umeta.get('title_en', unit_path)} — Notes"
            not_body = f"{not_title}\n{'=' * len(not_title)}"
        not_body = re.split(
            r"\n+(?:Folio Audit Trail & Scholarly Provenance\n-+|\.\.\s+container::\s+provenance-colophon)",
            not_body,
        )[0].strip()
        folio_records = _build_unit_folio_records(folios, smap_folios, folios_dir)
        prov_colophon = render_provenance_colophon(
            folio_records,
            repo_root=root,
            gh_org="geometor",
            gh_repo="klein",
            unit_rel_docsrc=f"{edition_slug}/{unit_path}",
        )
        fm_not = [
            ":layout: book",
            ":type: notes",
            f":canonical_id: {canon_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_not.append(f":folios: {folios_csv}")
        fm_not.append(f":tracks: {tracks_val}")
        rendered_not = (
            "\n".join(fm_not)
            + "\n\n"
            + not_body
            + ("\n\n" + prov_colophon if prov_colophon else "\n")
        )
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            diffs.append(f"{unit_path}/{cf}")

        units_out.append(
            {
                "unit": unit_path,
                "folios": folios,
                "figures": len(unit_figures),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": edition_slug,
        "audit": audit,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "svg_copied": svg_copied,
        "diffs": [] if write else diffs,
    }
