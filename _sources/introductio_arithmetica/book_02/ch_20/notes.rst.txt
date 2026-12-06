:order: 20
:layout: book
:type: notes
:breadcrumb_title: Chapter XX (Notes)
:title: Book II, Chapter XX — Notes
:canonical_id: Book II, Ch. 20
:original_id: D'Ooge pp. 261–263 · Hoche pp. 117–119
:folio: introductio_arithmetica:0277
:folios: introductio_arithmetica:0277, introductio_arithmetica:0278, introductio_arithmetica:0279
:tracks: English: index | Greek: el | Summary: summary | Notes: notes
:excerpt: Square-oblong identities culminating in Nicomachus's Sum-of-Cubes Theorem: consecutive blocks of odd numbers sum directly to successive cubes k^3.

.. _nicomachus-notes-2-20:

Book II, Chapter XX — Notes
===========================

.. rubric:: Generation of Cubes from Consecutive Odd Blocks

Archival Witnesses & Apparatus
------------------------------

* **English Witness**: D'Ooge (1926), pp. 261–263 (folios ``introductio_arithmetica:0277``–``0279``).
* **Greek Witness**: Hoche (1866), pp. 117–119 (folios ``hoche_1866:0135``–``0137``).
* **Boethius Parallel**: :person:`Boethius <boethius>`, *De Institutione Arithmetica* II.36–39 (:cite:`boethius:friedlein:1867`, pp. 126–131 Friedlein).

Exact Symbolic Proof of Nicomachus's Sum-of-Cubes Theorem (II.20.5)
-------------------------------------------------------------------

Book II, Ch. 20.5 (:cite:`hoche:1866`, p. 118; :cite:`dooge:1926`, p. 263) contains the **oldest extant statement in world mathematics** of the odd-block generation of cubes, from which the closed-form sum of cubes follows immediately (explicitly completed by the Roman *agrimensores*, Abu Bakr al-Karaji, and Nilakantha, and inherent in combining Nicomachus II.9 with II.20; see :cite:`heath:hgm:1921`, Vol. I, pp. 109–110):

1. **Odd-Block Identity**: The :math:`k`-th block consists of :math:`k` consecutive odd integers beginning after the first :math:`T_{k-1} = \frac{k(k-1)}{2}` odd numbers:

   .. math::

      B_k = \bigl\{\, 2(T_{k-1} + j) - 1 \;\big|\; j = 1, \dots, k \,\bigr\}
          = \bigl\{\, k^2 - k + 1,\; k^2 - k + 3,\; \dots,\; k^2 + k - 1 \,\bigr\}.

   This block has :math:`k` terms symmetrically centered around arithmetic mean :math:`k^2`, so its sum is identically:

   .. math::

      \sum_{x \in B_k} x = k \cdot k^2 = k^3.

2. **Square-of-Triangle Gnomon Identity**: Together, the first :math:`n` blocks :math:`B_1 \sqcup B_2 \sqcup \dots \sqcup B_n` consist of the first :math:`T_n = \frac{n(n+1)}{2}` odd integers without gap or overlap. By Nicomachus II.9 (:math:`\sum_{m=1}^{M} (2m - 1) = M^2` with :math:`M = T_n`):

   .. math::

      \sum_{k=1}^n k^3 = \sum_{m=1}^{T_n} (2m - 1) = T_n^2 = \left(\frac{n(n+1)}{2}\right)^2.

3. **Geometric Gnomon Realization (`construct_nicomachus_cubes_model`)**: In :g:`the T_4 = 10 square <nicomachus-sum-of-cubes:TRISQ>`, bordering the :math:`T_{k-1} \times T_{k-1}` square by strip width :math:`T_k - T_{k-1} = k` creates two rectangles of area :math:`k \cdot T_{k-1}` plus a :math:`k \times k` corner square:

   .. math::

      T_k^2 - T_{k-1}^2 = 2 k \cdot \frac{k(k-1)}{2} + k^2 = k^2(k - 1) + k^2 = k^3,

   giving each cube :g:`1³ <nicomachus-sum-of-cubes:CUBE1>`, :g:`2³ <nicomachus-sum-of-cubes:CUBE2>`, :g:`3³ <nicomachus-sum-of-cubes:CUBE3>`, :g:`4³ <nicomachus-sum-of-cubes:CUBE4>` a visible two-dimensional L-gnomon realization!

.. container:: provenance-colophon

   **Archival Provenance (D'Ooge 1926):** Folios ``0277``–``0279`` (pp. 261–263) · `D'Ooge 1926 witness on GitHub <https://github.com/geometor/nicomachus/tree/main/resources/introductio_arithmetica/folios>`__ · `Edit this unit <https://github.com/geometor/nicomachus/tree/main/docsrc/introductio_arithmetica/book_02/ch_20>`__ · `Internet Archive (D'Ooge 1926) <https://archive.org/details/NicomachusIntroToArithmetic/page/n276/mode/1up>`__.

   **Archival Provenance (Hoche 1866):** Folios ``0135``–``0137`` (pp. 117–119) · `Hoche 1866 witness on GitHub <https://github.com/geometor/nicomachus/tree/main/resources/hoche_1866/folios>`__ · `Internet Archive (Hoche 1866) <https://archive.org/details/introductionisar00nicouoft/page/n134/mode/1up>`__.
