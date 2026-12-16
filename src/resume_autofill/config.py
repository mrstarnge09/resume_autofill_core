# -*- coding: utf-8 -*-
"""
Configuration and privacy-safe profile loader for resume_autofill_core.
Loads `profile.json` if present (gitignored) and falls back to `profile.example.json`.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

_PKG_DIR = Path(__file__).resolve().parent
REPO_ROOT = _PKG_DIR.parent.parent if _PKG_DIR.parent.name == "src" else Path.cwd()

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
DEFAULT_START_URL = "https://www.linkedin.com/jobs"
LOG_CSV_PATH = str(REPO_ROOT / "applications_log.csv")


def _load_profile_bundle() -> dict:
    env_path = os.environ.get("RESUME_PROFILE_PATH", "").strip()
    candidates = [
        Path(env_path) if env_path else None,
        REPO_ROOT / "profile.json",
        REPO_ROOT / "profile.example.json",
    ]
    for path in candidates:
        if path and path.exists():
            try:
                return json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                pass
    return {"resume_file": "resume.docx", "profile": {"connections_and_alumni": {"connections_1st": [], "alumni_org": ""}}}


_BUNDLE = _load_profile_bundle()
RESUME_FILE_PATH = str((REPO_ROOT / str(_BUNDLE.get("resume_file", "resume.docx"))).resolve())
VERIFIED_PROFILE = _BUNDLE.get("profile", {})

DEFAULT_ROLES = [
    "Data Scientist",
    "Machine Learning Engineer",
    "Python Developer",
]

WORLD_LOCATIONS = [
    "Remote", "Bengaluru", "Hyderabad", "Pune", "Mumbai", "Chennai", "Gurugram",
    "Singapore", "Dubai", "London", "Berlin", "Amsterdam", "Toronto",
    "San Francisco", "New York", "Austin", "Seattle", "Sydney", "Tokyo",
]

SAFE_COMPANIES = [
    "Google", "Microsoft", "Amazon", "Deloitte", "HCLTech", "CGI",
    "Accenture", "Capgemini", "IBM", "Oracle", "SAP", "NVIDIA",
    "Siemens", "Bosch", "Cisco", "Thoughtworks", "Atlassian", "Stripe",
]


def normalize_url(raw_url: str, fallback: str = DEFAULT_START_URL) -> str:
    text = (raw_url or "").strip()
    md_match = re.search(r"\[[^\]]*\]\(([^)]+)\)", text)
    if md_match:
        text = md_match.group(1).strip()
    text = text.strip("<>\"' ")
    if not text:
        text = fallback
    if not text:
        return ""
    if not re.match(r"^https?://", text, flags=re.IGNORECASE):
        text = "https://" + text.lstrip("/")
    return text
