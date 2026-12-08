:layout: book
:canonical_id: Note VI
:breadcrumb_title: Note VI
:order: 6
:folios: 0047, 0048, 0049
:page: 45–47
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes
:excerpt: Klein shows that an ambient projective metric founded on a quadric vanishes identically on the quadric itself, so inducing a constant- or zero-curvature metric on a quadric or in Plücker's line-space requires fixing an external point or a linear line complex.
:card_image: ../../../_static/figures/fig_cayley_klein_metric.svg
:media_style: vector

.. _ep-note_06-en:
.. _ep-note-06-en:
.. _ep-notes-note_06-en:

Note VI. Line Geometry as the Investigation of a Manifold of Constant Curvature
===============================================================================

.. rubric:: Felix Klein — *Erlangen Program* (GEOMETOR Semantic Translation from the 1872 Deichert Edition, pp. 45–47)

When we bring line geometry into connection with the projective metric in a fivefold extended :term:`manifold <manifold>`, we must keep in mind that in the straight lines we have before us only the elements at infinity of the manifold (in the sense of the metric). It therefore becomes necessary to consider what significance a projective metric has for its elements at infinity; and this may be set forth here at some length in order to remove difficulties that otherwise stand in the way of conceiving line geometry as a metric geometry. We attach these explanations to the intuitive example furnished by the projective metric founded upon a surface of the second degree.

Any two arbitrarily chosen points of space possess an absolute invariant with respect to the surface: their cross-ratio with the two points of intersection of their joining line with the surface. If, however, the two points move onto the surface, this cross-ratio becomes equal to zero independently of the position of the points—except in the case where the two points come to lie on a generator, where it becomes indeterminate. This is the only specialization that can arise in their mutual relation when they do not coincide, and we therefore have the theorem:

   *The projective metric that can be founded in space upon a surface of the second degree does not yet yield a metric for geometry on the surface.*

With this is connected the fact that through linear transformations of the surface into itself, any three points of the surface can be brought into coincidence with any three others\ [#ep_note_06_1]_.

If one wishes to have a metric **on** the surface itself, one must restrict the group of transformations, and this is achieved by holding fixed an arbitrary point of space (or its polar plane). Suppose first that this spatial point does not lie on the surface. Project the surface from that point onto a plane, so that a conic section appears as the outline curve (*Uebergangscurve*). Upon this conic section found a projective metric in the plane, which is then transferred back onto the surface\ [#ep_note_06_2]_. This is a genuine metric of constant curvature, and one thus has the theorem:

   *On the surface one obtains such a metric as soon as one holds fixed a point lying outside the surface.*

Correspondingly, one finds\ [#ep_note_06_3]_:

   *One obtains a metric of vanishing curvature on the surface when one chooses as the fixed point a point of the surface itself.*

For all these metrics on the surface, the generators of the surface are lines of vanishing length. The expression for the arc-element on the surface therefore differs for the various determinations only by a factor. There is no absolute arc-element on the surface. One can, however, speak of the angle that directions of displacement on the surface form with one another.

All these theorems and considerations can now be utilized directly for line geometry. For line-space itself there exists at first no genuine metric. Such a metric arises only when we hold fixed a linear complex—and specifically it receives constant or vanishing curvature according as the complex is a general one or a special one (a straight line). To the singling out of a complex is bound in particular the validity of an absolute arc-element as well. Independently of this, the directions of displacement to neighboring lines that intersect the given line have length zero, and one can also speak of an angle formed by any two directions of displacement with one another\ [#ep_note_06_4]_.

----

.. rubric:: Footnotes (1872 Edition)

.. [#ep_note_06_1] These relations change in ordinary metric geometry; for there two points at infinity indeed possess an absolute invariant. The contradiction one might find here when counting the linear transformations of the surface at infinity into itself is resolved by the fact that the translations and similarity transformations contained among them do not alter the region at infinity at all.
.. [#ep_note_06_2] Compare § 7 of the text.
.. [#ep_note_06_3] Compare § 4 of the text.
.. [#ep_note_06_4] Compare the paper: :cite:`*Ueber Liniengeometrie und metrische Geometrie*, *Math. Ann.* vol. V, p. 271 <klein:1872:linien>`.

.. toctree::
   :hidden:

   de
   haskell
   summary
   notes
