:order: 16
:layout: book
:type: notes
:breadcrumb_title: Ch. 16: Perfect Numbers (Notes)
:title: Chapter 16: Perfect Numbers & Their Method of Generation — Notes
:canonical_id: Book I, Ch. 16
:original_id: D'Ooge pp. 209–212 · Hoche pp. 39–44
:folio: introductio_arithmetica:0225
:folios: introductio_arithmetica:0225, introductio_arithmetica:0226, introductio_arithmetica:0227, introductio_arithmetica:0228
:tracks: English: index | Greek: el | Summary: summary | Notes: notes
:excerpt: Perfect numbers (6, 28, 496, 8128) balancing excess and defect, generated via the Euclid-Nicomachus rule whenever a cumulative power-of-two sum is prime.

.. _nicomachus-notes-1-16:

Chapter 16: Perfect Numbers & Their Method of Generation — Notes
================================================================

Archival Witnesses & Apparatus
------------------------------

* **English Witness**: D'Ooge (1926), pp. 209–212 (folios ``introductio_arithmetica:0225``–``0228``).
* **Greek Witness**: Hoche (1866), pp. 39–44 (folios ``hoche_1866:0057``–``0062``).
* **Boethius Parallel**: :person:`Boethius <boethius>`, *De Institutione Arithmetica* I.19–20 (:cite:`boethius:friedlein:1867`, pp. 41–45 Friedlein).
* **Euclid Parallel**: :person:`Euclid <euclid>`, *Elements* VII Def. 22 and IX.36 (:cite:`euclid:elements:vii-ix`).

Perfect Numbers & Nicomachus's Two Famous Conjectures
-----------------------------------------------------

In ``geometor.nicomachus.euclid_nicomachus_perfect_numbers``, :g:`Euclid's theorem (Elements IX.36) <sieve-perfect-numbers:MERSENNE>` generates even perfect numbers whenever :math:`M_p = 2^p - 1` is prime:

.. math::

   P_p = 2^{p-1}(2^p - 1) \quad \text{for } p \in \{2, 3, 5, 7\} \implies P_p \in \{6,\; 28,\; 496,\; 8128\}.

In I.16.3, however, Nicomachus extrapolates from these first four values two celebrated empirical generalizations (transmitted unchallenged through :person:`Boethius <boethius>` and medieval Europe for over a millennium; see :cite:`heath:hgm:1921`, Vol. I, p. 100 and :cite:`dooge:1926`, p. 210 n. 2):

1. **One perfect number per decimal order of magnitude** (units, tens, hundreds, thousands, ...): **False** from the fifth perfect number onward! Since :math:`M_{11} = 2^{11} - 1 = 2047 = 23 \times 89` is composite, there is **no** five-digit, six-digit, or seven-digit perfect number; the fifth perfect number (:math:`p = 13`) leaps to eight digits: :math:`2^{12}(2^{13} - 1) = 33{,}550{,}336`.
2. **Strict alternation of terminal digits** ``6, 8, 6, 8, ...``: **Partially true, partially false!** Every even perfect number **does** end in either ``6`` or ``8`` (provable mod :math:`10` from :math:`p \equiv 1` vs. :math:`3 \pmod{4}` for odd primes :math:`p`), **but they do not alternate strictly**: the fifth (:math:`p = 13`, :math:`33{,}550{,}336`) and sixth (:math:`p = 17`, :math:`8{,}589{,}869{,}056`) **both** end in ``6``.

* **Textual Note (Hoche p. 42.15)**: Hoche's Teubner edition prints *prōtos kai synthetos* ("prime and composite") at I.16.5 for :math:`7`, a typographical slip for *prōtos kai asynthetos* ("prime and incomposite").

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
     - ``0225``
     - 209
     - `leaf n224 <https://archive.org/details/NicomachusIntroToArithmetic/page/n224/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0225.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0225.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0225.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0225.json>`__
   * - D'Ooge 1926
     - ``0226``
     - 210
     - `leaf n225 <https://archive.org/details/NicomachusIntroToArithmetic/page/n225/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0226.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0226.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0226.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0226.json>`__
   * - D'Ooge 1926
     - ``0227``
     - 211
     - `leaf n226 <https://archive.org/details/NicomachusIntroToArithmetic/page/n226/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0227.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0227.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0227.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0227.json>`__
   * - D'Ooge 1926
     - ``0228``
     - 212
     - `leaf n227 <https://archive.org/details/NicomachusIntroToArithmetic/page/n227/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0228.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0228.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0228.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/introductio_arithmetica/folios/0228.json>`__
   * - Hoche 1866
     - ``0057``
     - 39
     - `leaf n56 <https://archive.org/details/introductionisar00nicouoft/page/n56/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0057.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0057.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0057.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0057.json>`__
   * - Hoche 1866
     - ``0058``
     - 40
     - `leaf n57 <https://archive.org/details/introductionisar00nicouoft/page/n57/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0058.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0058.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0058.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0058.json>`__
   * - Hoche 1866
     - ``0059``
     - 41
     - `leaf n58 <https://archive.org/details/introductionisar00nicouoft/page/n58/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0059.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0059.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0059.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0059.json>`__
   * - Hoche 1866
     - ``0060``
     - 42
     - `leaf n59 <https://archive.org/details/introductionisar00nicouoft/page/n59/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0060.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0060.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0060.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0060.json>`__
   * - Hoche 1866
     - ``0061``
     - 43
     - `leaf n60 <https://archive.org/details/introductionisar00nicouoft/page/n60/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0061.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0061.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0061.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0061.json>`__
   * - Hoche 1866
     - ``0062``
     - 44
     - `leaf n61 <https://archive.org/details/introductionisar00nicouoft/page/n61/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0062.png>`__ · `Transcription (.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0062.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0062.notes.rst>`__ · `Manifest (.json) <https://github.com/geometor/nicomachus/blob/main/resources/hoche_1866/folios/0062.json>`__
