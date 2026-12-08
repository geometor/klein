:layout: book
:canonical_id: § 9
:breadcrumb_title: § 9
:order: 10
:folios: 0034, 0035, 0036, 0037, 0038
:page: 32–36
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes
:excerpt: Klein presents Sophus Lie's group of all contact-transformations on the five-dimensional manifold of surface-elements preserving the Pfaffian incidence relation dz - p dx - q dy = 0, and unifies contact, point, and projective groups via united consecutive elements.
:card_image: ../../_static/figures/fig_cayley_klein_metric.svg
:media_style: vector

.. _ep-sec_09-en:
.. _ep-sec-09-en:

§ 9. On the Group of All Contact-Transformations
================================================

.. rubric:: Felix Klein — *Erlangen Program* (GEOMETOR Semantic Translation from the 1872 Deichert Edition, pp. 32–36)

Although :term:`contact-transformations <contact-transformation>` have long been considered in individual cases, and Jacobi already made use of the most general contact-transformations in analytic investigations, they were first brought into living geometric intuition through recent works of :person:`Lie <lie>`\ [#ep_sec_09_1]_. It is therefore hardly superfluous to set forth explicitly here what a contact-transformation is, restricting ourselves, as always, to point-space with its three dimensions.

By a contact-transformation one is to understand, analytically speaking, any substitution that expresses the variable values :math:`x, y, z` and their partial differential quotients :math:`\frac{dz}{dx} = p, \frac{dz}{dy} = q` in terms of new values :math:`x', y', z', p', q'`. Clearly, surfaces in contact pass thereby in general again into surfaces in contact, which justifies the name contact-transformation. Starting from the point as :term:`space-element <space-element>`, contact-transformations fall into three classes: those that assign points again to the triply infinitely many points—these are the point-transformations just considered—those that carry them into curves, and finally those that carry them into surfaces. One should not regard this division as an essential one, insofar as upon employing other triply infinitely many space-elements, say planes, a division into three groups again occurs, yet one that does not coincide with the division arising when points are taken as the basis.

If we apply all contact-transformations to a point, it passes into the totality of all points, curves, and surfaces. Only in their totality, then, do points, curves, and surfaces form a :term:`body <body-group>` of our group. From this one may draw the general rule that the formal treatment of a problem in the sense of all contact-transformations (for instance, the theory of partial differential equations to be presented next) must become incomplete as soon as one operates with point- (or plane-) coordinates, precisely because the underlying space-elements do not form a body.

Introducing all individuals contained in that body as space-elements is not feasible, however, if one wishes to remain in connection with ordinary methods, since their number is infinitely-fold infinite. Herein lies the necessity, in these considerations, of introducing as *space-element* neither the point, nor the curve, nor the surface, but the *surface-element*—that is, the system of values :math:`x, y, z, p, q`. Under every contact-transformation each surface-element yields a new one; the quintuply infinitely many surface-elements therefore form a body.

From this standpoint one must regard point, curve, and surface uniformly as aggregates of surface-elements—specifically, of doubly infinitely many. For the surface is covered by :math:`\infty^2` elements, the curve is touched by just as many, and :math:`\infty^2` pass through the point. Yet these doubly infinite aggregates of elements share a further characteristic property. Let us designate as the *united position* (*vereinigte Lage*) of two consecutive surface-elements :math:`x, y, z, p, q` and :math:`x + dx, y + dy, z + dz, p + dp, q + dq` the relation represented by

.. math::

   dz - p\,dx - q\,dy = 0.

Thus point, curve, and surface are alike *doubly infinite manifolds of elements, each of which lies in united position with the singly infinitely many elements neighboring it.* By this, point, curve, and surface are jointly characterized, and so must they also be represented analytically whenever one wishes to take the group of contact-transformations as the basis.

The united position of consecutive elements is an invariant relation under any contact-transformation. Conversely, however, contact-transformations may also be defined as *those substitutions of the five variables* :math:`x, y, z, p, q` *by virtue of which the relation* :math:`dz - p\,dx - q\,dy = 0` *is carried into itself.* In these investigations, therefore, space is to be regarded as a :term:`manifold <manifold>` of five dimensions, and this manifold is to be treated by taking as its group the totality of all transformations of the variables that leave a specific relation between the differentials unaltered.

The primary objects of investigation become those manifolds represented by one or more equations between the variables—that is, *partial differential equations of the first order and their systems.* A principal question becomes how to single out from the manifolds of elements satisfying given equations singly or doubly infinite series of elements, each of which lies in united position with a neighboring one. To such a question reduces, for example, the task of solving a partial differential equation of the first order. One is to single out—so the problem may be formulated—from the quadruply infinitely many elements satisfying the equation all doubly infinite manifolds of the stated kind. In particular, the problem of the complete solution now assumes the precise form: to decompose the quadruply infinitely many elements satisfying the equation in one way into doubly infinitely many manifolds of this kind.

It cannot be my intention here to pursue this consideration of partial differential equations further; on this point I refer to the cited works of :person:`Lie <lie>`. Let it only be emphasized further that from the standpoint of contact-transformations a partial differential equation of the first order has no invariant, that every such equation can be carried into any other, and that consequently linear equations in particular are not distinguished in any way. Distinctions enter only when one returns to the standpoint of point-transformations.

The groups of contact-transformations, of point-transformations, and finally of projective transformations can be characterized in a unified manner that I do not wish to pass over here\ [#ep_sec_09_2]_. Contact-transformations have already been defined as those transformations under which the united position of consecutive surface-elements is preserved. Point-transformations, by contrast, have the characteristic property of converting consecutive line-elements lying in united position again into like ones; finally, linear and dualistic transformations preserve the united position of consecutive connex-elements. By a connex-element I understand the union of a surface-element with a line-element contained in it; consecutive connex-elements are called united in position when not only the point but also the line-element of the one is contained in the surface-element of the other. The designation *connex-element* (which, moreover, is provisional) refers to the configurations recently introduced into geometry by :person:`Clebsch <clebsch>`\ [#ep_sec_09_3]_, represented by an equation containing simultaneously a series of point-coordinates, a series of plane-coordinates, and a series of line-coordinates, whose analogues in the plane Clebsch designates as *connexes*.

----

.. rubric:: Footnotes (1872 Edition)

.. [#ep_sec_09_1] Compare especially the already cited work: :cite:`*Ueber partielle Differentialgleichungen und Complexe*, *Math. Ann.* V <lie:1872>`. The expositions given in the text concerning partial differential equations I have drawn essentially from oral communications of :person:`Lie <lie>`; compare his note: *Zur Theorie partieller Differentialgleichungen*, *Göttinger Nachrichten*, Oct. 1872.
.. [#ep_sec_09_2] I owe these definitions to a remark of :person:`Lie <lie>`.
.. [#ep_sec_09_3] *Göttinger Abhandlungen*, 1872 (vol. 17): *Ueber eine Fundamentalaufgabe der Invariantentheorie*, and especially *Göttinger Nachrichten*, 1872, No. 22: *Ueber ein neues Grundgebilde der analytischen Geometrie der Ebene*.

.. toctree::
   :hidden:

   de
   haskell
   summary
   notes
