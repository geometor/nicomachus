"""Deterministic source-first Book Codex assembler for Nicomachus's *Introduction to Arithmetic*.

Compiles 100% of the Book Codex under ``docsrc/introductio_arithmetica/`` directly from the
dual archival witness folio layers under ``resources/introductio_arithmetica/`` (D'Ooge 1926,
348 scans) and ``resources/hoche_1866/`` (Hoche 1866 Teubner Greek, 224 scans):

- Book Root (``index.rst``), Book I (``book_01/index.rst``), and Book II
  (``book_02/index.rst``) ``.. collection::`` containers via ``sync_collection_containers``
- Greek title page (``title-el.rst``) and all three container analytical summaries
  (``summary.rst``, ``book_01/summary.rst``, ``book_02/summary.rst``)
- All 52 treatise chapters (Book I Chs. 1–23, Book II Chs. 1–29) across 4 synchronized tracks:

  - ``index.rst``: de-paginated English text compiled directly from
    ``resources/introductio_arithmetica/folios/<NNNN>.rst`` with lossless mid-page
    boundary slicing and cross-folio hyphen/paragraph healing
  - ``el.rst``: de-paginated verbatim Hoche 1866 Greek text compiled directly from
    ``resources/hoche_1866/folios/<NNNN>.rst`` with lossless mid-page boundary slicing
    and cross-folio Greek hyphen/paragraph healing
  - ``summary.rst``: analytical summary compiled from ``summaries/book_XX/ch_YY.rst``
  - ``notes.rst``: scholarly commentary compiled from ``notes/book_XX/ch_YY.rst`` plus a
    compact zero-table ``.. container:: provenance-colophon`` (generated via
    ``photon_platform.publish.folio_assemble.render_provenance_colophon``) linking both
    D'Ooge 1926 and Hoche 1866 witness assets on GitHub and Internet Archive
- Calibrated ``.euclid-graphic`` ``<NNNN>.g<k>.svg`` diagrams synced from both folio layers
  (pruning superseded routine diagram ``.g<k>.png`` bitmaps from ``docsrc/`` while keeping
  archival scan crops intact under ``resources/``)

Usage::

    python -m geometor.nicomachus.assemble --check
    python -m geometor.nicomachus.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        audit_edition_structure,
        render_provenance_colophon,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        audit_edition_structure,
        render_provenance_colophon,
        sync_collection_containers,
    )

EDITION_SLUG = "introductio_arithmetica"
HOCHE_EDITION_SLUG = "hoche_1866"
BOOK_DOCSRC = "introductio_arithmetica"
UNIT_TRACKS = "English: index | Greek: el | Summary: summary | Notes: notes"
GH_ORG = "geometor"
GH_REPO = "nicomachus"
GH_BRANCH = "main"
DOOGE_IA_BASE = "https://archive.org/details/NicomachusIntroToArithmetic"
HOCHE_IA_BASE = "https://archive.org/details/introductionisar00nicouoft"

ROMAN_NUMERALS: tuple[str, ...] = (
    "",
    "I",
    "II",
    "III",
    "IV",
    "V",
    "VI",
    "VII",
    "VIII",
    "IX",
    "X",
    "XI",
    "XII",
    "XIII",
    "XIV",
    "XV",
    "XVI",
    "XVII",
    "XVIII",
    "XIX",
    "XX",
    "XXI",
    "XXII",
    "XXIII",
    "XXIV",
    "XXV",
    "XXVI",
    "XXVII",
    "XXVIII",
    "XXIX",
)
GREEK_NUMERALS: tuple[str, ...] = (
    "",
    "αʹ",
    "βʹ",
    "γʹ",
    "δʹ",
    "εʹ",
    "ϛʹ",
    "ζʹ",
    "ηʹ",
    "θʹ",
    "ιʹ",
    "ιαʹ",
    "ιβʹ",
    "ιγʹ",
    "ιδʹ",
    "ιεʹ",
    "ιϛʹ",
    "ιζʹ",
    "ιηʹ",
    "ιθʹ",
    "κʹ",
    "καʹ",
    "κβʹ",
    "κγʹ",
    "κδʹ",
    "κεʹ",
    "κϛʹ",
    "κζʹ",
    "κηʹ",
    "κθʹ",
)

_FOLIO_META_LINE_RE = re.compile(
    r"^:(?:folio|page|section|language|book|title|unit|kind|status|signature):(?:\s|$)"
)
_DIRECTIVE_START_RE = re.compile(r"^\.\.\s+[a-zA-Z0-9_-]+::")
_INLINE_FOLIO_DIRECTIVE_RE = re.compile(r"^\.\.\s+folio::")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#*`]{3,}$")
_TRANSITION_RE = re.compile(r"^-{4,}$")
_CHAPTER_RUBRIC_RE = re.compile(r"^\.\.\s+rubric::\s*Book\s+(?:I|II),\s+Chapter\s+\d+\s*$")
_HYPHEN_END_RE = re.compile(r"([A-Za-z\u00C0-\u024F\u0370-\u03FF\u1F00-\u1FFF])[-‐]\s*$")
_TERMINAL_PUNCT_RE = re.compile(r"[.?!:;]$")
_GREEK_TERMINAL_PUNCT_RE = re.compile(r"[.;?!]$")
_TRAILING_CLOSERS_RE = re.compile(r"(\*|\)|\]|\"|\u201d|\u2019|')+\s*$")
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
_PICTURE_SVG_RE = re.compile(r"^\.\.\s+picture::\s*(\d{4}\.g\d+\.svg)\s*$", re.MULTILINE)
_PICTURE_PNG_RE = re.compile(r"^\.\.\s+picture::\s*(\d{4}\.g\d+\.png)\s*$")

__all__ = [
    "BOOK_DOCSRC",
    "EDITION_SLUG",
    "GREEK_NUMERALS",
    "HOCHE_EDITION_SLUG",
    "ROMAN_NUMERALS",
    "UNIT_TRACKS",
    "assemble_all",
    "assemble_book",
    "assemble_edition",
    "compile_unit_el_body",
    "compile_unit_en_body",
    "default_repo_root",
    "main",
]


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/nicomachus`` repository."""
    return Path(__file__).resolve().parents[3]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    """Write ``content`` to ``path`` when ``write`` is True and bytes differ."""
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_bytes_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    """Copy binary/text bytes from ``src`` to ``dst`` when differing."""
    src_bytes = src.read_bytes()
    existing = dst.read_bytes() if dst.is_file() else None
    changed = existing != src_bytes
    if write and changed:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src_bytes)
    return changed


