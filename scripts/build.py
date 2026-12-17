#!/usr/bin/env python3
"""Generate README.md from papers.yaml. Usage: python3 scripts/build.py"""
import re
from pathlib import Path
import yaml  # pip install pyyaml

ROOT = Path(__file__).resolve().parent.parent
data = yaml.safe_load((ROOT / "papers.yaml").read_text())
header = (ROOT / "scripts" / "header.md").read_text()

def anchor(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")

out = [header.rstrip(), "", "## Contents", ""]
total = 0
for sec in data["sections"]:
    out.append(f"- [{sec['name']}](#{anchor(sec['name'])}) ({len(sec['papers'])})")
for sec in data["sections"]:
    out += ["", f"## {sec['name']}", ""]
    for p in sorted(sec["papers"], key=lambda p: -p["year"]):
        total += 1
        out.append(f"- [{p['title']}]({p['url']}) — {p['authors']}. *{p['venue']} {p['year']}*")
        if p.get("note"):
            out.append(f"  > {p['note']}")
out += ["", "---", f"*{total} papers. Generated from `papers.yaml` — do not edit README.md by hand.*", ""]
(ROOT / "README.md").write_text("\n".join(out))
print(f"README.md written: {total} papers")
