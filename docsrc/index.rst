:site_title: Felix Klein

.. _klein-home:

.. container:: author-overline

   semantic digital archive • the works of

===========
Felix Klein
===========

.. image:: _static/medallion.svg
   :alt: Felix Klein Medallion
   :class: repo-medallion-hero

:person:`Felix Klein <klein>` (1849–1925) unified modern geometry around two transformative ideas: that every geometry is defined by the invariants of a continuous group of transformations, and that classical compass-and-straightedge constructibility reduces to towers of quadratic field extensions. This synchronized archival archive unites both his *Famous Problems of Elementary Geometry* (1895 / 1897, 88 archival scans & 22 calibrated vector diagrams + Tafel I–II) and *The Erlangen Program* (1872 / 1893, 52 archival scans across 5 synchronized tracks) with exact symbolic verifiers in ``geometor.klein``.

Books in This Collection
------------------------

.. card:: famous_problems/index
   :layout: hero
   :highlights: Part I: Algebraic Expressions <famous_problems/part_1/index>, Part II: Transcendental Numbers <famous_problems/part_2/index>

.. card:: erlangen_program/index
   :layout: hero
   :highlights: § 1: Groups of Transformations <erlangen_program/sec_01/index>, § 5: Transfer Principles <erlangen_program/sec_05/index>

Key Features
------------

.. container:: home-feature-grid

   .. container:: home-feature-card

      **Four-Track Bilingual Codices**

      Every section pairs the 1872/1895 German originals with the authorized English translations (Haskell 1893; Beman & Smith 1897), executive summaries, and mathematical notes.

   .. container:: home-feature-card

      **Symbolic Cyclotomy & Group Invariants**

      The ``geometor.klein`` Python suite verifies Gauss–Wantzel constructibility, constructs the exact single-circle 17-gon over :math:`K_{16}`, and checks Cayley–Klein cross-ratio additivity in SymPy.

   .. container:: home-feature-card

      **Nine-Corpus Concordance & Lexicon**

      The :doc:`Concordance </concordance/index>` links Klein's theorems across Euclid, Kepler, Hilbert, Russell, Hoenen, Lemoine, Petersen, Pappus, and Wildberger, paired with **25 glossary entries**.

Reference & Project
-------------------

.. container:: home-columns

   .. container:: home-col

      .. rubric:: Scholarly Apparatus

      * :doc:`Concordance </concordance/index>` & :doc:`Glossary <glossary>` — Cross-corpus matrix and 25 algebraic/group-theoretic terms
      * :doc:`People <people/index>` — Biographical profiles of 62 geometers, algebraists, and translators
      * :doc:`Bibliography </bibliography/index>` — 36 primary German/English editions and historical memoirs

   .. container:: home-col

      .. rubric:: About This Project

      * :doc:`About <about/index>` — Scope, textual witnesses, and Klein's algebraic-group synthesis
      * :doc:`Using This Edition <usage/index>` — Track switching and navigation guide
      * :doc:`Log <log/index>` & :doc:`Modules <modules/index>` — Development notes and ``geometor.klein`` Python API


.. toctree::
   :maxdepth: 2
   :hidden:

   famous_problems/index
   erlangen_program/index
   people/index
   bibliography/index
   usage/index
   log/index
   modules/index
   about/index
   concordance/index