def _rst_heading(title: str, char: str = "=") -> str:
    """Format an underlined RST heading."""
    clean = " ".join(title.splitlines()).strip()
    return f"{clean}\n{char * max(len(clean), 4)}"


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    """Format ordered ``:key: value`` RST frontmatter lines, omitting empty values."""
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _dedupe_anchors(anchors: list[str]) -> list[str]:
    """Return case-insensitively deduplicated Sphinx anchor names preserving order."""
    out: list[str] = []
    seen: set[str] = set()
    for anc in anchors:
        clean = anc.strip().lstrip("_").rstrip(":")
        key = clean.lower()
        if clean and key not in seen:
            seen.add(key)
            out.append(clean)
    return out


def _strip_inline_folio_directives(body: str) -> str:
    """Remove any stray inline ``.. folio::`` directive blocks from prose."""
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        if _INLINE_FOLIO_DIRECTIVE_RE.match(lines[i].strip()):
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    i += 1
                    break
                if nxt.startswith((" ", "\t")):
                    i += 1
                    continue
                break
            continue
        out.append(lines[i])
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def _clean_folio_lines(text: str) -> list[str]:
    """Strip leading folio field-list metadata lines from a ``<NNNN>.rst`` file."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if i > 1:
                break
            continue
        if _FOLIO_META_LINE_RE.match(s):
            i += 1
            continue
        break
    while i < len(lines) and not lines[i].strip():
        i += 1
    return lines[i:]


def _slice_folio_lines(
    lines: list[str],
    *,
    start_marker: str | None = None,
    end_marker: str | None = None,
) -> list[str]:
    """Slice a single folio's cleaned lines losslessly between ``start_marker`` and ``end_marker``."""
    out = list(lines)
    if start_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(start_marker):
                out = out[idx:]
                break
    if end_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(end_marker):
                cut = idx
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                if cut > 0 and _TRANSITION_RE.match(out[cut - 1].strip()):
                    cut -= 1
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                out = out[:cut]
                break
    return out


