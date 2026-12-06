:order: 23
:layout: book
:type: notes
:breadcrumb_title: Chapter XXIII (Notes)
:title: Book I, Chapter XXIII — Notes
:canonical_id: Book I, Ch. 23
:original_id: D'Ooge pp. 224–229 · Hoche pp. 63–72
:folio: introductio_arithmetica:0240
:folios: introductio_arithmetica:0240, introductio_arithmetica:0241, introductio_arithmetica:0242, introductio_arithmetica:0243, introductio_arithmetica:0244, introductio_arithmetica:0245
:tracks: English: index | Greek: el | Summary: summary | Notes: notes
:excerpt: Fifth species (Multiple Superpartient) and the three prostagma commands (a, a+b, a+2b+c) unfolding all five species of inequality from Equality (1, 1, 1).

.. _nicomachus-notes-1-23:

Book I, Chapter XXIII — Notes
=============================

.. rubric:: The Multiple Superpartient & Unfolding All Inequalities from Equality

Archival Witnesses & Apparatus
------------------------------

* **English Witness**: D'Ooge (1926), pp. 224–229 (folios ``introductio_arithmetica:0240``–``0245``).
* **Greek Witness**: Hoche (1866), pp. 63–72 (folios ``hoche_1866:0081``–``0090``).
* **Boethius Parallel**: :person:`Boethius <boethius>`, *De Institutione Arithmetica* I.30–32 (:cite:`boethius:friedlein:1867`, pp. 62–72 Friedlein).

Editorial & Mathematical Notes
------------------------------

* **Algebraic Proof of the Three *Prostagma* Rules**: Starting from a geometric progression :math:`(a, b, c) = (x^2, xy, y^2)` in ratio :math:`y : x`:

  * In **direct** order :math:`(x^2, xy, y^2)`, the three rules produce :math:`(x^2,\; x(x+y),\; (x+y)^2)`, which is a geometric progression with ratio :math:`\frac{x+y}{x} = 1 + \frac{y}{x}`. Starting from :math:`(1, 1, 1)` (:math:`x=y=1`) steps :math:`\frac{y}{x} = 1 \to 2 \to 3 \to 4 \dots`, generating all multiples :math:`n : 1`.
  * In **reversed** order (*anastrophe*) :math:`(y^2, xy, x^2)`, the three rules produce :math:`(y^2,\; y(y+x),\; (y+x)^2)`, with ratio :math:`\frac{x+y}{y} = 1 + \frac{x}{y}`. Applying this to reversed multiples :math:`(n^2, n, 1)` gives :math:`1 + \frac{1}{n}` (all superparticulars); applying it to reversed superparticulars gives :math:`1 + \frac{n}{n+1}` (superpartients), while direct superparticulars give :math:`2 + \frac{1}{n}` (double superparticulars).
* **Scan Verification (Hoche pp. 69–70)**: Two OCR corruptions in the First1KGreek XML (``μδ`` for ``με`` in ``κε, με, πα`` and ``πσ`` for ``πα``) were verified against Hoche scans ``0087`` and ``0088`` and corrected to ``κε, με, πα`` (:math:`25, 45, 81`).
* **Codex G Scholia (Hoche pp. 71–72)**: Hoche prints the illustrative numerical tables from Codex G (*Göttingen*) at the close of Book I (§§8–10); these are preserved at the end of the Greek track.

.. container:: provenance-colophon

   **Archival Provenance (D'Ooge 1926):** Folios ``0240``–``0245`` (pp. 224–229) · `D'Ooge 1926 witness on GitHub <https://github.com/geometor/nicomachus/tree/main/resources/introductio_arithmetica/folios>`__ · `Edit this unit <https://github.com/geometor/nicomachus/tree/main/docsrc/introductio_arithmetica/book_01/ch_23>`__ · `Internet Archive (D'Ooge 1926) <https://archive.org/details/NicomachusIntroToArithmetic/page/n239/mode/1up>`__.

   **Archival Provenance (Hoche 1866):** Folios ``0081``–``0090`` (pp. 63–72) · `Hoche 1866 witness on GitHub <https://github.com/geometor/nicomachus/tree/main/resources/hoche_1866/folios>`__ · `Internet Archive (Hoche 1866) <https://archive.org/details/introductionisar00nicouoft/page/n80/mode/1up>`__.
