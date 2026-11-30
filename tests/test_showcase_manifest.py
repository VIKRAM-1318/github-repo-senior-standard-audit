"""Verification tests for the showcase sample manifest and scoring math."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_required_showcase_files_present() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE.md").is_file()
    assert (ROOT / ".gitignore").is_file()


def test_sample_manifest_scoring_math() -> None:
    manifest = json.loads((ROOT / "examples" / "sample_manifest.json").read_text(encoding="utf-8"))
    total_deduction = sum(item["deduction"] for item in manifest["expected_findings"])
    assert total_deduction == 72
    assert 100 - total_deduction == manifest["expected_score"]
    assert manifest["expected_verdict"] == "FAIL"
    assert len(manifest["expected_findings"]) == 9