def _split_rst_blocks(lines: list[str]) -> list[str]:
    """Split RST lines into indentation-aware blocks preserving multi-line directives."""
    blocks: list[str] = []
    n = len(lines)
    i = 0
    while i < n:
        while i < n and not lines[i].strip():
            i += 1
        if i >= n:
            break
        if _DIRECTIVE_START_RE.match(lines[i]):
            start = i
            i += 1
            while i < n:
                if lines[i].strip() and not lines[i].startswith((" ", "\t")):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
        else:
            start = i
            i += 1
            while i < n and lines[i].strip():
                if _DIRECTIVE_START_RE.match(lines[i]):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
    return blocks


def _is_heading_block(block: str) -> bool:
    """Return True when ``block`` is an underlined or overlined RST section heading."""
    ls = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
    if len(ls) == 2 and _HEADING_UNDERLINE_RE.match(ls[1].strip()):
        return True
    return bool(
        len(ls) == 3
        and _HEADING_UNDERLINE_RE.match(ls[0].strip())
        and _HEADING_UNDERLINE_RE.match(ls[2].strip())
    )


_SECTION_NUM_START_RE = re.compile(r"^\*\*\d+(?:[–-]\d+)?\.\*\*")


def _is_structural_block(block: str, *, as_next: bool = False) -> bool:
    """Return True when ``block`` must not be merged as continuation prose."""
    s = block.strip()
    if not s or _is_heading_block(s):
        return True
    if _TRANSITION_RE.match(s) or s == "* * *":
        return True
    first = s.splitlines()[0].lstrip()
    if _DIRECTIVE_START_RE.match(first) or first.startswith(("| ", "|", "+-", ".. _", ".. [")):
        return True
    if as_next and _SECTION_NUM_START_RE.match(first):
        return True
    return bool(_LIST_ITEM_RE.match(first))


def _should_merge_prose(prev: str, nxt: str, *, greek: bool = False) -> bool:
    """Determine whether ``nxt`` continues ``prev`` across a folio page boundary."""
    if _is_structural_block(prev, as_next=False) or _is_structural_block(nxt, as_next=True):
        return False
    if _HYPHEN_END_RE.search(prev):
        return True
    tail = _TRAILING_CLOSERS_RE.sub("", prev.strip())
    term_re = _GREEK_TERMINAL_PUNCT_RE if greek else _TERMINAL_PUNCT_RE
    return bool(tail and not term_re.search(tail))


def _join_prose(prev: str, nxt: str) -> str:
    """Join continuation prose across a folio boundary, healing trailing hyphens."""
    p = prev.rstrip()
    n = nxt.strip()
    if _HYPHEN_END_RE.search(p):
        return _HYPHEN_END_RE.sub(r"\1", p) + n
    return f"{p} {n}"


def _compile_folios_body(
    fids: list[str],
    folios_dir: Path,
    *,
    start_marker: str | None = None,
    end_marker: str | None = None,
    greek: bool = False,
) -> str:
    """Compile de-paginated RST body for a chapter from ordered per-folio ``<NNNN>.rst`` files."""
    assembled: list[str] = []
    for idx, fid in enumerate(fids):
        folio_path = folios_dir / f"{fid}.rst"
        raw_lines = _clean_folio_lines(folio_path.read_text(encoding="utf-8"))
        sliced = _slice_folio_lines(
            raw_lines,
            start_marker=start_marker if idx == 0 else None,
            end_marker=end_marker if idx == len(fids) - 1 else None,
        )
        blocks = _split_rst_blocks(sliced)
        filtered: list[str] = []
        for blk in blocks:
            s = blk.strip()
            if _CHAPTER_RUBRIC_RE.match(s):
                continue
            if _PICTURE_PNG_RE.match(s.splitlines()[0].strip()):
                continue
            filtered.append(blk)
        if not filtered:
            continue

        if assembled:
            # Handle a floating calibrated diagram sitting at top of the next folio while prose continues
            pic_prefix: list[str] = []
            while filtered and filtered[0].strip().startswith(".. picture::"):
                pic_prefix.append(filtered.pop(0))
            if filtered and _should_merge_prose(assembled[-1], filtered[0], greek=greek):
                assembled[-1] = _join_prose(assembled[-1], filtered[0])
                filtered = filtered[1:]
                assembled.extend(pic_prefix)
            else:
                assembled.extend(pic_prefix)
        assembled.extend(filtered)

    while assembled and _TRANSITION_RE.match(assembled[0].strip()):
        assembled.pop(0)
    while assembled and _TRANSITION_RE.match(assembled[-1].strip()):
        assembled.pop()

    return "\n\n".join(assembled).strip()


