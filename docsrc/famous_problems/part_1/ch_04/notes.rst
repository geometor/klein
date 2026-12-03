:layout: book
:type: notes
:canonical_id: Ch. IV (Notes)
:breadcrumb_title: Notes
:order: 4
:folios: 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0042, 0043, 0044
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_1-ch_04-notes:
.. _fp-part1-ch_04-notes:
.. _fp-ch_04-notes:
.. _fp-part1-ch4-heptadecagon-notes:

Part I, Chapter IV — Critical & Symbolic Notes
==============================================

.. rubric:: Textual Collation (1895 vs. 1897), Exact Single-Circle Model in ``geometor.klein.heptadecagon``, and Sister Corpora

Textual Variants & Errata Between the 1895 Teubner and 1897 Ginn Witnesses
--------------------------------------------------------------------------

Collating the 1895 German *Editio Princeps* (:cite:`S. 19–32 <klein:1895>`) against :person:`Beman <beman>` and :person:`Smith's <smith>` 1897 English translation (:cite:`pp. 24–41 <klein:1897>`) reveals three noteworthy editorial refinements:

1. **Notation Renaming** (:math:`x, y, z` **vs**. :math:`\eta, \eta', \eta''`): In 1895 DE (S. 21–26), Klein and :person:`Tägert <taegert>` use Gauss's primed period notation :math:`\eta_0, \eta_1` (:math:`8`-periods), :math:`\eta'_0, \eta'_1, (\eta'_0), (\eta'_1)` (:math:`4`-periods), and :math:`\eta''_0, \eta''_1` / :math:`C_1, \dots, C_8` (:math:`2`-periods). In 1897 EN (pp. 26–32), Beman and Smith introduce the cleaner unprimed alphabet :math:`x_1, x_2`, :math:`y_1, y_2, y_3, y_4` (with :math:`y_4 = (\eta'_0) > 0 > y_3 = (\eta'_1)`), and :math:`z_1, \dots, z_8`, naming the four quadratics :math:`(\xi), (\eta), (\eta'), (\zeta)`. Both systems are preserved side-by-side in our synchronized tracks and in :mod:`geometor.klein.heptadecagon`.
2. **Correction of the S. 29 Sign Misprint in 1895 DE:** On S. 24 of the 1895 Teubner edition, the first quadratic equation is derived correctly as :math:`\eta^2 + \eta - 4 = 0` (since :math:`\eta_0 + \eta_1 = -1` and :math:`\eta_0 \eta_1 = -4`), and S. 29 rightly connects :math:`+4` below with :math:`-4` above (:math:`q/p = -4/(-1) = +4`, :math:`4/p = -4`); however, the summary display at the top of S. 29 printed ``\eta^2 - \eta + 4 = 0`` by typographical slip. The 1897 English edition (p. 36) silently restores the exact equation :math:`(\xi): x^2 + x - 4 = 0`, which we likewise restore in the German track with this apparatus note.
3. **L. Gérard's 1896 Mascheroni Construction (§ 8 Footnote):** In October 1895 (DE S. 27 fn.), Klein remarked: *„Eine Construction des 17-Ecks nach Mascheroni nur mit dem Zirkel ist noch nicht versucht, obgleich sie jedenfalls möglich ist.“* Prompted directly by Klein's Göttingen Festschrift, Louis Gérard published the first pure-compass construction of the regular :math:`17`-gon within months (*Mathematische Annalen*, Vol. XLVIII, 1896, pp. 390–392), and Beman & Smith updated the 1897 English footnote (p. 34 fn.) accordingly!

Exact Symbolic Realization in ``geometor.klein.heptadecagon``
-------------------------------------------------------------

The function :func:`geometor.klein.heptadecagon.construct_gauss_17gon_periods` executes Klein's §§ 8–9 inside :class:`geometor.model.Model` (``auto_intersect=False``) backed by a dedicated exact polynomial-quotient arithmetic engine ``_K16Engine`` over :math:`\mathbb{Q}[t]/(M_8(t))` (:math:`M_8(t) = t^8 - 68t^6 + 1088t^4 - 5440t^2 + 4352`, minimal polynomial of :math:`R_1 = \sqrt{17 + 3\sqrt{17} - \sqrt{34 - 2\sqrt{17}} - 2\sqrt{34 + 2\sqrt{17}}}`):

* **Strict Poncelet–Steiner Purity (`len(model.circles) == 1`):** Only the single fixed circle :math:`C_0: x^2 + y(y - 2) = 0` is ever constructed in `model`. Even the final vertical chords through :math:`K_m = (\cos\frac{2m\pi}{17}, 1)` (which Klein § 9 describes simply as "erecting a perpendicular") are constructed **by pure straightedge alone** using Steiner's parallel-tangent harmonic bundle on :math:`C_0`, inscribing all **17 exact vertices** ``V0``..``V16`` with **zero** ``float`` or ``sp.Float`` coordinates!
* **Sister-Corpus Links (`geometor/pappus`, `geometor/petersen`, `geometor/lemoine`):** Klein's projective inversion :math:`x' = \frac{4}{x}` and harmonic center :math:`\left(0, \frac{2}{5}\right)` directly exemplify the cross-ratio and involution machinery of `geometor/pappus` (:cite:`Pappus, Book VII <pappus:collection>`), while the structural comparison of straightedge-only, compass-only (:cite:`Mascheroni, 1797 <mascheroni:1797>`), single-circle (:cite:`Steiner, 1833 <steiner:1833>`), and standard Euclidean constructions bridges directly to :person:`Julius Petersen's <petersen>` *Methods and Theories* (:cite:`1879 <petersen:1879>`) and :person:`Émile Lemoine's <lemoine>` *Géométrographie* (:cite:`1902 <lemoine:1902>`).

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: Felix Klein, *Vorträge über ausgewählte Fragen der Elementargeometrie*, ausgearbeitet von F. Tägert (Leipzig: B. G. Teubner, 1895; Bayerische Staatsbibliothek München, MDZ ``bsb11651203``).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - Page
     - Figures
     - Witness Notes & Archival Links
   * - `0031 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0031.png>`__
     - 19
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0031.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0031.notes.rst>`__)
   * - `0032 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0032.png>`__
     - 20
     - Fig. 3. (``0032.g1.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0032.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0032.notes.rst>`__)
   * - `0033 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0033.png>`__
     - 21
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0033.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0033.notes.rst>`__)
   * - `0034 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0034.png>`__
     - 22
     - Fig. 4. (``0034.g1.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0034.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0034.notes.rst>`__)
   * - `0035 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0035.png>`__
     - 23
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0035.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0035.notes.rst>`__)
   * - `0036 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0036.png>`__
     - 24
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0036.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0036.notes.rst>`__)
   * - `0037 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0037.png>`__
     - 25
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0037.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0037.notes.rst>`__)
   * - `0038 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0038.png>`__
     - 26
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0038.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0038.notes.rst>`__)
   * - `0039 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0039.png>`__
     - 27
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0039.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0039.notes.rst>`__)
   * - `0040 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0040.png>`__
     - 28
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0040.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0040.notes.rst>`__)
   * - `0041 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0041.png>`__
     - 29
     - Fig. 5. (``0041.g1.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0041.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0041.notes.rst>`__)
   * - `0042 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0042.png>`__
     - 30
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0042.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0042.notes.rst>`__)
   * - `0043 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0043.png>`__
     - 31
     - Fig. 6. (``0043.g1.svg``); Fig. 7. (``0043.g2.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0043.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0043.notes.rst>`__)
   * - `0044 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0044.png>`__
     - 32
     - Fig. 8. (``0044.g1.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0044.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0044.notes.rst>`__)
