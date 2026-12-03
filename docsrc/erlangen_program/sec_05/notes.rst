:layout: book
:type: notes
:canonical_id: § 5 (Notes)
:breadcrumb_title: Notes
:order: 6
:folios: 0018, 0019, 0020, 0021, 0022
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes

.. _ep-sec_05-notes:
.. _ep-sec-05-notes:

§ 5: Choice of Space-Element & Plücker Quadric — Critical & Symbolic Notes
==========================================================================

.. rubric:: Plücker's Line Geometry, the Klein Quadric in :math:`\mathbb{P}^5`, and Dedekind Bodies

The Plücker–Klein Quadric in :math:`\mathbb{P}^5`
-------------------------------------------------

* :math:`\operatorname{PGL}_4(\mathbb{C}) \rtimes \mathbb{Z}_2 \;\cong\; \operatorname{PO}_6(\mathbb{C})` (**The Plücker–Klein Quadric**):
  Representing a line joining :math:`X = (x_0 : x_1 : x_2 : x_3)` and :math:`Y = (y_0 : y_1 : y_2 : y_3)` in :math:`\mathbb{P}^3` by its six :math:`2 \times 2` Plücker determinants :math:`p_{ij} = x_i y_j - x_j y_i` embeds the Grassmannian :math:`\operatorname{Gr}(2, 4)` as the smooth :math:`4`-dimensional quadric

  .. math::

     \Omega_{\text{Plücker}}(p) \;=\; p_{01} p_{23} + p_{02} p_{31} + p_{03} p_{12} \;=\; 0 \quad \subset \mathbb{P}^5,

  where spatial collineations and dualities correspond to the two connected components of orthogonal transformations preserving :math:`\Omega_{\text{Plücker}} = 0`.

Philological Collation (1872 Deichert vs. 1893 Haskell)
-------------------------------------------------------

* **1893 Addition on Normal Subgroups and Faithful Orbits (1893 fn. 23, absent in 1872):**
  In § 5 (1872 pp. 19–20, folios ``0021``–``0022``), Klein defines a :term:`body <body-group>` (*Körper*, modern *homogeneous space* :math:`G / H`) as the orbit of a geometric element under :math:`G`, borrowing *Dedekind*'s algebraic term from the second edition of Dirichlet's *Vorlesungen* (a footnote that spans across pages 19–20 in the 1872 printing). In 1893, Klein added Footnote 23 pointing out that if the stabilizer :math:`H = \operatorname{Stab}_G(x_0)` contains a nontrivial *self-conjugate* (normal) subgroup :math:`N \triangleleft G`, then :math:`N` acts trivially on *every* element :math:`g \cdot x_0` of the orbit (:math:`N \subset g H g^{-1}`), so the orbit represents only the quotient group :math:`G / N` rather than :math:`G` faithfully. For instance, points at infinity fail to represent translations inside the affine or Euclidean group because translations act trivially on the plane at infinity.
* **Parenthetical Citations in 1893:**
  On p. 18 (folio ``0020``), the 1872 text refers simply to *"wie in der Liniengeometrie geschieht"* ("as is done in line geometry") and to Klein's forthcoming *Math. Annalen* vol. VI paper :cite:`*Über die sogenannte Nicht-Euklidische Geometrie* <klein:1871:noneuclid>` (compare :ref:`Euclid's Parallel Postulate <euclid:i.post.5>`); :person:`Haskell <haskell>`'s 1893 translation supplies ``(Plücker)`` in parentheses and updates the citation to the published 1873 volume.

Cross-Corpus Links in GEOMETOR
------------------------------

* **Bertrand Russell on Dimension & Space-Elements (``geometor/bertrand-russell``):** In :cite:`*An Essay on the Foundations of Geometry* (1897) <russell:1897>`, :person:`Russell <russell>` directly engages Klein's § 5 thesis that dimensionality is relative to the chosen :term:`space-element <space-element>` (*Raumelement*).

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
   * - `0018 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0018.png>`__
     - 16
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0018.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0018.notes.rst>`__)
   * - `0019 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0019.png>`__
     - 17
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0019.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0019.notes.rst>`__)
   * - `0020 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0020.png>`__
     - 18
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0020.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0020.notes.rst>`__)
   * - `0021 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0021.png>`__
     - 19
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0021.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0021.notes.rst>`__)
   * - `0022 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0022.png>`__
     - 20
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0022.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0022.notes.rst>`__)
