:order: 13
:layout: book
:type: notes
:breadcrumb_title: Ch. 13: Relatively Prime Numbers & Eratosthenes's Sieve (Notes)
:title: Chapter 13: Relatively Prime Numbers & the Sieve of Eratosthenes — Notes
:canonical_id: Book I, Ch. 13
:original_id: D'Ooge pp. 203–206 · Hoche pp. 28–36
:folio: introductio_arithmetica:0219
:folios: introductio_arithmetica:0219, introductio_arithmetica:0220, introductio_arithmetica:0221, introductio_arithmetica:0222
:tracks: English: index | Greek: el | Summary: summary | Notes: notes
:excerpt: Relatively prime odd numbers, Eratosthenes's Odd Sieve (Koskinon) separating primes from composites, and Euclid's mutual subtraction (antaphairesis) test.

.. _nicomachus-notes-1-13:

Chapter 13: Relatively Prime Numbers & the Sieve of Eratosthenes — Notes
========================================================================

Archival Witnesses & Apparatus
------------------------------

* **English Witness**: D'Ooge (1926), pp. 203–206 (folios ``introductio_arithmetica:0219``–``0222``).
* **Greek Witness**: Hoche (1866), pp. 28–36 (folios ``hoche_1866:0046``–``0054``).
* **Boethius Parallel**: :person:`Boethius <boethius>`, *De Institutione Arithmetica* I.16–18 (:cite:`boethius:friedlein:1867`, pp. 32–39 Friedlein).

Editorial & Mathematical Notes
------------------------------

* **The Odd-Only Sieve**: Notice that Nicomachus's version of Eratosthenes's :term:`Sieve <koskinon>` (*koskinon*) omits all even numbers and operates solely on the odd progression :math:`3, 5, 7, 9, \dots` starting at index :math:`k = 1, 2, 3, \dots`, where the :math:`k`-th odd number :math:`p = 2k + 1` steps by :math:`2k + 1` terms in the sequence (skipping :math:`2k` intermediate odd entries).
* **Mutual Subtraction (*Antaphairesis*)**: In §§9–13, Nicomachus gives the earliest surviving explicit arithmetic exposition of the Euclidean GCD algorithm (*antaphairesis*, cf. Euclid *Elements* VII.1–2) applied to concrete odd pairs: :math:`(23, 45) \to \gcd = 1` and :math:`(21, 49) \to \gcd = 7`.

Archival Folio Provenance
-------------------------

Primary witnesses: Richard Hoche (ed.), *Nicomachi Geraseni Pythagorei Introductionis Arithmeticae Libri II* (Leipzig: B. G. Teubner, 1866; Internet Archive `introductionisar00nicouoft <https://archive.org/details/introductionisar00nicouoft>`__) and Martin Luther D'Ooge (trans.), *Nicomachus of Gerasa: Introduction to Arithmetic* (New York: Macmillan / University of Michigan Studies, Vol. XVI, 1926; Internet Archive `NicomachusIntroToArithmetic <https://archive.org/details/NicomachusIntroToArithmetic>`__).

.. list-table::
   :header-rows: 1
   :widths: 16 10 10 20 44

   * - Witness
     - Folio
     - Page
     - Internet Archive
     - GitHub Witness Assets
   * - D'Ooge 1926
     - ``0219``
     - 203
     - `leaf n218 <https://archive.org/details/NicomachusIntroToArithmetic/page/n218/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0219.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0219.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0219.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0219.json>`__
   * - D'Ooge 1926
     - ``0220``
     - 204
     - `leaf n219 <https://archive.org/details/NicomachusIntroToArithmetic/page/n219/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0220.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0220.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0220.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0220.json>`__
   * - D'Ooge 1926
     - ``0221``
     - 205
     - `leaf n220 <https://archive.org/details/NicomachusIntroToArithmetic/page/n220/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0221.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0221.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0221.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0221.json>`__
   * - D'Ooge 1926
     - ``0222``
     - 206
     - `leaf n221 <https://archive.org/details/NicomachusIntroToArithmetic/page/n221/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0222.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0222.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0222.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0222.json>`__
   * - Hoche 1866
     - ``0046``
     - 28
     - `leaf n45 <https://archive.org/details/introductionisar00nicouoft/page/n45/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0046.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0046.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0046.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0046.json>`__
   * - Hoche 1866
     - ``0047``
     - 29
     - `leaf n46 <https://archive.org/details/introductionisar00nicouoft/page/n46/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0047.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0047.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0047.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0047.json>`__
   * - Hoche 1866
     - ``0048``
     - 30
     - `leaf n47 <https://archive.org/details/introductionisar00nicouoft/page/n47/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0048.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0048.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0048.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0048.json>`__
   * - Hoche 1866
     - ``0049``
     - 31
     - `leaf n48 <https://archive.org/details/introductionisar00nicouoft/page/n48/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0049.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0049.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0049.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0049.json>`__
   * - Hoche 1866
     - ``0050``
     - 32
     - `leaf n49 <https://archive.org/details/introductionisar00nicouoft/page/n49/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0050.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0050.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0050.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0050.json>`__
   * - Hoche 1866
     - ``0051``
     - 33
     - `leaf n50 <https://archive.org/details/introductionisar00nicouoft/page/n50/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0051.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0051.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0051.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0051.json>`__
   * - Hoche 1866
     - ``0052``
     - 34
     - `leaf n51 <https://archive.org/details/introductionisar00nicouoft/page/n51/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0052.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0052.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0052.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0052.json>`__
   * - Hoche 1866
     - ``0053``
     - 35
     - `leaf n52 <https://archive.org/details/introductionisar00nicouoft/page/n52/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0053.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0053.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0053.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0053.json>`__
   * - Hoche 1866
     - ``0054``
     - 36
     - `leaf n53 <https://archive.org/details/introductionisar00nicouoft/page/n53/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0054.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0054.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0054.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0054.json>`__
