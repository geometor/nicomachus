=========
changelog
=========


0.2.2 (2026-12-08)
------------------

- **fixed**: Added ``0048.g1.svg`` and ``0049.g1.svg`` to ``introductio_arithmetica/folios/0220.rst`` and updated ``assemble.py`` so ``thematic_block`` items emit on the Greek ``el.rst`` track; verified zero-diff ``publish assemble --check`` and clean HTML.

0.2.1 (2026-12-06)
------------------

- **Publication-Grade Title & Track-Language Parity**: Restored authentic authorial chapter numbering across all 52 chapters of *Introduction to Arithmetic* — Hoche's 1866 Greek Ionian numerals (``Κεφάλαιον αʹ``–``κθʹ`` with exact stigma ``ϛʹ``) on ``el.rst`` and D'Ooge's 1926 ``Chapter I``–``XXIX`` on ``index.rst`` — removing all 52 English titles from ``el.rst`` and moving descriptive editorial topics into ``:excerpt:`` collection cards and ``.. rubric::`` headers inside ``summary.rst`` and ``notes.rst``.
- **Primary-Source OCR Fix & Hygiene**: Corrected transcription typo ``ΔΕΥΤΓΡΟΝ`` → ``ΔΕΥΤΕΡΟΝ`` in ``resources/hoche_1866/folios/0091.rst``, upgraded ``src/geometor/nicomachus/assemble.py`` to emit compact ``.. container:: provenance-colophon`` blocks via ``render_provenance_colophon``, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added automated title-parity regression tests in ``tests/test_assemble.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (642/642 resolved), ``pytest``, ``ruff``, title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.0 (2026-12-05)
------------------

- Standardized both archival witnesses (``resources/hoche_1866/`` — 224 scans, 155 verbatim Greek content folios, 18 calibrated diagram crops/SVGs; ``resources/introductio_arithmetica/`` — 348 scans, 108 verbatim English content folios, 17 calibrated diagram crops/SVGs) into the canonical flat ``folios/`` Digital Scriptorium architecture with exact ``[x, y, w, h]`` bounding boxes, complete ``structure_map.json`` and ``folio_map.json``, fixed D'Ooge 1926 ``pdf_manifest.json``, and full ``publish folio`` side-by-side reviewability.
- Implemented deterministic dual-witness assembler (``geometor.nicomachus.assemble``) compiling all 52 chapters of ``docsrc/introductio_arithmetica/`` (3 declarative collection containers, 250 files) strictly from ``resources/``, with footer-only qualified ``:folios:`` badges (642/642 resolved), curated ``:excerpt:`` cards, container summaries, restored Book I Ch. 3 and Book II Ch. 12 passages, cross-folio hyphen healing, and cold-rebuild byte-for-byte parity tests (``tests/test_assemble.py``).
- Retired legacy ``extracted_text/`` OCR directories and pruned 35 superseded raster diagram PNGs from ``docsrc/`` while preserving them in ``resources/`` for side-by-side folio review.
- Verified with ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` issues, ``0`` advisories), ``pytest`` (21 passed), ``ruff`` (0 issues), and clean Sphinx build (0 warnings).

0.1.5 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2 (2026-11-14)
------------------

- Standardized Book Title Page, top-level header navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author and Translator profiles in People, and English structural terminology.

0.1.1 (2026-11-13)
------------------

- Curated and mapped primary-source folio links across *Introduction to Arithmetic* Books I–II (96/96 directives and 16/16 badges resolved).

0.1.0 (2026-11-12)
------------------

* **Initial Critical Book Codex (`:layout: book`)**: Synchronized four-track Digital Scriptorium edition of **Nicomachus of Gerasa's *Introduction to Arithmetic* (*Ἀριθμητικὴ Εἰσαγωγή*, Books I–II)** uniting **Richard Hoche's 1866 Teubner Greek critical edition** (`-el`), **Martin Luther D'Ooge's 1926 University of Michigan English translation** (`-en`), structural synopses (`-summary`), and mathematical-philological commentary (`-notes`) cross-referenced to **Boethius's *De Institutione Arithmetica*** (ed. Friedlein 1867) and the GEOMETOR canon.
* **Exact Symbolic Engine (`geometor.nicomachus`)**: Implemented 100% exact `SymPy` and `geometor.model` modules (`equality_tree`, `figurate_gnomons`, `ten_means_and_cube`) proving Nicomachus's Rule of Three Terms (Book I, Ch. 23) and inverse reduction to Equality `(1, 1, 1)` (Book II, Chs. 1–2), Odd Sieve of Eratosthenes (I.13), Euclid–Nicomachus perfect numbers (I.16), polygonal gnomon generation and triangular decomposition (II.7–12), Same/Other square–heteromecic weave (II.17–19), Nicomachus's Sum-of-Cubes Theorem (II.20), the Ten Neo-Pythagorean Means & Pappus semicircle construction (II.21–28), and the Cube's *Most Perfect Proportion* `6 : 8 :: 9 : 12` (II.29).
* **9 Theme-Adaptive `.euclid-graphic` Diagrams**: Deterministic vector builder (`scripts/build_figures.py`) producing nine interactive light/dark SVGs wired via `:g:` and `:eq:` roles with zero embedded `py_file` scripts in treatise tracks.
* **Critical Apparatus & Concordances**: Added `persons.json` (27 authorities), `citations.json` (17 primary editions & treatises), `glossary.json` (27 technical Greek/Latin terms), `concordance.json` (20 canonical chapter loci), and SHA-256 `sources_manifest.json`.
