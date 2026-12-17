#!/usr/bin/env python3
"""MEGAKENT build and data smoke checks. Run: python3 tests/smoke-check.py"""
import json, pathlib, re, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]
districts = json.loads((root / "kaynak/districts.json").read_text(encoding="utf-8"))
assert len(districts) == 39, f"Expected 39 districts, got {len(districts)}"
names = [d["n"] for d in districts]
assert len(set(names)) == 39, "Duplicate district names"
sources = json.loads((root / "kaynak/data-sources.json").read_text(encoding="utf-8"))
assert sources["population"]["year"] == 2025
assert sum(sources["population"]["districts"].values()) == 15754053
assert len(sources["population"]["districts"]) == 39
html = (root / "index.html").read_text(encoding="utf-8")
assert "__DISTRICTS__" not in html and "__THREE__" not in html and "__ADDONS__" not in html
assert 'id="mExport"' in html and 'id="mImport"' in html
assert "buildHarbors();" in html and "function buildHarbors()" in html
assert "frameBudget=1000/(Q.fps||30)" in html
assert "navigator.deviceMemory" in html
module = re.search(r'<script type="module">(.*?)</script>', html, re.S)
assert module, "Module script missing"
tmp = root / ".syntax-check.mjs"
try:
    tmp.write_text(module.group(1), encoding="utf-8")
    subprocess.run(["node", "--check", str(tmp)], check=True)
finally:
    tmp.unlink(missing_ok=True)
print("OK — 39 districts, generated build, portable saves, JavaScript syntax.")
