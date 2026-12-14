#!/usr/bin/env python3
"""Validator for the MLB 1.01 companion material."""
import pathlib, py_compile, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/machine-learning-beginners-course"
ARTEFACT = "rule_vs_fitted.py"
failures = []
for name in ["README.md", "exercise.md", "reference_solution.md", ARTEFACT, "validate.py"]:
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
if not failures:
    out = subprocess.run([sys.executable, str(ROOT / ARTEFACT)], capture_output=True, text=True).stdout
    for expected in ["rows: 20 spam: 11", "rule on learning data: 12 of 14",
                     "chosen line: 4", "rule on test data: 5 of 6",
                     "fitted on test data: 4 of 6"]:
        if expected not in out:
            failures.append(f"artefact output missing: {expected}")
if failures:
    print("FAIL"); [print(" -", f) for f in failures]; sys.exit(1)
print("PASS: all mlb-1.01 files present, non-empty, compile, artefact output matches the lesson, repo URL correct, no placeholders")
