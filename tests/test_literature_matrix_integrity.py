"""Guard the literature matrix against duplicate scored entries.

Policy (docs/research/literature-matrix.md header): deduplicate by DOI, then by
normalized title. Pending-reading tables carry no credibility score and are
therefore excluded; a source may be scored once.
"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

MATRIX = Path(__file__).resolve().parents[1] / "docs" / "research" / "literature-matrix.md"
ID = re.compile(r"doi\.org/(10\.[^\s)\]]+)|arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})")
SCORE = re.compile(r"^\s*\**\s*\d+(?:\.\d+)?\s*(?:/\s*10)?")


def scored_rows() -> list[list[str]]:
    rows = []
    for line in MATRIX.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith("| ---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and SCORE.match(cells[-1]):
            rows.append(cells)
    return rows


def test_matrix_has_scored_rows() -> None:
    assert len(scored_rows()) > 50


def test_no_source_is_scored_twice() -> None:
    seen: dict[str, list[str]] = defaultdict(list)
    for cells in scored_rows():
        for doi, arxiv in ID.findall(cells[0]):
            seen[(doi or arxiv).rstrip(".,;").lower()].append(cells[0][:60])
    dupes = {k: v for k, v in seen.items() if len(v) > 1}
    assert not dupes, f"sources scored more than once: {dupes}"


def test_last_updated_header_is_not_older_than_newest_entry() -> None:
    """The header date must track the newest dated '## YYYY-MM-DD ...' section."""
    text = MATRIX.read_text(encoding="utf-8")
    header = re.search(r"^Last updated: (\d{4}-\d{2}-\d{2})$", text, re.MULTILINE)
    assert header, "missing 'Last updated: YYYY-MM-DD' header"
    dated = re.findall(r"^## (\d{4}-\d{2}-\d{2})\b", text, re.MULTILINE)
    assert dated, "no dated entries found"
    assert header.group(1) >= max(dated), (
        f"header {header.group(1)} is older than newest entry {max(dated)}"
    )


def test_every_recent_dated_section_declares_decision_impact() -> None:
    """Sections from 2026-11-26 on must say whether they change any decision."""
    text = MATRIX.read_text(encoding="utf-8")
    missing = []
    for part in re.split(r"(?m)^(?=## )", text):
        m = re.match(r"## (\d{4}-\d{2}-\d{2})", part)
        if m and m.group(1) >= "2026-11-26" and "Decision impact" not in part:
            missing.append(part.splitlines()[0][:80])
    assert not missing, f"sections without a 'Decision impact' statement: {missing}"


def test_credibility_scores_are_between_zero_and_ten() -> None:
    """The matrix policy scores credibility on a 0-10 scale."""
    bad = []
    for cells in scored_rows():
        m = re.match(r"\s*\**\s*(\d+(?:\.\d+)?)", cells[-1])
        if m and not 0 <= float(m.group(1)) <= 10:
            bad.append((cells[0][:60], cells[-1]))
    assert not bad, f"credibility outside 0-10: {bad}"


def test_arxiv_rows_state_their_evidence_status() -> None:
    """Policy: preprints are labelled as such and never passed off as peer-reviewed.

    A scored row whose source is an arXiv link (and not also a DOI link) must say
    'preprint', 'peer-reviewed', 'accepted', 'report', or name a venue/track
    (workshop, track, SANER, ICSE, FSE, ASE, MSR) in its source/status cell.
    """
    unlabeled = []
    for cells in scored_rows():
        src = cells[0] + " " + (cells[1] if len(cells) > 1 else "")
        if "arxiv.org" in cells[0] and "doi.org/10." not in cells[0]:
            if not re.search(r"preprint|peer-reviewed|accepted|report|workshop|track|SANER|ICSE|FSE|ASE|MSR", src, re.I):
                unlabeled.append(cells[0][:70])
    assert not unlabeled, f"arXiv rows without a status label: {unlabeled}"


def test_dated_sections_state_their_search_date() -> None:
    """Each dated section from 2026-11-26 on repeats its date in its opening text."""
    text = MATRIX.read_text(encoding="utf-8")
    stale = []
    for part in re.split(r"(?m)^(?=## )", text):
        m = re.match(r"## (\d{4}-\d{2}-\d{2})", part)
        if m and m.group(1) >= "2026-11-26":
            body = part.split("\n", 1)[1][:400] if "\n" in part else ""
            if m.group(1) not in body:
                stale.append(m.group(1))
    assert not stale, f"sections whose opening text lacks their own date: {stale}"



def test_resolved_pending_candidates_are_scored_and_scored_ones_are_marked_resolved() -> None:
    """A bullet listing an abstract-level (unscored) arXiv candidate must say
    'Resolved' once that ID appears in a scored row."""
    text = MATRIX.read_text(encoding="utf-8")
    scored_ids = {
        (doi or arxiv).lower() for cells in scored_rows() for doi, arxiv in ID.findall(cells[0])
    }
    stale = []
    for line in text.splitlines():
        if not line.startswith("- "):
            continue
        m = re.search(r"arXiv (\d{4}\.\d{4,5})", line)
        if m and m.group(1) in scored_ids and "Resolved" not in line:
            stale.append(m.group(1))
    assert not stale, f"scored but still listed as pending without 'Resolved': {stale}"
