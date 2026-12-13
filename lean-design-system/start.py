"""Create a fresh work area while preserving existing projects."""
import argparse
from pathlib import Path
from shutil import copyfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path)
dest = parser.parse_args().destination
root = Path(__file__).resolve().parent
if dest.exists():
    parser.error("Choose a new directory. Existing files are preserved.")
dest.mkdir(parents=True)
for path in ("foundations", "tokens", "components", "patterns", "screens", "verification", "tests", "docs"):
    (dest / path).mkdir()
for template in (root / "templates").glob("*.md"):
    copyfile(template, dest / "docs" / template.name)
print(f"Start with {dest / 'docs/brief.md'}. Give the agent {root / 'AGENTS.md'} and the destination.")
