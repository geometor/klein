:layout: book
:type: notes
:canonical_id: § 5 (Notes)
:breadcrumb_title: Notes
:order: 6
:folios: 0018, 0019, 0020, 0021, 0022
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes

.. _ep-sec_05-notes:
.. _ep-sec-05-notes:

§ 5 — Notes
===========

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

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0018``–``0022`` (pp. 16–20) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/klein/tree/main/resources/erlangen_program/folios>`_ · `Edit this unit <https://github.com/geometor/klein/tree/main/docsrc/erlangen_program/sec_05>`_.