def compile_unit_en_body(unit: dict[str, Any], dooge_folios_dir: Path) -> str:
    """Compile de-paginated English RST body for one chapter from ``resources/introductio_arithmetica/folios/``.

    Args:
        unit: Chapter metadata entry from ``resources/introductio_arithmetica/structure_map.json``.
        dooge_folios_dir: Path to ``resources/introductio_arithmetica/folios``.

    Returns:
        De-paginated English RST body string with healed cross-folio paragraphs and hyphens.
    """
    return _compile_folios_body(
        [str(f) for f in unit.get("folios") or []],
        dooge_folios_dir,
        start_marker=unit.get("start_marker"),
        end_marker=unit.get("end_marker"),
        greek=False,
    )


def compile_unit_el_body(unit: dict[str, Any], hoche_folios_dir: Path) -> str:
    """Compile de-paginated Hoche 1866 Greek RST body for one chapter from ``resources/hoche_1866/folios/``.

    Args:
        unit: Chapter metadata entry from ``resources/introductio_arithmetica/structure_map.json``.
        hoche_folios_dir: Path to ``resources/hoche_1866/folios``.

    Returns:
        De-paginated verbatim Greek RST body string with healed cross-folio paragraphs and hyphens.
    """
    return _compile_folios_body(
        [str(f) for f in unit.get("hoche_folios") or []],
        hoche_folios_dir,
        start_marker=unit.get("hoche_start_marker"),
        end_marker=unit.get("hoche_end_marker"),
        greek=True,
    )


def _build_folio_records(
    fids: list[str],
    folios_dir: Path,
    fmap: dict[str, Any],
) -> list[FolioRecord]:
    """Construct symlink-safe :class:`FolioRecord` instances for provenance colophon rendering."""
    return [
        FolioRecord(
            folio_id=fid,
            rst_path=folios_dir / f"{fid}.rst",
            png_path=None,
            notes_path=folios_dir / f"{fid}.notes.rst",
            json_path=folios_dir / f"{fid}.json",
            page=str((fmap.get(fid) or {}).get("page") or ""),
        )
        for fid in fids
    ]


def _render_provenance_colophon(
    dooge_folios: list[str],
    dooge_folios_dir: Path,
    dooge_fmap: dict[str, Any],
    hoche_folios: list[str],
    hoche_folios_dir: Path,
    hoche_fmap: dict[str, Any],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
) -> str:
    """Render compact zero-table dual-witness provenance colophon via ``render_provenance_colophon``."""
    dooge_col = render_provenance_colophon(
        _build_folio_records(dooge_folios, dooge_folios_dir, dooge_fmap),
        repo_root=repo_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        gh_branch=GH_BRANCH,
        unit_rel_docsrc=unit_rel_docsrc,
    )
    hoche_col = render_provenance_colophon(
        _build_folio_records(hoche_folios, hoche_folios_dir, hoche_fmap),
        repo_root=repo_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        gh_branch=GH_BRANCH,
    )
    paragraphs: list[str] = []
    for label, col, ia_base, fids, fmap in (
        ("D'Ooge 1926", dooge_col, DOOGE_IA_BASE, dooge_folios, dooge_fmap),
        ("Hoche 1866", hoche_col, HOCHE_IA_BASE, hoche_folios, hoche_fmap),
    ):
        body_lines = [ln.strip() for ln in col.splitlines()[2:] if ln.strip()]
        if not body_lines:
            continue
        line = (
            body_lines[0]
            .replace("**Archival Provenance:**", f"**Archival Provenance ({label}):**")
            .replace(
                "`Inspect witness scans & transcriptions on GitHub <",
                f"`{label} witness on GitHub <",
            )
            .replace(">`_", ">`__")
        )
        if fids:
            first_entry = fmap.get(fids[0]) or {}
            ia_url = str(first_entry.get("url") or f"{ia_base}/page/n{int(fids[0]) - 1}/mode/1up")
            line = line.rstrip(".") + f" · `Internet Archive ({label}) <{ia_url}>`__."
        paragraphs.append(f"   {line}")
    if not paragraphs:
        return ""
    return ".. container:: provenance-colophon\n\n" + "\n\n".join(paragraphs) + "\n"


