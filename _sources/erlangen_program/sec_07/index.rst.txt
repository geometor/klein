:layout: book
:canonical_id: § 7
:breadcrumb_title: § 7
:order: 8
:folios: 0025, 0026, 0027, 0028, 0029, 0030
:page: 23–28
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes
:excerpt: Klein extends planar reciprocal-radii geometry via stereographic sphere-plane duality in two directions—to projective circle geometry and to Lie's contact-preserving circle and sphere geometry.
:card_image: ../../_static/figures/fig_cayley_klein_metric.svg
:media_style: vector

.. _ep-sec_07-en:
.. _ep-sec-07-en:

§ 7. Extensions of the Foregoing. Lie's Sphere Geometry
=======================================================

.. rubric:: Felix Klein — *Erlangen Program* (GEOMETOR Semantic Translation from the 1872 Deichert Edition, pp. 23–28)

Certain extensions can be joined onto the theory of binary forms, the geometry of reciprocal radii, and line geometry—which in the foregoing appeared coordinated and distinguished only by the number of variables—and these shall now be set forth. On the one hand, they are meant to illustrate by new examples the thought that the group determining the mode of treatment of given domains may be enlarged at pleasure; on the other hand, however, it was especially my intention to exhibit the relation to the considerations presented here of certain investigations that :person:`Lie <lie>` has set down in a recent memoir\ [#ep_sec_07_1]_. The path by which we arrive here at :term:`Lie's sphere geometry <lie-sphere-geometry>` diverges from that taken by Lie insofar as Lie starts from concepts of line geometry, whereas we—in order to stay closer to ordinary geometric intuition and maintain continuity with what precedes—assume a smaller number of variables in the corresponding expositions. As Lie himself has already emphasized (*Göttinger Nachrichten*, 1871, Nos. 7, 22), these considerations are independent of the number of variables. They belong to that great circle of investigations concerned with the projective study of quadratic equations in arbitrarily many variables—investigations we have already touched upon several times and shall meet again repeatedly (compare § 10 and elsewhere).

I begin from the connection established between the real plane and the spherical surface through stereographic projection. Already in § 5 we linked plane geometry with the geometry on a conic section by assigning to each straight line of the plane the pair of points in which it meets the conic. Correspondingly, we can establish a connection between spatial geometry and the geometry on the sphere by assigning to every plane of space the circle in which it intersects the sphere. If we then transfer the geometry on the sphere to the plane by stereographic projection—under which every circle goes over into a circle—then the following correspond to one another:

* *the spatial geometry employing the plane as element and, as its group, those linear transformations that carry a sphere into itself;*
* *the plane geometry whose element is the circle and whose group is the group of reciprocal radii.*

We shall now generalize the former geometry in two directions by putting a more comprehensive group in place of its group. The resulting extension then transfers immediately by representation (*Abbildung*) to plane geometry.

In place of the linear transformations of space (conceived as composed of planes) that carry the sphere into itself, it readily suggests itself to choose either the totality of linear transformations of space or the totality of plane-transformations of space that leave the sphere unaltered—in the one case dispensing with the sphere, in the other dispensing with the linear character of the transformations to be applied. The first generalization is intelligible without further ado, and we shall therefore consider it first and trace its significance for plane geometry; we shall return afterwards to the second, where the first task is to determine the most general transformation of that kind.

The linear transformations of space share the property of carrying pencils and sheaves of planes again into pencils and sheaves of planes. Transferred onto the sphere, however, a pencil of planes yields a pencil of circles—that is, a singly infinite series of circles having common points of intersection; a sheaf of planes yields a sheaf of circles—that is, a doubly infinite family of circles orthogonal to a fixed circle (the circle whose plane is the polar plane of the point common to the planes of the given sheaf). Thus to the linear transformations of space correspond on the sphere, and further in the plane, circle-transformations characterized by the property of carrying pencils and sheaves of circles into like pencils and sheaves\ [#ep_sec_07_2]_. *The plane geometry employing the group of transformations thus obtained is the image of ordinary projective spatial geometry.* In this geometry one cannot use the point as element of the plane, because points do not form a :term:`body <body-group>` (§ 5) for the chosen transformation group; instead one must choose circles as elements.

In the second extension we named, the first task is to settle the question of the nature of the transformation group in question. The problem is to find plane-transformations that turn every sheaf of planes whose vertex lies on the sphere again into such a sheaf. For brevity of expression, let us first invert the question dualistically and also step down one unit in the number of dimensions; we ask accordingly for point-transformations of the plane that produce from every tangent of a given conic section again a tangent. To this end, we view the plane with its conic as the image of a quadric surface projected onto the plane from a spatial point not lying on the surface in such a way that the conic represents the outline curve. To the tangents of the conic correspond the generators of the surface, and the question reduces to asking for the totality of point-transformations of the surface into itself under which generators remain generators.

Of such transformations there are indeed arbitrarily infinitely many: for one need only regard each point of the surface as the intersection of generators of the two systems and transform each system of lines arbitrarily into itself. Yet among these transformations are in particular the linear ones, and to these alone shall we attend. For were we dealing not with a surface, but with a multiply extended manifold represented by a quadratic equation, only the linear transformations would remain, while the others would fall away\ [#ep_sec_07_3]_.

Transferred to the plane by (non-stereographic) projection, these linear transformations of the surface into itself yield two-valued point-transformations under which every tangent of the outline conic indeed becomes a tangent again, whereas every other straight line becomes in general a conic doubly tangent to the outline conic. This transformation group is aptly characterized by founding a projective metric upon the outline conic. The transformations then possess the property of turning points whose distance from one another equals zero in the sense of that metric, as well as points at a constant distance from another point, again into points of the same kind.

All these considerations transfer to arbitrarily many variables, and can therefore be turned to account in particular for our original question concerning the sphere and the plane as element. One can moreover give the result an especially intuitive form, because the angle formed by two planes in the sense of the projective metric founded upon a sphere equals the angle in the ordinary sense formed by their circles of intersection with the sphere.

We thus obtain upon the sphere, and further in the plane, a group of circle-transformations possessing the property of *carrying circles that touch one another (enclose a zero angle), as well as circles intersecting another circle at equal angles, again into circles of the same kind.* Within the group of these transformations are contained the corresponding linear transformations on the sphere and the transformations of the group of reciprocal radii in the plane.

The circle geometry to be founded upon this group is the analogue of the sphere geometry that :person:`Lie <lie>` has designed for space, and which seems of outstanding importance in investigations on the curvature of surfaces. It encloses the geometry of reciprocal radii in the same sense in which the latter in turn encloses elementary geometry.

The circle- (or sphere-) transformations now obtained have in particular the property of carrying mutually tangent circles (or spheres) into like ones. If we regard all curves (or surfaces) as envelopes of circles (or spheres), it follows that curves (or surfaces) touching one another always pass into curves (or surfaces) that likewise touch one another. The transformations in question therefore belong to the class of :term:`contact-transformations <contact-transformation>` to be considered generally later—that is, transformations under which the contact of point-configurations is an invariant relation. The circle-transformations first mentioned in the present section, beside which analogous sphere-transformations can be placed, are not contact-transformations.

Although the two kinds of extension were attached above only to the geometry of reciprocal radii, they hold in a corresponding manner for line geometry, and in general for the projective study of a manifold singled out by a quadratic equation—as was already indicated, though it shall not be elaborated further here.

----

.. rubric:: Footnotes (1872 Edition)

.. [#ep_sec_07_1] :cite:`*Partielle Differentialgleichungen und Complexe*, *Math. Annalen*, vol. V <lie:1872>`.
.. [#ep_sec_07_2] These transformations are considered incidentally in :person:`Grassmann's <grassmann>` *Ausdehnungslehre* (in the 1862 edition, p. 278).
.. [#ep_sec_07_3] If one projects the manifold stereographically, one obtains the well-known theorem: in multiply extended domains (already in space) there exist no conformal point-transformations other than the transformations belonging to the group of reciprocal radii. In the plane, by contrast, there are arbitrarily many others. Compare also the cited works of :person:`Lie <lie>`.

.. toctree::
   :hidden:

   de
   haskell
   summary
   notes
