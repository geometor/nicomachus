:layout: book
:type: summary
:canonical_id: Introduction to Arithmetic (Summary)
:breadcrumb_title: Summary
:title: Introduction to Arithmetic — Analytical Summary
:tracks: English: index | Greek: title-el | Summary: summary
:excerpt: Complete analytical overview of Nicomachus of Gerasa's Introduction to Arithmetic (Books I–II), tracing the Quadrivium, number species, ratio unfolding, figurate gnomons, and the ten musical means.

.. _introductio-arithmetica-summary:

Introduction to Arithmetic — Analytical Summary
===============================================

.. rubric:: *Ἀριθμητικὴ Εἰσαγωγή* (Books I–II) — Structural Synopsis & Mathematical Architecture

Nicomachus of Gerasa's *Introduction to Arithmetic* (*Ἀριθμητικὴ Εἰσαγωγή*, c. 100 CE) is the foundational Neo-Pythagorean synthesis of arithmetic, number theory, figurate geometry, and harmonic proportion—transmitted to the Latin West through :person:`Boethius's <boethius>` *De Institutione Arithmetica* (:cite:`boethius:friedlein:1867`) as the inaugural discipline of the classical **Quadrivium**.

Architectural Arc of the Two Books
----------------------------------

1. **:doc:`Book I <book_01/index>` (23 Chapters · Hoche pp. 1–72 · D'Ooge pp. 181–229)** — *Ontology of Number, Species of Quantity & Unfolding of Inequality*:
   - **Prologue & Quadrivium Charter (I.1–6)**: Grounds :term:`philosophy <philosophia>` in eternal immaterial realities, bifurcates quantity into discrete multitude (*poson*) and continuous magnitude (*pēlikon*), establishes the four sister sciences (*mathemata* — Arithmetic, Music, Geometry, Astronomy), and proves the ontological priority of Arithmetic by non-reciprocal co-removal (:term:`synanairein <synanairein>`).
   - **Absolute Quantity — Even, Odd, Prime & Perfect Numbers (I.7–16)**: Classifies even numbers into even-times even (:math:`2^k`), even-times odd (:math:`2(2k+1)`), and odd-times even (:math:`2^m(2k+1)`), odd numbers into prime/incomposite, composite, and relatively prime via Eratosthenes's **Odd Sieve** (:term:`koskinon <koskinon>`) and mutual subtraction (*antaphairesis*), and even aliquot sums into superabundant, deficient, and :term:`perfect <teleios>` numbers (:math:`6, 28, 496, 8128`).
   - **Relative Quantity — Five Species & Equality Unfolding (I.17–23)**: Classifies all unequal ratios into five greater/lesser species (Multiple, Superparticular, Superpartient, Multiple Superparticular, Multiple Superpartient) and proves the **Rule of Three Terms** (:math:`(a, a+b, a+2b+c)`) unfolding every inequality species from primordial :term:`Equality <isotes>` :math:`(1, 1, 1)`.

2. **:doc:`Book II <book_02/index>` (29 Chapters · Hoche pp. 73–147 · D'Ooge pp. 230–286)** — *Inverse Reduction, Figurate Gnomons, Solids & the Ten Means*:
   - **Inverse Reduction & Ratio Generation (II.1–5)**: Proves the three-subtraction reduction returning every geometric triple back to :math:`(1, 1, 1)`, constructs the Diagrams of Doubles and Triples, and derives multiple ratios by composing consecutive superparticulars.
   - **Plane Polygons, Solid Pyramids, Same/Other & Sum of Cubes (II.6–20)**: Expounds alpha-pebble (*psēphoi*) figuration from the monad-point through triangles, squares, pentagons, and general :math:`s`-gonal numbers (gnomon step :math:`s-2`), triangulates all polygons, constructs solid pyramids, frusta, cubes, and scalene solids, maps Plato's *Same* and *Other* onto squares and heteromecic oblongs (:math:`n(n+1)`), and proves **Nicomachus's Sum-of-Cubes Theorem** (:math:`\sum_{k=1}^{n} k^3 = T_n^2`).
   - **The Ten Means & the Most Perfect Proportion (II.21–29)**: Systematizes proportion (:term:`analogia <analogia>`) across the three classical means (Arithmetic, Geometric, Harmonic) and seven additional Pythagorean means, culminating in :person:`Philolaus's <philolaus>` harmonic cube and the *teleiotatē analogia* :math:`6 : 8 :: 9 : 12` uniting arithmetic, geometric, and harmonic symmetry with the fundamental musical concords.

Executable Symbolic Companion
-----------------------------

Exact ``SymPy`` and ``geometor.model`` verifications of Nicomachus's ratio-unfolding matrices, polygonal gnomon lattices, sum-of-cubes decomposition, ten means, and cube proportion live in :doc:`Symbolic Demos </demos/index>` and the :doc:`Master Concordance </concordance/index>`.
