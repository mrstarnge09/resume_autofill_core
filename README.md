# Resume Autofill Core

![Resume Autofill Core](assets/resume_autofill_linkedin_cover.png)

Modular Python job discovery and Gemini-assisted Playwright form autofill toolkit.

---

## Features

- **`config.py`**: Loads candidate profile, education, skills, target roles, global locations, target companies, and URL normalization rules from a gitignored `profile.json` (falling back to `profile.example.json`).
- **`surf_matrix.py`**: Generates structured job & alumni search permutations across LinkedIn, Greenhouse, Lever, Workday, and GitHub.
- **`form_filler.py`**: Scans visible form fields without mutating page attributes, maps answers via Gemini (`gemini-3.8-flash`), and types values or attaches your resume file.
- **`tracker.py`**: Logs search queries, target URLs, and autofill coverage to `applications_log.csv`.
- **`main.py`**: Interactive Playwright CLI to browse search queries or autofill an active job application tab.

---

## Repository Structure

```text
resume_autofill_core/
├── .github/workflows/ci.yml
├── src/
│   └── resume_autofill/
│       ├── __init__.py
│       ├── __main__.py         # `python -m resume_autofill`
│       ├── config.py           # Loads local profile.json safely
│       ├── form_filler.py      # Gemini-backed Playwright form scanner & filler
│       ├── main.py             # Interactive CLI loop
│       ├── surf_matrix.py      # Search query permutation builder
│       └── tracker.py          # CSV application logger
├── tests/
│   └── test_resume_autofill.py
├── .env.example
├── .gitignore                  # Excludes profile.json, *.docx, *.pdf, *.csv
├── LICENSE
├── profile.example.json        # Copy to profile.json and fill with your details
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

## Quick Start

```powershell
git clone https://github.com/mrstarnge09/resume_autofill_core.git
cd resume_autofill_core
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
playwright install chromium
```

1. Create your private local profile (gitignored):
   ```powershell
   copy profile.example.json profile.json
   ```
   Edit `profile.json` with your details and resume filename (keep `profile.json` and your `.docx`/`.pdf` resume untracked).

2. Set your Gemini API key:
   ```powershell
   setx GEMINI_API_KEY "your_api_key"
   ```

3. Run:
   ```powershell
   resume-autofill
   # or: $env:PYTHONPATH="src"; python -m resume_autofill
   ```

---

## Running Tests

```powershell
python tests/test_resume_autofill.py
```
