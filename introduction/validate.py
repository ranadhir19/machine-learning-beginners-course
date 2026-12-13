#!/usr/bin/env python3
"""Validator for the Introduction companion material."""
import pathlib, py_compile, sys
ROOT = pathlib.Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/machine-learning-beginners-course"
ARTEFACT = "welcome_check.py"
failures = []
for name in ["README.md", "exercise.md", ARTEFACT, "validate.py"]:
    p = ROOT / name
    if not p.exists() or p.stat().st_size == 0:
        failures.append(f"missing or empty: {name}")
for name in [ARTEFACT, "validate.py"]:
    try:
        py_compile.compile(str(ROOT / name), doraise=True)
    except Exception as e:
        failures.append(f"compile failed {name}: {e}")
readme = (ROOT / "README.md").read_text() if (ROOT / "README.md").exists() else ""
if REPO_URL not in readme:
    failures.append("repo URL not found in README.md")
for p in ROOT.iterdir():
    if p.is_file() and p.name != "validate.py":
        t = p.read_text(errors="ignore")
        for marker in ["TODO_PLACEHOLDER", "REPO LINE TO BE INSERTED", "Lorem ipsum"]:
            if marker in t:
                failures.append(f"placeholder marker {marker} in {p.name}")
if failures:
    print("FAIL"); [print(" -", f) for f in failures]; sys.exit(1)
print("PASS: all introduction files present, non-empty, compile, repo URL correct, no placeholders")
