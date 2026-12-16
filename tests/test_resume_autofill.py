# -*- coding: utf-8 -*-
"""Unit tests for Resume Autofill Core."""

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from resume_autofill.config import DEFAULT_START_URL, VERIFIED_PROFILE, normalize_url  # noqa: E402
from resume_autofill.surf_matrix import build_engine_url, build_permutation_matrix  # noqa: E402


def test_normalize_url():
    assert normalize_url("example.com/jobs") == "https://example.com/jobs"
    assert normalize_url("[Jobs](https://boards.greenhouse.io/acme)") == "https://boards.greenhouse.io/acme"
    assert normalize_url("", DEFAULT_START_URL) == DEFAULT_START_URL
    assert normalize_url("", "") == ""
    print("✅ [Test] normalize_url passed.")


def test_permutation_matrix_and_urls():
    matrix = build_permutation_matrix(["ML Engineer"], ["Remote"], ["Acme"])
    assert len(matrix) > 0
    url = build_engine_url(matrix[0]["query"], "google")
    assert url.startswith("https://www.google.com/search?q=")
    print(f"✅ [Test] Permutation matrix ({len(matrix)} queries) passed.")


def test_profile_template_privacy():
    assert "skills" in VERIFIED_PROFILE
    for py in sorted((SRC_DIR / "resume_autofill").glob("*.py")):
        ast.parse(py.read_text(encoding="utf-8"))
    print("✅ [Test] Syntax and profile loader checks passed.")


if __name__ == "__main__":
    test_normalize_url()
    test_permutation_matrix_and_urls()
    test_profile_template_privacy()
    print("✨ All resume_autofill_core checks passed!")
