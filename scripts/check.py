"""Validate the library: every prompt has the required sections and every skill
has valid Agent Skills frontmatter (https://agentskills.io/specification).

Usage: python scripts/check.py      (exit status 1 on any problem)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPT_SECTIONS = ["## Prompt", "## Have ready", "## Check the output"]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
problems = []

for p in sorted((ROOT / "prompts").rglob("*.md")):
    text = p.read_text(encoding="utf-8")
    rel = p.relative_to(ROOT)
    if not text.startswith("# "):
        problems.append(f"{rel}: must start with a '# ' title")
    for s in PROMPT_SECTIONS:
        if s not in text:
            problems.append(f"{rel}: missing section '{s}'")
    if "```text" not in text:
        problems.append(f"{rel}: prompt must be in a ```text block")
    if "{{" in text:
        problems.append(f"{rel}: has a {{{{placeholder}}}}; the prompt should ask for it instead")

for skill in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
    md = skill / "SKILL.md"
    if not md.exists():
        problems.append(f"skills/{skill.name}: missing SKILL.md")
        continue
    m = re.match(r"^---\n(.*?)\n---\n", md.read_text(encoding="utf-8"), re.S)
    if not m:
        problems.append(f"skills/{skill.name}: SKILL.md must start with YAML frontmatter")
        continue
    fields = dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M))
    name, desc = fields.get("name", ""), fields.get("description", "")
    if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
        problems.append(f"skills/{skill.name}: invalid name '{name}'")
    if name != skill.name:
        problems.append(f"skills/{skill.name}: name '{name}' must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append(f"skills/{skill.name}: description must be 1-1024 characters (has {len(desc)})")

# Relative links between files must resolve.
for p in sorted(ROOT.rglob("*.md")):
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)#\s]+)", p.read_text(encoding="utf-8")):
        if not (p.parent / target).exists():
            problems.append(f"{p.relative_to(ROOT)}: broken link to {target}")

n_prompts = len(list((ROOT / "prompts").rglob("*.md")))
n_skills = len([p for p in (ROOT / "skills").iterdir() if p.is_dir()])
print(f"{n_prompts} prompts, {n_skills} skills checked")
for line in problems:
    print("  -", line)
sys.exit(1 if problems else 0)