def _render_thematic_picture(pic: dict[str, str] | None) -> str:
    """Format an optional chapter-opening thematic ``.. picture::`` block."""
    if not pic or not pic.get("src"):
        return ""
    lines = [f".. picture:: {pic['src']}"]
    if pic.get("alt"):
        lines.append(f"   :alt: {pic['alt']}")
    if pic.get("caption"):
        lines.append(f"   :caption: {pic['caption']}")
    return "\n".join(lines)


def _sync_unit_svgs(
    unit_dir: Path,
    referenced_svgs: list[str],
    dooge_folios_dir: Path,
    hoche_folios_dir: Path,
    *,
    write: bool,
) -> list[str]:
    """Copy referenced calibrated ``.g<k>.svg`` files into ``unit_dir`` and prune superseded diagram PNGs."""
    changed: list[str] = []
    for svg_name in sorted(set(referenced_svgs)):
        fid = svg_name.split(".")[0]
        src_dir = hoche_folios_dir if int(fid) < 190 else dooge_folios_dir
        src_svg = src_dir / svg_name
        if src_svg.is_file():
            if _copy_bytes_if_changed(src_svg, unit_dir / svg_name, write=write):
                changed.append(svg_name)

    # Prune superseded routine diagram *.g*.png files from docsrc/ unit directory
    if unit_dir.is_dir():
        for png_path in sorted(unit_dir.glob("[0-9][0-9][0-9][0-9].g*.png")):
            changed.append(f"prune:{png_path.name}")
            if write:
                png_path.unlink()

    return changed


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble ``docsrc/introductio_arithmetica/`` deterministically from both archival folio layers.

    Args:
        repo_root: Path to repository root (defaults to the ``geometor/nicomachus`` checkout).
        write: When ``True`` (and ``check`` is ``False``), write updated files to disk.
        check: Dry-run mode reporting any drift in ``diffs`` without modifying files.

    Returns:
        Structured assembly report dict compatible with ``publish assemble --check``.
    """
    do_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root else default_repo_root()
    dooge_dir = root / "resources" / EDITION_SLUG
    hoche_dir = root / "resources" / HOCHE_EDITION_SLUG
    dooge_folios_dir = dooge_dir / "folios"
    hoche_folios_dir = hoche_dir / "folios"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((dooge_dir / "structure_map.json").read_text(encoding="utf-8"))
    dooge_fmap_raw = json.loads((dooge_dir / "folio_map.json").read_text(encoding="utf-8"))
    dooge_fmap: dict[str, Any] = (
        dooge_fmap_raw.get("folios") if isinstance(dooge_fmap_raw.get("folios"), dict) else dooge_fmap_raw
    )
    hoche_fmap_raw = json.loads((hoche_dir / "folio_map.json").read_text(encoding="utf-8"))
    hoche_fmap: dict[str, Any] = (
        hoche_fmap_raw.get("folios") if isinstance(hoche_fmap_raw.get("folios"), dict) else hoche_fmap_raw
    )

    intro_audit = audit_edition_structure(dooge_dir)
    hoche_audit = audit_edition_structure(hoche_dir)
    audit_ok = bool(intro_audit.get("ok")) and bool(hoche_audit.get("ok"))

    containers: list[dict[str, Any]] = list(smap.get("collections") or [])
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])

    diffs: list[str] = []
    written_files: list[str] = []

    # 1. Sync declarative .. collection:: containers (Book Root, Book I, Book II)
    coll_results = sync_collection_containers(book_docsrc, containers, write=do_write)
    for cr in coll_results:
        if cr.get("changed"):
            rel_c = str(cr.get("path") or "index.rst")
            diffs.append(rel_c)
            if do_write:
                written_files.append(rel_c)

    # 2. Sync Greek Title Page (title-el.rst) & 3 container summaries
    static_sources = [
        (dooge_dir / "apparatus" / "title-el.rst", book_docsrc / "title-el.rst", "title-el.rst"),
        (dooge_dir / "summaries" / "index.rst", book_docsrc / "summary.rst", "summary.rst"),
        (
            dooge_dir / "summaries" / "book_01" / "index.rst",
            book_docsrc / "book_01" / "summary.rst",
            "book_01/summary.rst",
        ),
        (
            dooge_dir / "summaries" / "book_02" / "index.rst",
            book_docsrc / "book_02" / "summary.rst",
            "book_02/summary.rst",
        ),
    ]
    for src_path, dst_path, rel_label in static_sources:
        if src_path.is_file():
            content = src_path.read_text(encoding="utf-8").rstrip() + "\n"
            if _write_if_changed(dst_path, content, write=do_write):
                diffs.append(rel_label)
                if do_write:
                    written_files.append(rel_label)

    # 3. Compile all 52 chapters across 4 synchronized tracks + calibrated SVG vectors
    units_out: list[dict[str, Any]] = []
    for umeta in smap_units:
        slug = str(umeta["slug"])
        bname = str(umeta["book"])
        bnum = int(umeta["book_num"])
        cnum = int(umeta["chapter"])
        order_val = int(umeta["order"])
        canon_id = str(umeta["canonical_id"])
        excerpt = str(umeta["excerpt"])
        unit_dir = book_docsrc / slug

        dooge_fids: list[str] = [str(f) for f in umeta.get("folios") or []]
        hoche_fids: list[str] = [str(f) for f in umeta.get("hoche_folios") or []]
        dooge_refs = [f"{EDITION_SLUG}:{f}" for f in dooge_fids]
        hoche_refs = [f"{HOCHE_EDITION_SLUG}:{f}" for f in hoche_fids]
        dooge_first = dooge_refs[0] if dooge_refs else ""
        dooge_csv = ", ".join(dooge_refs)
        hoche_first = hoche_refs[0] if hoche_refs else ""
        hoche_csv = ", ".join(hoche_refs)

        b_rom = "I" if bnum == 1 else "II"
        b_el = "Αʹ" if bnum == 1 else "Βʹ"
        c_rom = ROMAN_NUMERALS[cnum]
        c_el = GREEK_NUMERALS[cnum]
        topic = str(umeta.get("topic") or "").strip()

        en_heading = str(umeta.get("heading") or f"Chapter {c_rom}")
        en_title = str(umeta.get("title") or f"Book {b_rom}, Chapter {c_rom}")
        en_bc = str(umeta.get("breadcrumb_title") or en_heading)

        el_heading = str(umeta.get("heading_el") or f"Κεφάλαιον {c_el}")
        el_title = str(umeta.get("title_el") or f"Βιβλίον {b_el}, Κεφάλαιον {c_el}")
        el_bc = str(umeta.get("breadcrumb_title_el") or el_heading)

        changed_files: list[str] = []

        # Track 1: English (index.rst) compiled directly from resources/introductio_arithmetica/folios/
        en_body = compile_unit_en_body(umeta, dooge_folios_dir)
        en_fm_rows: list[tuple[str, str]] = [
            ("order", str(order_val)),
            ("layout", "book"),
            ("breadcrumb_title", en_bc),
            ("title", en_title),
            ("canonical_id", canon_id),
            ("original_id", str(umeta["original_id"])),
            ("folio", dooge_first),
            ("folios", dooge_csv),
        ]
        if umeta.get("hero"):
            en_fm_rows.append(("hero", str(umeta["hero"])))
        en_fm_rows.extend(
            [
                ("tracks", UNIT_TRACKS),
                ("excerpt", excerpt),
            ]
        )
        en_anchors = _dedupe_anchors(list(umeta.get("anchors_en") or []))
        en_parts: list[str] = [_format_frontmatter(en_fm_rows)]
        if en_anchors:
            en_parts.append("\n".join(f".. _{a}:" for a in en_anchors))
        en_parts.append(_rst_heading(en_heading, "="))
        thematic_block = _render_thematic_picture(umeta.get("thematic_picture"))
        if thematic_block:
            en_parts.append(thematic_block)
        en_parts.append(en_body)
        en_parts.append(".. toctree::\n   :hidden:\n\n   el\n   summary\n   notes")
        rendered_en = "\n\n".join(p for p in en_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "index.rst", rendered_en, write=do_write):
            changed_files.append("index.rst")

        # Track 2: Greek (el.rst) compiled directly from resources/hoche_1866/folios/
        el_body = compile_unit_el_body(umeta, hoche_folios_dir)
        el_fm_rows: list[tuple[str, str]] = [
            ("order", str(order_val)),
            ("layout", "book"),
            ("language", "el"),
            ("breadcrumb_title", el_bc),
            ("title", el_title),
            ("canonical_id", canon_id),
            ("original_id", str(umeta["original_id_el"])),
            ("folio", hoche_first),
            ("folios", hoche_csv),
        ]
        if umeta.get("hero_el"):
            el_fm_rows.append(("hero", str(umeta["hero_el"])))
        el_fm_rows.extend(
            [
                ("tracks", UNIT_TRACKS),
                ("excerpt", excerpt),
            ]
        )
        el_anchors = _dedupe_anchors(list(umeta.get("anchors_el") or []))
        el_parts: list[str] = [_format_frontmatter(el_fm_rows)]
        if el_anchors:
            el_parts.append("\n".join(f".. _{a}:" for a in el_anchors))
        el_parts.append(_rst_heading(el_heading, "="))
        el_parts.append(
            f".. rubric:: *Ἀριθμητικὴ Εἰσαγωγή*, Βιβλίον {b_el}, {el_heading} (ἔκδ. R. Hoche, Teubner, 1866)"
        )
        if thematic_block:
            el_parts.append(thematic_block)
        el_parts.append(".. rst-class:: greek-source")
        el_parts.append(el_body)
        rendered_el = "\n\n".join(p for p in el_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "el.rst", rendered_el, write=do_write):
            changed_files.append("el.rst")

        # Track 3: Analytical Summary (summary.rst)
        sum_src = dooge_dir / "summaries" / bname / f"ch_{cnum:02d}.rst"
        sum_body = _strip_inline_folio_directives(sum_src.read_text(encoding="utf-8")) if sum_src.is_file() else ""
        sum_fm_rows: list[tuple[str, str]] = [
            ("order", str(order_val)),
            ("layout", "book"),
            ("type", "summary"),
            ("breadcrumb_title", str(umeta["breadcrumb_title_summary"])),
            ("title", str(umeta["title_summary"])),
            ("canonical_id", canon_id),
            ("original_id", str(umeta["original_id"])),
            ("folio", dooge_first),
            ("folios", dooge_csv),
            ("tracks", UNIT_TRACKS),
            ("excerpt", excerpt),
        ]
        sum_anchors = _dedupe_anchors(list(umeta.get("anchors_summary") or []))
        sum_parts: list[str] = [_format_frontmatter(sum_fm_rows)]
        if sum_anchors:
            sum_parts.append("\n".join(f".. _{a}:" for a in sum_anchors))
        sum_parts.append(_rst_heading(str(umeta["title_summary"]), "="))
        if topic:
            sum_parts.append(f".. rubric:: {topic}")
        sum_parts.append(sum_body)
        rendered_sum = "\n\n".join(p for p in sum_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=do_write):
            changed_files.append("summary.rst")

        # Track 4: Scholarly Notes + Compact Dual-Witness Provenance Colophon (notes.rst)
        not_src = dooge_dir / "notes" / bname / f"ch_{cnum:02d}.rst"
        not_body = _strip_inline_folio_directives(not_src.read_text(encoding="utf-8")) if not_src.is_file() else ""
        not_body = re.split(
            r"\n+(?:Archival Folio Provenance\n-+|\.\.\s+container::\s+provenance-colophon\b)",
            not_body,
        )[0].strip()
        not_fm_rows: list[tuple[str, str]] = [
            ("order", str(order_val)),
            ("layout", "book"),
            ("type", "notes"),
            ("breadcrumb_title", str(umeta["breadcrumb_title_notes"])),
            ("title", str(umeta["title_notes"])),
            ("canonical_id", canon_id),
            ("original_id", str(umeta["original_id"])),
            ("folio", dooge_first),
            ("folios", dooge_csv),
            ("tracks", UNIT_TRACKS),
            ("excerpt", excerpt),
        ]
        not_anchors = _dedupe_anchors(list(umeta.get("anchors_notes") or []))
        prov_colophon = _render_provenance_colophon(
            dooge_fids,
            dooge_folios_dir,
            dooge_fmap,
            hoche_fids,
            hoche_folios_dir,
            hoche_fmap,
            repo_root=root,
            unit_rel_docsrc=f"{BOOK_DOCSRC}/{slug}",
        )
        not_parts: list[str] = [_format_frontmatter(not_fm_rows)]
        if not_anchors:
            not_parts.append("\n".join(f".. _{a}:" for a in not_anchors))
        not_parts.append(_rst_heading(str(umeta["title_notes"]), "="))
        if topic:
            not_parts.append(f".. rubric:: {topic}")
        not_parts.append(not_body)
        if prov_colophon:
            not_parts.append(prov_colophon.strip())
        rendered_not = "\n\n".join(p for p in not_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=do_write):
            changed_files.append("notes.rst")

        # Sync calibrated .g<k>.svg graphics referenced in EN/EL and prune superseded diagram PNGs
        referenced_svgs = _PICTURE_SVG_RE.findall(rendered_en) + _PICTURE_SVG_RE.findall(rendered_el)
        svg_changes = _sync_unit_svgs(
            unit_dir,
            referenced_svgs,
            dooge_folios_dir,
            hoche_folios_dir,
            write=do_write,
        )
        changed_files.extend(svg_changes)

        for cf in changed_files:
            rel_u = f"{slug}/{cf}"
            diffs.append(rel_u)
            if do_write:
                written_files.append(rel_u)

        units_out.append(
            {
                "unit": slug,
                "canonical_id": canon_id,
                "folios": dooge_fids,
                "hoche_folios": hoche_fids,
                "pages": str(umeta.get("pages") or ""),
                "hoche_pages": str(umeta.get("hoche_pages") or ""),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": intro_audit,
        "hoche_audit": hoche_audit,
        "audit_ok": audit_ok,
        "ok": audit_ok and (do_write or not diffs),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "units_count": len(units_out),
        "diffs": [] if do_write else diffs,
        "written": written_files,
    }


def assemble_book(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Alias for :func:`assemble_edition` matching the canonical single-book hook."""
    return assemble_edition(repo_root=repo_root, write=write, check=check)


def assemble_all(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble all source-backed editions in ``geometor/nicomachus``."""
    return assemble_edition(repo_root=repo_root, write=write, check=check)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.nicomachus.assemble``."""
    parser = argparse.ArgumentParser(
        description="Assemble docsrc/introductio_arithmetica/ deterministically from archival folios.",
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Path to repository root (default: auto-detected).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and check for diffs without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly report.",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, write=not args.check, check=args.check)
    if args.as_json:
        print(json.dumps(res, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        ia = res["audit"]
        ha = res["hoche_audit"]
        print(
            f"[{mode}] nicomachus:{EDITION_SLUG}: "
            f"dooge={ia['content_folios']}/{ia['total_scans']}, "
            f"hoche={ha['content_folios']}/{ha['total_scans']}, "
            f"units={res['units_count']}, diffs={len(res['diffs'])}, audit_ok={res['audit_ok']}"
        )
        for d in res["diffs"][:15]:
            print(f"  ! diff -> {d}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
