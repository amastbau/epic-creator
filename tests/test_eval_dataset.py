#!/usr/bin/env python3
"""Pin the eval dataset's annotations and structure."""

from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
CASES = REPO / "eval" / "cases"
REAL_COMPONENTS = REPO / "eval" / "shared" / "real" / "rhai-components.txt"

SME_CASES = {
    "case-022-real-kueue-scheduling-visibility-ui",
    "case-024-real-default-vector-store",
    "case-025-real-eval-job-progress-ui",
    "case-030-real-operator-structured-logging",
}


def _case_dirs():
    return sorted(p for p in CASES.iterdir() if p.is_dir() and p.name.startswith("case-"))


def _annotations(case_dir):
    return yaml.safe_load((case_dir / "annotations.yaml").read_text())


def _lines(path):
    return [line.strip() for line in path.read_text().splitlines() if line.strip()]


def _frontmatter(path):
    text = path.read_text()
    assert text.startswith("---\n"), path
    return yaml.safe_load(text.split("---\n", 2)[1])


REAL_DIRS = [p for p in _case_dirs() if _annotations(p)["tier"] == "real"]


@pytest.mark.parametrize("case_dir", _case_dirs(), ids=lambda p: p.name)
def test_annotations_carry_judge_gates(case_dir):
    ann = _annotations(case_dir)
    assert ann["tier"] in ("synthetic", "real")

    strat = case_dir / "artifacts" / "strat-tasks" / f"{ann['strat_id']}.md"
    assert strat.is_file(), f"{case_dir.name}: no strategy file for {ann['strat_id']}"
    assert _frontmatter(strat)["strat_id"] == ann["strat_id"]

    # component_vocabulary grades against this list; it must mirror the
    # component file the case provisions for the skill.
    assert ann["valid_components"] == _lines(case_dir / ".context" / "rhai-components.txt")
    if ann["tier"] == "real":
        assert ann["valid_components"] == _lines(REAL_COMPONENTS)

    if case_dir.name in SME_CASES:
        assert ann.get("sme_substantive") is True
    else:
        assert "sme_substantive" not in ann


def test_tiers_match_strategy_keys():
    """Real snapshots are re-keyed into RHAISTRAT-80xx; synthetic ones use 90xx."""
    anns = {p.name: _annotations(p) for p in _case_dirs()}
    for name, ann in anns.items():
        expected = "real" if ann["strat_id"].startswith("RHAISTRAT-80") else "synthetic"
        assert ann["tier"] == expected, name
    assert sum(a["tier"] == "real" for a in anns.values()) == 10


def test_quick_mode_names_existing_cases():
    names = _lines(CASES / "quick-mode.txt")
    assert names, "quick-mode.txt is empty"
    assert all((CASES / n).is_dir() for n in names), names


