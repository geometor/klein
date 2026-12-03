:layout: book
:canonical_id: § 4
:breadcrumb_title: § 4
:order: 5
:folios: 0015, 0016, 0017
:page: 13–15
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes
:excerpt: Klein formulates the general principle of transference under bijective representation, proving the structural equivalence of binary invariant theory with projective conic geometry and of elementary plane geometry with projective geometry on a punctured quadric surface.
:card_image: ../_static/figures/fig_cayley_klein_metric.svg
:media_style: vector

.. _ep-sec_04-en:
.. _ep-sec-04-en:

§ 4. Transference Through Representation (*Abbildung*)
======================================================

.. rubric:: Felix Klein — *Erlangen Program* (GEOMETOR Semantic Translation from the 1872 Deichert Edition, pp. 13–15)

Before we proceed further in discussing the geometric methods that take their place beside elementary and projective geometry, let us develop in general terms certain considerations that will recur continually in what follows, and for which the subjects already touched upon supply ample examples. The present section and the next are devoted to these discussions.

Suppose one has investigated a :term:`manifold <manifold>` :math:`A` on the basis of a group :math:`B`. If one then carries :math:`A` over by some transformation into another manifold :math:`A'`, the group :math:`B` of changes that transformed :math:`A` into itself becomes a group :math:`B'` whose transformations act upon :math:`A'`. It is then a self-evident :term:`principle <transference-principle>` that *the mode of treating* :math:`A` *on the basis of* :math:`B` *yields the mode of treating* :math:`A'` *on the basis of* :math:`B'`—that is, every property possessed by a configuration contained in :math:`A` with respect to the group :math:`B` yields a property of the corresponding configuration in :math:`A'` with respect to the group :math:`B'`.

Let :math:`A`, for example, denote a straight line, and :math:`B` the :math:`\infty^3` linear transformations that carry it into itself. The mode of treating :math:`A` is then precisely what modern algebra designates as the theory of binary forms. Now one can place the straight line in correspondence with a conic section :math:`A'` in the plane by projection from a point of the conic. As is easily shown, the linear transformations :math:`B` of the straight line into itself then pass into the linear transformations :math:`B'` of the conic into itself—that is, those changes of the conic bound up with the linear transformations of the plane that carry the conic into itself.

By the principle of § 2\ [#ep_sec_04_1]_, however, it is one and the same thing to inquire into the geometry on a conic section when one conceives the conic as fixed and attends only to those linear transformations of the plane that carry it into itself, or to study the geometry on the conic while considering all linear transformations of the plane and allowing the conic to vary along with them. The properties we discerned in point-systems on the conic are therefore projective in the ordinary sense. Combining this reflection with the result just derived gives:

   *The theory of binary forms and the projective geometry of point-systems on a conic section are one and the same; that is, to every binary theorem corresponds a theorem on such point-systems, and conversely.*\ [#ep_sec_04_2]_

Another example well suited to illustrate this kind of consideration is the following. When one connects a quadric surface with a plane by stereographic projection, a single fundamental point appears on the surface—the center of projection—while two appear in the plane: the images of the generators passing through the center of projection. One sees at once that the linear transformations of the plane leaving its two fundamental points unaltered pass under the representation (*Abbildung*) into linear transformations of the quadric surface into itself, yet only into those leaving the center of projection unaltered. By linear transformations of the surface into itself are meant those changes the surface undergoes when one performs linear spatial transformations bringing the surface into coincidence with itself. Accordingly, the projective investigation of a plane with two of its points distinguished and the projective investigation of a quadric surface with one of its points distinguished are identical. Now, insofar as imaginary elements are taken into account, the former is nothing other than the investigation of the plane in the sense of elementary geometry; for the :term:`principal group <principal-group>` of planar transformations consists precisely of those linear transformations that leave a pair of points (the circular points at infinity) unaltered. We therefore finally obtain:

   *Elementary plane geometry and the projective investigation of a quadric surface with one of its points adjoined are one and the same.*

These examples could be multiplied at pleasure\ [#ep_sec_04_3]_; the two developed here have been chosen because we shall have occasion to return to them in what follows.

----

.. rubric:: Footnotes (1872 Edition)

.. [#ep_sec_04_1] If one likes, the principle is applied here in a somewhat extended form.
.. [#ep_sec_04_2] Instead of the conic section in the plane, one may with equal success introduce a twisted cubic curve in space, and indeed set up something corresponding in :math:`n` dimensions.
.. [#ep_sec_04_3] For other examples, and in particular for the extensions to higher dimensions of which those cited are capable, I refer to the corresponding discussions in a paper of mine, :cite:`*Über Liniengeometrie und metrische Geometrie*, *Math. Annalen*, vol. V, 2 <klein:1872:linien>`, as well as to the works of :person:`Lie <lie>` to be cited presently.

.. toctree::
   :hidden:

   de
   haskell
   summary
   notes
