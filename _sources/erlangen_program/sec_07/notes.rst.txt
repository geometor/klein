:layout: book
:type: notes
:canonical_id: § 7 (Notes)
:breadcrumb_title: Notes
:order: 8
:folios: 0025, 0026, 0027, 0028, 0029, 0030
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes

.. _ep-sec_07-notes:
.. _ep-sec-07-notes:

§ 7 — Notes
===========

.. rubric:: Pentaspherical Coordinates, Lie Line-Sphere Duality, and 1872 vs. 1893 Collation

Lie's Line-Sphere Transformation & Pentaspherical Coordinates
-------------------------------------------------------------

In § 7 (1872 pp. 23–28, folios ``0025``–``0030``), Klein celebrates :person:`Sophus Lie's <lie>` discovery (:cite:`*Math. Ann.* 5, 1872 <lie:1872>`) that line geometry in :math:`\mathbb{P}^3` and :term:`Lie's sphere geometry <lie-sphere-geometry>` in :math:`\mathbb{R}^3` are isomorphic manifestations of the same six-variable quadratic projective geometry:

* **Pentaspherical Coordinates:** A sphere of radius :math:`R` and center :math:`(x_0, y_0, z_0)` is represented by five homogeneous coordinates :math:`\left(x_0 : y_0 : z_0 : \frac{x_0^2 + y_0^2 + z_0^2 - R^2 - 1}{2} : \frac{x_0^2 + y_0^2 + z_0^2 - R^2 + 1}{2i}\right)`, with a sixth coordinate encoding the signed radius :math:`i R` to embed oriented spheres onto a smooth quadric in :math:`\mathbb{P}^5`.
* **Lie Contact Duality:** Under Lie's line-to-sphere correspondence, straight lines in :math:`\mathbb{P}^3` map to oriented spheres in :math:`\mathbb{R}^3`, and intersecting lines map to mutually tangent oriented spheres—turning Plücker's projective line geometry into a group of :term:`contact-transformations <contact-transformation>` governing surface curvature and asymptotic/curvature lines.

Philological Collation (1872 Deichert vs. 1893 Haskell)
-------------------------------------------------------

* **1893 Analytic Formula Footnote (1893 fn. 31, absent in 1872):**
  On p. 27 (folio ``0029``), the 1872 edition describes the circle-transformation group purely synthetically through projective angle measurement relative to the sphere. In 1893 (fn. 31), Klein added a substantial bracketed footnote introducing tetracyclic coordinates :math:`x_1^2 + x_2^2 + x_3^2 + x_4^2 = 0`, the planar circle equation :math:`u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4 = 0`, and the fifth oriented-radius coordinate :math:`i u_5 = \sqrt{u_1^2 + u_2^2 + u_3^2 + u_4^2}` to express Lie's planar circle group explicitly as orthogonal linear transformations preserving :math:`\sum_{k=1}^5 u_k^2 = 0`.
* **1872 Grammar Slip & Anonymous Theorem Citation (p. 26, folio ``0028``):**
  Paragraph 2 on p. 26 prints *„gilt es zunächst die Frage nach der Art der bez. Transformationsgruppe erledigen.“* (omitting *„zu“* before *„erledigen“*, preserved verbatim on the German witness track). In footnote 1 on the same page, the 1872 text states the higher-dimensional conformal rigidity theorem anonymously (*„erhält man den bekannten Satz“*), where :person:`Haskell <haskell>`'s 1893 edition supplies ``(Liouville)`` explicitly.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0025``–``0030`` (pp. 23–28) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/klein/tree/main/resources/erlangen_program/folios>`_ · `Edit this unit <https://github.com/geometor/klein/tree/main/docsrc/erlangen_program/sec_07>`_.
