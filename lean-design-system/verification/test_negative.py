"""A broken model must fail at the intended theorem, not just fail to compile."""
import copy
import json
from pathlib import Path
import subprocess
import tempfile

from check import DEFAULT, module, require, verify


def main():
    data = json.loads((DEFAULT / "system.json").read_text())
    mutations = [
        (["themes","light","text"], "unknown", "aliases_resolve"),
        (["themes","dark","inverse"], data["themes"]["dark"]["accent"], "ratios_met"),
        (["components","button","height"], 43, "controls_valid"),
        (["components","tab","roles",0], "ghost", "controls_valid"),
        (["space",1], data["space"][0], "space_ordered"),
        (["actions","borrowed","label"], "Borrow", "labels_match"),
        (["actions","borrowed","next"], "borrowed", "action_reversible"),
        (["actions","unavailable","next"], "borrowed", "lending_contract"),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"Product.lean"
        verify(data, path)
        for trail, value, theorem in mutations:
            broken = copy.deepcopy(data)
            obj = broken
            for key in trail[:-1]:
                obj = obj[key]
            obj[trail[-1]] = value
            src = module(broken)
            path.write_text(src)
            result = subprocess.run(["lean",str(path)],capture_output=True,text=True)
            errors = result.stdout + result.stderr
            lines = src.splitlines()
            start = next(i for i,s in enumerate(lines,1) if s.startswith("theorem "+theorem+" "))
            end = next((i for i,s in enumerate(lines,1) if i > start and s.startswith("theorem ")),len(lines)+1)
            require(result.returncode == 1 and any(f"Product.lean:{i}:" in errors for i in range(start,end)),
                    f"Did not reject {trail} at {theorem}\n{errors}")
            print(f"Rejected {'.'.join(map(str,trail))} = {value} at {theorem}")


if __name__ == "__main__":
    main()
