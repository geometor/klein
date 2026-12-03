:layout: book
:type: notes
:canonical_id: Note V (Notes)
:breadcrumb_title: Notes
:order: 5
:folios: 0045, 0046, 0047
:tracks: English: index | German (1872): de | Haskell (1893): haskell | Summary: summary | Notes: notes

.. _ep-note_05-notes:
.. _ep-note-05-notes:
.. _ep-notes-note_05-notes:

Note V: Non-Euclidean Metrics & Hilbert's Axioms — Critical & Symbolic Notes
============================================================================

.. rubric:: Exact Symbolic Cayley–Klein Additivity (``geometor.klein.erlangen``), Sister-Corpus Concordance, and 1872 vs. 1893 Collation

Cayley–Klein Projective Metric Additivity (Note V & Note VI)
------------------------------------------------------------

.. figure:: /_static/figures/fig_cayley_klein_metric.svg
   :alt: Cayley-Klein Projective Metric Inside the Absolute Conic
   :align: center

   **Klein's Projective Model of Non-Euclidean Metric Geometry (Note V, 1871–1872).** Inside a real non-degenerate Absolute conic :math:`\Omega = 0` (hyperbolic geometry of :person:`Lobachevsky <lobatchewsky>` and :person:`Bolyai <bolyai>`), straight chords act as geodesics and every chord cuts :math:`\Omega` in two ideal boundary points :math:`I_1, I_2`. Projective distance is proportional to the logarithm of the :math:`4`-point cross-ratio :math:`d(A, B) = c \log(A, B; I_1, I_2)`.

In :func:`geometor.klein.erlangen.verify_cayley_klein_additivity`, we verify exact projective metric additivity in SymPy over :math:`\mathbb{Q}` on the diameter :math:`(-1, 0)` to :math:`(1, 0)` of the real unit-circle Absolute :math:`x^2 + y^2 - 1 = 0`:

* Taking collinear interior points :math:`A\!\left(-\frac{1}{2}, 0\right)`, :math:`B\!\left(\frac{1}{5}, 0\right)`, :math:`C\!\left(\frac{2}{3}, 0\right)` between ideal points :math:`I_1(-1, 0)` and :math:`I_2(1, 0)` inside ``geometor.model.Model``:

  .. math::

     (A, B; I_1, I_2) = \frac{9}{2}, \qquad
     (B, C; I_1, I_2) = \frac{7}{2}, \qquad
     (A, C; I_1, I_2) = \frac{63}{4} = \frac{9}{2} \cdot \frac{7}{2}.

* Because the cross-ratio telescopes multiplicatively along every chord (:math:`(A, B; I_1, I_2) \cdot (B, C; I_1, I_2) - (A, C; I_1, I_2) = 0` identically), Klein's logarithmic metric satisfies exact additivity:

  .. math::

     d(A, B) + d(B, C) = c \ln\!\left(\tfrac{9}{2}\right) + c \ln\!\left(\tfrac{7}{2}\right) = c \ln\!\left(\tfrac{63}{4}\right) = d(A, C).

Note V's Direct Prophecy of Hilbert's *Grundlagen* (1899)
---------------------------------------------------------

Look closely at paragraph 3 of **Note V** (1872 p. 44, folio ``0046``):

   *“Similar investigations could and should be carried out with respect to every axiom, and not only in geometry; one would thereby gain insight into the mutual standing of the axioms.”*

Twenty-seven years later, Klein's Göttingen colleague :person:`David Hilbert <hilbert>` carried out this exact program in :cite:`*Grundlagen der Geometrie* (1899) <hilbert:1899>` (``geometor/hilbert``), constructing algebraic coordinate fields to prove the mutual independence of Incidence, Order, Congruence, Continuity/Archimedes, and :ref:`Parallels <euclid:i.post.5>`.

Philological Collation (1872 Deichert vs. 1893 Haskell)
-------------------------------------------------------

* **1893 Philosophical Qualification Footnote (1893 fn. 41, absent in 1872):**
  The 1872 Deichert text of Note V (pp. 43–45, folios ``0045``–``0047``) contains **zero footnotes**, ending with Klein's declaration that the mathematician *as such* is unconcerned with the philosophical origin of the parallel axiom. In 1893, Klein added bracketed fn. 41 qualifying that (1) philosophers *cannot* responsibly debate space without mastering the mathematical models, and (2) his own personal interest extends beyond the purely formal aspect (citing *Zur Nicht-Euklidischen Geometrie*, *Math. Ann.* 37, 1890, pp. 544–572)—directly setting the stage for :person:`Bertrand Russell's <russell>` :cite:`1897 *Essay on the Foundations of Geometry* <russell:1897>` (``geometor/bertrand-russell``) and :person:`P. H. J. Hoenen's <hoenen>` :cite:`1954 *De Noetica Geometriae* <hoenen:1954>` (``geometor/hoenen``).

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
   * - `0045 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0045.png>`__
     - 43
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0045.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0045.notes.rst>`__)
   * - `0046 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0046.png>`__
     - 44
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0046.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0046.notes.rst>`__)
   * - `0047 <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0047.png>`__
     - 45
     - —
     - Visually verified archival scan. (`folio <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0047.rst>`__ · `notes <https://github.com/geometor/klein/blob/main/resources/erlangen_program/folios/0047.notes.rst>`__)
