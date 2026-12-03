:layout: book
:type: notes
:canonical_id: Note VII (Notes)
:breadcrumb_title: Notes
:order: 7
:folios: 0049, 0050
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes

.. _ep-note_07-notes:
.. _ep-note-07-notes:
.. _ep-notes-note_07-notes:

Note VII: Spherical Binary Forms & Resolvent Symmetries — Critical Notes
========================================================================

.. rubric:: Binary Forms on the Riemann Sphere, Quartic Resolvent Constructibility, and 1872 vs. 1893 Collation

Note VII & Quartic Resolvent Constructibility
---------------------------------------------

Klein's tetrahedral configuration :math:`(x,y,z), (x,-y,-z), (-x,y,-z), (-x,-y,z)` on the Riemann sphere in **Note VII** (1872 pp. 47–48, folios ``0049``–``0050``) gives the geometric heart of ``geometor.klein.constructibility.cubic_resolvent``: the Klein four-group :math:`V_4 = \{1, R_x, R_y, R_z\} \triangleleft S_4` of :math:`180^\circ` rotations around the three coordinate axes :math:`OX, OY, OZ` preserves the four vertices of every tetrahedron in the syzygetic pencil :math:`i H + \lambda j f`, while the quotient group :math:`S_4 / V_4 \cong S_3` permutes the three coordinate axes (the six octahedral vertices of :math:`T`). Consequently, solving a quartic equation reduces to solving the degree-:math:`3` resolvent for the three pairs of opposite edge midpoints—which is constructible by straightedge and compasses **if and only if** that cubic resolvent splits over :math:`\mathbb{Q}` (as verified in :mod:`geometor.klein.constructibility` for :math:`x^4 - 2` vs. :math:`x^4 - x - 1`).

Philological Collation (1872 Deichert vs. 1893 Haskell)
-------------------------------------------------------

* **1893 Beltrami Citation (p. 47, folio ``0049``):**
  At the close of paragraph 2 on p. 47, the 1872 edition stops at *„gibt es zweifach unendlich viele derselben.“* The parenthetical reference to :person:`Beltrami <beltrami>` (*Memorie dell' Accademia di Bologna*, 1870) was inserted in 1893.
* **Latitude/Longitude Tabular Schema (p. 47, folio ``0049``):**
  The 1872 Deichert edition displays the six spherical points of :math:`Q^2 + \lambda R f^2` as a two-row, six-column vertical-ruled array (latitude row above longitude row, without degree signs on ``120`` and ``240``), whereas :person:`Haskell <haskell>`'s 1893 English version retypesets them as six inline ordered pairs with explicit degree symbols.
* **Closing Dateline (p. 48, folio ``0050``):**
  The 1872 pamphlet concludes with *„*Erlangen* im October 1872.“* above a centered closing rule, marking Klein's formal entry into the Erlangen Philosophical Faculty and Senate.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: Felix Klein, *Vergleichende Betrachtungen über neuere geometrische Forschungen* (Erlangen: Verlag von Andreas Deichert, 1872; Bayerische Staatsbibliothek München, MDZ ``bsb11112449``).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - Page
     - Figures
     - Witness Notes & Archival Links
   * - `0049 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0049.png>`__
     - 47
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0049.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0049.notes.rst>`__)
   * - `0050 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0050.png>`__
     - 48
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0050.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0050.notes.rst>`__)
