:layout: book
:type: notes
:canonical_id: Ch. III (Notes)
:breadcrumb_title: Notes
:order: 3
:folios: 0059, 0060, 0061, 0062, 0063, 0064, 0065
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_2-ch_03-notes:
.. _fp-part2-ch_03-notes:
.. _fp-part2-ch3-hermite-e-notes:

Part II, Chapter III — Critical & Symbolic Notes
================================================

.. rubric:: Equivalence of Hilbert's Gamma Integral and Gordan's Umbral Calculus, and Exact Verification

Mathematical & Symbolic Commentary
----------------------------------

* **Why Gordan's Symbol** :math:`h^r = r!` **Replaces Hilbert's Integral**: In :person:`Hilbert's <hilbert>` 1893 note (*Göttinger Nachrichten*), the multiplier :math:`M` was defined as the improper integral :math:`I = \int_0^\infty \varphi(z) e^{-z}\,dz`, and multiplying by :math:`e^k` split :math:`\int_0^\infty \varphi(z) e^{k-z}\,dz` at :math:`z = k` into :math:`\int_k^\infty = \int_0^\infty \varphi(h + k) e^{-h}\,dh` (an integer divisible by :math:`p`) plus the finite segment :math:`e^k \int_0^k \varphi(z) e^{-z}\,dz` (which shrinks to :math:`0` as :math:`p \to \infty`). :person:`Gordan <gordan>` (:cite:`1893 <gordan:1893>`) observed that the linear functional :math:`\mathcal{L}(z^r) = \int_0^\infty z^r e^{-z}\,dz = r!` acts purely algebraically on polynomials, and that the series identity :math:`e^k \cdot r! = (h + k)^r + k^r \sum_{m=1}^\infty \frac{k^m}{(r+1)\cdots(r+m)}` reproduces the exact same integer-plus-tail decomposition without a single integral sign!
* **Handling** :math:`C_0 = 0` **Without Loss of Generality**: If an assumed integer relation :math:`\sum_{k=m}^n C_k e^k = 0` has :math:`C_0 = \dots = C_{m-1} = 0` with :math:`C_m \neq 0`, dividing through by the non-zero real number :math:`e^m` immediately restores a relation of lower degree :math:`n - m` with non-zero constant term :math:`C'_0 = C_m \neq 0`.
* **Symbolic Transcendence Diagnostics in ``geometor.klein.constructibility``:** Passing ``sp.E`` (or rational/polynomial combinations such as ``2*sp.E + 1``) to :func:`geometor.klein.constructibility.analyze_constructibility` classifies it directly under ``kind="transcendental"`` with locus ``Famous Problems, Part II, Ch. III (§§ 1–3)`` and obstruction citing :person:`Hermite's <hermite>` Theorem (1873).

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
   * - `0059 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0059.png>`__
     - 47
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0059.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0059.notes.rst>`__)
   * - `0060 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0060.png>`__
     - 48
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0060.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0060.notes.rst>`__)
   * - `0061 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0061.png>`__
     - 49
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0061.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0061.notes.rst>`__)
   * - `0062 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0062.png>`__
     - 50
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0062.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0062.notes.rst>`__)
   * - `0063 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0063.png>`__
     - 51
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0063.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0063.notes.rst>`__)
   * - `0064 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0064.png>`__
     - 52
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0064.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0064.notes.rst>`__)
   * - `0065 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0065.png>`__
     - 53
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0065.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0065.notes.rst>`__)
