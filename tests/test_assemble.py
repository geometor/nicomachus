"""Source-first assembly, dual-witness folio audit, and cold-rebuild parity tests for Nicomachus."""

from __future__ import annotations

import itertools
import json
import os
import re
import shutil
from pathlib import Path

from geometor.nicomachus.assemble import (
    BOOK_DOCSRC,
    EDITION_SLUG,
    GREEK_NUMERALS,
    HOCHE_EDITION_SLUG,
    ROMAN_NUMERALS,
    _clean_folio_lines,
    _slice_folio_lines,
    assemble_all,
    assemble_book,
    assemble_edition,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DOOGE_DIR = REPO_ROOT / "resources" / EDITION_SLUG
HOCHE_DIR = REPO_ROOT / "resources" / HOCHE_EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / BOOK_DOCSRC


def _assembled_tree_bytes(book_root: Path) -> dict[str, bytes]:
    """Collect byte contents of every file owned by the source-first assembler."""
    files: dict[str, bytes] = {}
    for top_rel in (
        "index.rst",
        "title-el.rst",
        "summary.rst",
        "book_01/index.rst",
        "book_01/summary.rst",
        "book_02/index.rst",
        "book_02/summary.rst",
    ):
        p = book_root / top_rel
        if p.is_file():
            files[top_rel] = p.read_bytes()
    for bname in ("book_01", "book_02"):
        for ch_dir in sorted((book_root / bname).glob("ch_*")):
            if not ch_dir.is_dir():
                continue
            for p in sorted(ch_dir.rglob("*")):
                if p.is_file():
                    files[p.relative_to(book_root).as_posix()] = p.read_bytes()
    return files


def _copy_or_link_scan(src: str, dst: str) -> str:
    """Symlink large archival PNG scans in tmp_path while copying all text/JSON/SVG sources."""
    if src.endswith(".png"):
        os.symlink(src, dst)
        return dst
    return shutil.copy2(src, dst)


def test_hoche_and_dooge_folio_layer_completeness() -> None:
    """Verify both 224-scan Hoche and 348-scan D'Ooge folio layers are 100% mapped and non-stub."""
    # 1. Hoche 1866 Teubner witness (224 scans)
    h_folios = HOCHE_DIR / "folios"
    h_smap = json.loads((HOCHE_DIR / "structure_map.json").read_text(encoding="utf-8"))
    h_fmap = json.loads((HOCHE_DIR / "folio_map.json").read_text(encoding="utf-8"))
    h_manifest = json.loads((HOCHE_DIR / "pdf_manifest.json").read_text(encoding="utf-8"))

    h_scans = sorted(p.stem for p in h_folios.glob("[0-9][0-9][0-9][0-9].png"))
    assert len(h_scans) == 224
    assert h_manifest["total_pages"] == 224
    assert h_smap["total_scans"] == 224
    assert set(h_smap["folios"].keys()) == set(h_scans)
    assert set(h_fmap["folios"].keys()) == set(h_scans)
    assert not (HOCHE_DIR / "extracted_text").exists()

    for fid in h_scans:
        assert (h_folios / f"{fid}.json").is_file(), f"Missing hoche {fid}.json"
        assert (h_folios / f"{fid}.notes.rst").is_file(), f"Missing hoche {fid}.notes.rst"
        kind = h_smap["folios"][fid]["kind"]
        if kind not in {"blank", "archive_boilerplate", "bound_with"}:
            assert (h_folios / f"{fid}.rst").is_file(), f"Missing hoche {fid}.rst"
            assert (h_folios / f"{fid}.rst").stat().st_size > 80

    # 2. D'Ooge 1926 Michigan witness (348 scans)
    d_folios = DOOGE_DIR / "folios"
    d_smap = json.loads((DOOGE_DIR / "structure_map.json").read_text(encoding="utf-8"))
    d_fmap = json.loads((DOOGE_DIR / "folio_map.json").read_text(encoding="utf-8"))
    d_manifest = json.loads((DOOGE_DIR / "pdf_manifest.json").read_text(encoding="utf-8"))

    d_scans = sorted(p.stem for p in d_folios.glob("[0-9][0-9][0-9][0-9].png"))
    assert len(d_scans) == 348
    assert d_manifest["total_pages"] == 348
    assert d_manifest["source_pdf"].endswith("dooge_1926_michigan.pdf")
    assert d_smap["total_scans"] == 348
    assert len(d_smap["collections"]) == 3
    assert len(d_smap["units"]) == 52
    assert set(d_smap["folios"].keys()) == set(d_scans)
    assert set(d_fmap["folios"].keys()) == set(d_scans)
    assert not (DOOGE_DIR / "extracted_text").exists()

    for fid in d_scans:
        assert (d_folios / f"{fid}.json").is_file(), f"Missing dooge {fid}.json"
        assert (d_folios / f"{fid}.notes.rst").is_file(), f"Missing dooge {fid}.notes.rst"
        kind = d_smap["folios"][fid]["kind"]
        if kind not in {"blank", "archive_boilerplate", "bound_with"}:
            assert (d_folios / f"{fid}.rst").is_file(), f"Missing dooge {fid}.rst"
            assert (d_folios / f"{fid}.rst").stat().st_size > 80


def test_mid_page_chapter_splits_are_lossless() -> None:
    """Verify every shared boundary folio partitions without dropping or duplicating lines."""
    d_smap = json.loads((DOOGE_DIR / "structure_map.json").read_text(encoding="utf-8"))
    h_smap = json.loads((HOCHE_DIR / "structure_map.json").read_text(encoding="utf-8"))

    for ed_dir, units in ((DOOGE_DIR, d_smap["units"]), (HOCHE_DIR, h_smap["units"])):
        folios_dir = ed_dir / "folios"
        # Group units sharing each folio in book order
        by_folio: dict[str, list[dict[str, object]]] = {}
        for u in units:
            for fid in u["folios"]:
                by_folio.setdefault(str(fid), []).append(u)

        for fid, sharing in by_folio.items():
            if len(sharing) < 2:
                continue
            raw = _clean_folio_lines((folios_dir / f"{fid}.rst").read_text(encoding="utf-8"))
            rejoined: list[str] = []
            for u in sharing:
                fids = [str(f) for f in u["folios"]]
                sm = u.get("start_marker") if fids[0] == fid else None
                em = u.get("end_marker") if fids[-1] == fid else None
                seg = _slice_folio_lines(
                    raw,
                    start_marker=str(sm) if sm else None,
                    end_marker=str(em) if em else None,
                )
                rejoined.extend(
                    ln for ln in seg if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
                )
            expected = [
                ln for ln in raw if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
            ]
            assert rejoined == expected, f"Lossy or duplicate split on {ed_dir.name}:{fid}"

    # Verify strictly monotonic D'Ooge folio spans across all 52 chapters
    for prev_u, nxt_u in itertools.pairwise(d_smap["units"]):
        assert int(nxt_u["folios"][0]) >= int(prev_u["folios"][-1]), (
            f"Non-monotonic folio order: {prev_u['slug']} -> {nxt_u['slug']}"
        )


def test_cross_folio_healing_and_restored_chapters() -> None:
    """Verify cross-folio hyphen healing and full restoration of I.3 and II.12."""
    ch03_en = (DOC_BOOK / "book_01/ch_03/index.rst").read_text(encoding="utf-8")
    assert "doctrines of wisdom,”" in ch03_en
    assert "eye of the soul" in ch03_en
    assert "wis-\n" not in ch03_en

    ch03_el = (DOC_BOOK / "book_01/ch_03/el.rst").read_text(encoding="utf-8")
    assert "ἐπιτηδευμάτων" in ch03_el
    assert "ἀλήθεια ὁρᾶται." in ch03_el

    ch13_en = (DOC_BOOK / "book_01/ch_13/index.rst").read_text(encoding="utf-8")
    assert "without interruption:" in ch13_en
    assert "in-\n" not in ch13_en

    ch12_el = (DOC_BOOK / "book_02/ch_12/el.rst").read_text(encoding="utf-8")
    assert len(ch12_el) > 3000


def test_assemble_check_clean_and_zero_inline_folios() -> None:
    """Running assemble_edition in check mode reports zero diffs, audit_ok=True, and zero inline folios."""
    for fn in (assemble_edition, assemble_book, assemble_all):
        res = fn(REPO_ROOT, check=True)
        assert res["ok"] is True
        assert res["audit_ok"] is True
        assert res["diffs"] == []
        assert res["collections_count"] == 3
        assert res["units_count"] == 52
        assert res["audit"]["ok"] is True
        assert res["hoche_audit"]["ok"] is True

    # Universal container summaries
    for sum_rel in ("summary.rst", "book_01/summary.rst", "book_02/summary.rst"):
        assert (DOC_BOOK / sum_rel).is_file(), f"Missing {sum_rel}"

    # Zero inline .. folio:: or .. py_file:: directives and zero superseded *.g*.png in docsrc/
    for rst_path in sorted(DOC_BOOK.rglob("*.rst")):
        txt = rst_path.read_text(encoding="utf-8")
        assert ".. py_file::" not in txt
        assert not re.search(r"^\s*\.\.\s+folio::", txt, flags=re.MULTILINE), (
            f"Unexpected inline .. folio:: in {rst_path.relative_to(REPO_ROOT)}"
        )

    assert list(DOC_BOOK.rglob("*.g*.png")) == []
    assert len(list(DOC_BOOK.rglob("*.g*.svg"))) == 35


def test_cold_rebuild_byte_for_byte_parity(tmp_path: Path) -> None:
    """Cold-assembling into an empty tmp_path matches docsrc/introductio_arithmetica/ byte-for-byte."""
    shutil.copytree(DOOGE_DIR, tmp_path / "resources" / EDITION_SLUG, copy_function=_copy_or_link_scan)
    shutil.copytree(HOCHE_DIR, tmp_path / "resources" / HOCHE_EDITION_SLUG, copy_function=_copy_or_link_scan)
    (tmp_path / "docsrc").mkdir(parents=True, exist_ok=True)

    res = assemble_edition(tmp_path, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["units_count"] == 52

    chk = assemble_edition(tmp_path, check=True)
    assert chk["ok"] is True
    assert chk["diffs"] == []

    expected = _assembled_tree_bytes(DOC_BOOK)
    actual = _assembled_tree_bytes(tmp_path / "docsrc" / BOOK_DOCSRC)
    assert len(expected) == 250  # 7 root/book files + 52*4 chapter tracks + 35 calibrated SVGs
    assert set(actual.keys()) == set(expected.keys()), (
        f"File tree mismatch: extra={sorted(set(actual) - set(expected))}, "
        f"missing={sorted(set(expected) - set(actual))}"
    )
    for rel_path, exp_bytes in expected.items():
        assert actual[rel_path] == exp_bytes, f"Byte mismatch on cold rebuild: {rel_path}"


def test_authorial_title_parity_and_zero_table_provenance_colophon() -> None:
    """Verify strict Hoche/D'Ooge authorial title parity and compact provenance colophon across all 52 chapters."""
    d_smap = json.loads((DOOGE_DIR / "structure_map.json").read_text(encoding="utf-8"))
    h_smap = json.loads((HOCHE_DIR / "structure_map.json").read_text(encoding="utf-8"))
    h_by_slug = {str(u["slug"]): u for u in h_smap["units"]}

    # Book containers use clean D'Ooge titles
    assert "\nBook I\n======\n" in (DOC_BOOK / "book_01/index.rst").read_text(encoding="utf-8")
    assert "\nBook II\n=======\n" in (DOC_BOOK / "book_02/index.rst").read_text(encoding="utf-8")

    for u in d_smap["units"]:
        slug = str(u["slug"])
        bnum = int(u["book_num"])
        cnum = int(u["chapter"])
        b_rom = "I" if bnum == 1 else "II"
        b_el = "Αʹ" if bnum == 1 else "Βʹ"
        c_rom = ROMAN_NUMERALS[cnum]
        c_el = GREEK_NUMERALS[cnum]
        topic = str(u["topic"]).strip()
        assert topic, f"Missing preserved editorial topic for {slug}"

        # Hoche structure_map carries authoritative Greek chapter headings
        hu = h_by_slug[slug]
        assert hu["greek_numeral"] == c_el
        assert hu["heading_el"] == f"Κεφάλαιον {c_el}"
        assert hu["title_el"] == f"Βιβλίον {b_el}, Κεφάλαιον {c_el}"
        assert hu["breadcrumb_title_el"] == f"Κεφάλαιον {c_el}"

        unit_dir = DOC_BOOK / slug
        en_txt = (unit_dir / "index.rst").read_text(encoding="utf-8")
        el_txt = (unit_dir / "el.rst").read_text(encoding="utf-8")
        sum_txt = (unit_dir / "summary.rst").read_text(encoding="utf-8")
        not_txt = (unit_dir / "notes.rst").read_text(encoding="utf-8")

        # English track matches D'Ooge 1926 (Chapter I..XXIII / XXIX)
        assert f":breadcrumb_title: Chapter {c_rom}\n" in en_txt
        assert f":title: Book {b_rom}, Chapter {c_rom}\n" in en_txt
        assert f"\nChapter {c_rom}\n{'=' * len(f'Chapter {c_rom}')}\n" in en_txt
        assert ":excerpt: " in en_txt

        # Greek track matches Hoche 1866 (Κεφάλαιον αʹ..κγʹ / κθʹ) with zero English leakage
        assert f":breadcrumb_title: Κεφάλαιον {c_el}\n" in el_txt
        assert f":title: Βιβλίον {b_el}, Κεφάλαιον {c_el}\n" in el_txt
        assert f"\nΚεφάλαιον {c_el}\n{'=' * len(f'Κεφάλαιον {c_el}')}\n" in el_txt
        assert "— Greek" not in el_txt
        assert "(Greek)" not in el_txt
        assert "Book " not in el_txt.split(".. rst-class:: greek-source", 1)[0].split("\n\n", 1)[1]

        # Summary & Notes preserve the descriptive topic rubric; Notes uses compact provenance colophon
        assert f"\nBook {b_rom}, Chapter {c_rom} — Summary\n" in sum_txt
        assert f".. rubric:: {topic}\n" in sum_txt
        assert f"\nBook {b_rom}, Chapter {c_rom} — Notes\n" in not_txt
        assert f".. rubric:: {topic}\n" in not_txt
        assert ".. container:: provenance-colophon\n" in not_txt
        assert "Archival Folio Provenance" not in not_txt
        assert ".. list-table::" not in not_txt.split(".. container:: provenance-colophon", 1)[1]
