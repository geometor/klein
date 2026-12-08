:layout: book
:canonical_id: Note VII
:breadcrumb_title: Note VII
:order: 7
:folios: 0049, 0050
:page: 47–48
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes
:excerpt: Klein visualizes the invariant and covariant systems of binary cubics and quartics on the Riemann sphere, exhibiting the octahedral axes of the sextic covariant T as the bisectors of the opposite edges of symmetric quartic tetrahedra.
:card_image: ../../../_static/figures/fig_cayley_klein_metric.svg
:media_style: vector

.. _ep-note_07-en:
.. _ep-note-07-en:
.. _ep-notes-note_07-en:

Note VII. On the Interpretation of Binary Forms
===============================================

.. rubric:: Felix Klein — *Erlangen Program* (GEOMETOR Semantic Translation from the 1872 Deichert Edition, pp. 47–48)

Let us recall here the transparent geometric form that can be imparted to the systems of forms of the cubic and biquadratic binary form on the basis of the interpretation of :math:`x + iy` on the spherical surface.

A cubic binary form :math:`f` possesses a cubic covariant :math:`Q`, a quadratic covariant :math:`\Delta`, and an invariant :math:`R`\ [#ep_note_07_1]_. From :math:`f` and :math:`Q` is composed a whole series of covariants of the sixth degree

.. math::

   Q^2 + \lambda \cdot Rf^2,

among which :math:`\Delta^3` is also contained. One can show\ [#ep_note_07_2]_ that every covariant of the cubic form must decompose into such groups of six points. Insofar as :math:`\lambda` can assume complex values, there are doubly infinitely many of them.

The entire system of forms thus circumscribed can now be represented on the sphere as follows. By a suitable linear transformation of the sphere into itself, bring the three points representing :math:`f` into three equidistant points of a great circle. Let this circle be designated as the equator; on it the three points :math:`f` have geographic longitudes :math:`0^\circ, 120^\circ, 240^\circ`. Then :math:`Q` is represented by the points of the equator with longitudes :math:`60^\circ, 180^\circ, 300^\circ`, and :math:`\Delta` by the two poles. Every form :math:`Q^2 + \lambda Rf^2` is represented by six points whose geographic latitude and longitude—with :math:`\alpha` and :math:`\beta` denoting arbitrary numbers—are contained in the following schema:

.. math::

   \begin{array}{c|c|c|c|c|c|}
   \alpha & \alpha & \alpha & -\alpha & -\alpha & -\alpha \\
   \beta & 120+\beta & 240+\beta & -\beta & 120-\beta & 240-\beta
   \end{array}

Tracing these point-systems on the sphere, it is interesting to see how :math:`f` and :math:`Q` arise from them counted twice, and :math:`\Delta` counted three times.

A biquadratic form :math:`f` possesses a biquadratic covariant :math:`H`, a covariant of the sixth degree :math:`T`, and two invariants :math:`i` and :math:`j`. Especially noteworthy is the pencil of biquadratic forms :math:`iH + \lambda jf`, all of which belong to the same :math:`T`, and among which the three quadratic factors into which :math:`T` can be decomposed are contained counted twice.

Now lay through the center of the sphere three mutually perpendicular axes :math:`OX, OY, OZ`. Their six points of intersection with the sphere form the covariant :math:`T`. The four points of a quadruple :math:`iH + \lambda jf`—where :math:`x, y, z` denote the coordinates of an arbitrary point of the sphere—are represented by the schema

.. math::

   \begin{array}{rrr}
    x, &  y, &  z, \\
    x, & -y, & -z, \\
   -x, &  y, & -z, \\
   -x, & -y, &  z
   \end{array}

The four points always form the vertices of a symmetric tetrahedron whose opposite edges are bisected by the axes of the coordinate system—whereby the role that :math:`T` plays in the theory of biquadratic equations as the resolvent of :math:`iH + \lambda jf` is characterized.

*Erlangen*, October 1872.

----

.. rubric:: Footnotes (1872 Edition)

.. [#ep_note_07_1] Compare on this point the relevant sections of :person:`Clebsch <clebsch>`: *Theorie der binären Formen*.
.. [#ep_note_07_2] By considering the linear transformations of :math:`f` into itself; compare *Math. Ann.*, vol. IV, p. 352.

.. toctree::
   :hidden:

   de
   haskell
   summary
   notes
