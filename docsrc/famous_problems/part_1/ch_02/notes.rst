:layout: book
:type: notes
:canonical_id: Ch. II (Notes)
:breadcrumb_title: Notes
:order: 2
:folios: 0022, 0023, 0024
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_1-ch_02-notes:
.. _fp-part1-ch_02-notes:
.. _fp-ch_02-notes:
.. _fp-part1-ch2-delian-trisection-notes:

Part I, Chapter II — Critical & Symbolic Notes
==============================================

.. rubric:: Klein's Monodromy Method vs. Wantzel's Real Cubic :math:`4u^3 - 3u = \cos\varphi`

Function-Theoretic Monodromy vs. Real Trigonometric Cubics
----------------------------------------------------------

Characteristically for the author of *Lectures on the Icosahedron* (1884) and the *Erlangen Program*, :person:`Klein <klein>` proves the impossibility of angle trisection in § 3 via **Riemann-surface monodromy**: as :math:`z = e^{i\varphi}` winds once around the unit circle, the algebraic function :math:`z^{1/3}` undergoes a 3-cycle :math:`(x_1\; x_2\; x_3)`, immediately proving irreducibility over :math:`\mathbb{C}(\cos\varphi, \sin\varphi)` without computing a single trigonometric identity!

To complement Klein's generic function-field proof with :person:`Wantzel's <wantzel>` (:cite:`1837 <wantzel:1837>`) concrete **numerical** counterexample over :math:`\mathbb{Q}`, apply the triple-angle cosine identity :math:`\cos\varphi = 4\cos^3(\varphi/3) - 3\cos(\varphi/3)` at :math:`\varphi = \frac{\pi}{3} = 60^\circ` (:math:`\cos 60^\circ = \frac{1}{2}`). Setting :math:`u = 2\cos 20^\circ` yields

.. math::

   u^3 - 3u - 1 = 0 \qquad \left(\text{equivalently } 8\cos^3 20^\circ - 6\cos 20^\circ - 1 = 0\right).

By the Rational Root Theorem, the only candidate rational roots of :math:`u^3 - 3u - 1 = 0` are :math:`u = \pm 1`, neither of which vanishes (:math:`(\pm 1)^3 - 3(\pm 1) - 1 \in \{-3, +1\}`). Hence :math:`u^3 - 3u - 1` is irreducible over :math:`\mathbb{Q}` of degree :math:`3 \neq 2^h`, proving that **even the specific constructible angle** :math:`60^\circ` **cannot be trisected with straightedge and compasses**. Both `x**3 - 2` and `u**3 - 3*u - 1` are verified symbolically in :func:`geometor.klein.constructibility.analyze_constructibility`.

Cross-Corpus Links in GEOMETOR
------------------------------

* **Pappus's Plane, Solid, and Linear Classification (`geometor/pappus`):** In :cite:`*Synagoge* Books III & IV <pappus:collection>`, :person:`Pappus <pappus>` reproved the failure of planar geometers who tried to solve *solid* problems (cube duplication and angle trisection) by *plane* loci (lines and circles) instead of conic sections. Klein's Chapter II supplies the exact algebraic proof that Pappus's ancient intuition lacked (and :ref:`Chapter V <fp-part1-ch5-higher-constructions-en>` exhibits the exact conic and conchoid/cissoid constructions).
* **Euclid's Angle Bisection vs. Trisection (`geometor/euclid`):** Compare quadratic angle bisection (:cite:`*Elements* I.9 <euclid:elements>`, solving :math:`2\cos^2(\varphi/2) - 1 = \cos\varphi` of degree :math:`2^1`) with cubic trisection of degree :math:`3`.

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
   * - `0022 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0022.png>`__
     - 10
     - —
     - Part I Ch. I Arts. 13–15 conclusion and Ch. II opening (Delian problem & trisection). Verbatim German folio transcription pending manual vetting in publish folio. (*folio pending manual review* · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0022.notes.rst>`__)
   * - `0023 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0023.png>`__
     - 11
     - Fig. 1. (``0023.g1.svg``)
     - Part I Ch. II Arts. 2–3a with calibrated Fig. 1 (0023.g1.svg). Verbatim German folio transcription pending manual vetting in publish folio. (*folio pending manual review* · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0023.notes.rst>`__)
   * - `0024 <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0024.png>`__
     - 12
     - Fig. 2. (``0024.g1.svg``)
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0024.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/famous_problems/folios/0024.notes.rst>`__)
