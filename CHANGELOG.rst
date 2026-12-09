=========
changelog
=========


0.2.2 (2026-12-08)
------------------

- **fixed**: Aligned missing geometric diagrams (``0034.g1.svg``, ``0041.g1.svg``, ``0043.g1.svg``, ``0043.g2.svg``, ``0044.g1.svg``) into ``en/part_1__ch_04.rst``, added intro plate ``0007.g1.png``, and scrubbed reading-track ``Folio 0079``/``0081`` leaks in ``en/plates.rst``; verified clean Sphinx HTML.

0.2.1 (2026-12-06)
------------------

- Enforced primary-source title, track-language, and heading parity across both ``erlangen_program`` (1872 Deichert BSB ``bsb11112449`` scans) and ``famous_problems`` (1895 Teubner BSB ``bsb11651203`` scans / 1897 Beman–Smith), restoring verbatim 1872/1895 German headings and track-language ``:breadcrumb_title:`` values, fixing ``Part II`` to *Transcendental Numbers and the Quadrature of the Circle*, removing ``:math:`` and editorial parentheticals from H1s, and promoting all ``haskell.rst`` H1s cleanly.
- Migrated ``geometor.klein.assemble`` to compact ``.. container:: provenance-colophon`` via ``render_provenance_colophon``, eliminated stacked duplicate leading H2 headings on ``de.rst`` tracks, and preserved clean ``docsrc/sources/`` without legacy ``_stats.rst.inc`` files.
- Added ``test_dual_codex_title_parity_track_language_and_provenance_colophons`` regression coverage in ``tests/test_assemble.py``.

0.2.0 (2026-12-03)
------------------

- Ingested all 52 archival BSB MDZ scans (``bsb11112449``) of Felix Klein's 1872 *Erlangen Program* (*Vergleichende Betrachtungen über neuere geometrische Forschungen*, Erlangen: Andreas Deichert) with 100% vision-verified diplomatic German folios (``0003``–``0050``), fresh GEOMETOR 1872 semantic English translation on ``index.rst``, and M. W. Haskell's 1893 translation preserved on the dedicated ``haskell.rst`` historical companion track.
- Ingested all 88 archival BSB MDZ scans (``bsb11651203``) of Felix Klein's 1895 *Vorträge über ausgewählte Fragen der Elementargeometrie* (Leipzig: B. G. Teubner), vision-transcribed 60/73 content folios (13 prose folios transparently flagged ``pending_manual_review`` for vetting in ``publish folio``), inverted the Teubner monogram (``0007.g1.png``) and both fold-out lithograph plates (*Tafel I* ``0079.g0.png``, *Tafel II* ``0081.g0.png``), and calibrated all 22 geometric figures (``Fig. 1``–``10`` and ``Fig. I``–``XII``) as 5-layer ``.euclid-graphic`` SVGs (``97.7%``–``100.0%`` ink overlap).
- Implemented dual-edition deterministic ``geometor.klein.assemble`` pipeline rebuilding both ``docsrc/erlangen_program/`` and ``docsrc/famous_problems/`` (including ``.. collection::`` containers, authentic 1895 *Inhaltsverzeichnis*, *Tafel I & II* plates, and GitHub folio provenance tables) directly from ``resources/``.

0.1.3 (2026-11-15)
------------------

- Added ``fig_erlangen_hierarchy.svg`` ``.. picture::`` figures to the §§ 1–2 English and German primary tracks and rebuilt inline SVGs with explicit ``viewBox`` dimensions and scoped theme styles (``publish`` ``v0.4.6``).

0.1.2 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.1 (2026-11-14)
------------------

- Standardized Book Title Page, top-level header navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author and Translator profiles in People, and English structural terminology.

0.1.0 (2026-11-12)
------------------

* Establish dual-treatise 4-track bilingual Book Codex (``English · Deutsch · Summary · Notes``, 64 RST track files across 16 units) for Felix Klein's *Famous Problems of Elementary Geometry* (1895 Teubner DE ed. F. Tägert / 1897 Ginn & Co. EN trans. W. W. Beman & D. E. Smith, strictly public-domain) and *The Erlangen Program* (1872 Deichert DE / 1893 NYMS *Bulletin* EN trans. M. W. Haskell).
* Implement ``geometor.klein`` exact symbolic package (``constructibility``, ``heptadecagon``, ``erlangen``, ``codex``, and ``geometor-klein`` CLI with ``--json`` diagnostics) targeting Python ``>=3.13`` with zero ``float`` / ``sp.Float`` coordinates in ``geometor.model.Model``.
* Realize Gauss's quadratic period tower and the von Staudt–Schröter Poncelet–Steiner single-circle straightedge construction of all 17 exact regular heptadecagon vertices ``V0``..``V16`` on $C_0: x^2 + y(y - 2) = 0$ (``len(model.circles) == 1``).
* Generate 10 theme-adaptive ``.euclid-graphic`` SVG figures across *Famous Problems* and *The Erlangen Program*, wired via ``.. picture::`` directives.
* Curate bilingual apparatus (``persons.json``, ``citations.json``, ``glossary.json``, ``concordance.json``, ``sources_manifest.json``) linking ``geometor/klein`` across 9 GEOMETOR sister corpora (``euclid``, ``kepler``, ``hilbert``, ``bertrand-russell``, ``hoenen``, ``lemoine``, ``petersen``, ``pappus``, ``wildberger``).
