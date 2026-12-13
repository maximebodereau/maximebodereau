"""Generate product artifacts and a kernel-checked Lean module from one manifest."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parent / "folio"
HEADER = "/* Generated from system.json by verification/check.py. */\n"


def css(data):
    common = {f"space-{n}": f"{n}px" for n in data["space"]}
    common.update({k+"-height": f"{v['height']}px" for k,v in data["components"].items()})
    result = HEADER
    for theme, aliases in data["themes"].items():
        result += (":root" if theme == "light" else '[data-theme="dark"]') + " {\n"
        values = {r:data["colors"][name] for r,name in aliases.items()}
        for name,value in (values | (common if theme == "light" else {})).items():
            result += f"  --{name}: {value};\n"
        result += "}\n"
    return result


def javascript(data):
    return HEADER + "window.FOLIO_ACTIONS = " + json.dumps(data["actions"], indent=2) + ";\n"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique(items):
    result = dict(items)
    require(len(items) == len(result), "Duplicate JSON key")
    return result


def key(name):
    require(isinstance(name, str) and re.fullmatch("[a-z][a-z0-9-]*", name), f"Invalid name {name!r}")
    return json.dumps(name)


def nat(n):
    require(type(n) is int and n >= 0, "Expected natural number")
    return str(n)


def channel(value):
    # This guess is independently checked using integer inequalities in Lean.
    x = value / 255
    linear = x/12.92 if value <= 10 else ((x+0.055)/1.055)**2.4
    return f"⟨{value}, {int(linear*1000000)}⟩"


def array(seq):
    return "[" + ", ".join(seq) + "]"


def module(data):
    paints = []
    for name,color in data["colors"].items():
        require(re.fullmatch("#[0-9A-Fa-f]{6}", color), "Expected #RRGGBB")
        channels = [channel(int(color[i:i+2],16)) for i in (1,3,5)]
        paints.append("⟨" + ", ".join([key(name)] + channels) + "⟩")
    themes, controls, pairs = [], [], []
    require(set(data["themes"]) == {"light","dark"}, "Expected light and dark")
    roles = data["themes"]["light"]
    for theme in data["themes"].values():
        themes.append(array(f"({key(k)}, {key(v)})" for k,v in theme.items()))
    for name,c in data["components"].items():
        used = array(key(r) for r in c["roles"])
        controls.append(f"({key(name)}, {nat(c['height'])}, {used})")
    for a,b,ratio in data["pairs"]:
        require(type(ratio) in (float,int) and ratio in (3,4.5,7), "Use 3, 4.5 or 7")
        pairs.append(f"({key(a)}, {key(b)}, {int(ratio*10)})")
    require(paints and roles and controls and pairs and data["space"], "Empty declaration")
    reserved = {k+"-height" for k in data["components"]} | {f"space-{n}" for n in data["space"]}
    require(not reserved.intersection(roles), "CSS variable collision")
    result = (HERE / "Rules.lean").read_text() + f"""
open Design
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
def palette : List Paint := {array(paints)}
def roles : List String := {array(map(key,roles))}
def themes : List Aliases := {array(themes)}
def controls : List (String × Nat × List String) := {array(controls)}
def pairs : List (String × String × Nat) := {array(pairs)}
def spaces : List Nat := {array(map(nat,data['space']))}

theorem channels_valid : palette.all Paint.valid = true := by decide +kernel
theorem aliases_resolve : themes.all (complete palette roles) = true := by decide +kernel
theorem ratios_met : themes.all (fun t => pairs.all (contrast palette t)) = true := by decide +kernel
theorem controls_valid : controls.all (control roles) = true := by decide +kernel
theorem space_ordered : ascending spaces = true := by decide +kernel
"""
    if "actions" in data:
        actions = data["actions"]
        states = ["available", "borrowed", "unavailable"]
        require(set(actions) == set(states), "Expected the Folio states")
        result += "\ninductive Book where\n  | available | borrowed | unavailable\n  deriving DecidableEq\nopen Book\n"
        steps, labels = [], []
        for state in states:
            action = actions[state]
            target, label = action["next"], action["label"]
            require(target in states or target is None, "Unknown target")
            require(re.fullmatch("[A-Za-z ]+", label), "Expected plain action label")
            steps.append(f"  | {state} => " + ("none" if target is None else "some "+target))
            labels.append(f'  | {state} => "{label}"')
        result += "def step : Book → Option Book\n" + "\n".join(steps) + "\n"
        result += "def label : Book → String\n" + "\n".join(labels) + "\n"
        result += (HERE/"Lending.lean.inc").read_text()
    return result


def verify(data, destination):
    destination.write_text(module(data), encoding="utf-8")
    subprocess.run(["lean","-DwarningAsError=true",str(destination)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="Update generated files after Lean accepts")
    parser.add_argument("--dir",type=Path,default=DEFAULT,help="Directory containing system.json")
    parser.add_argument("--emit",type=Path,help="Save the assembled Lean module for inspection")
    args = parser.parse_args()
    data = json.loads((args.dir/"system.json").read_text(),object_pairs_hook=unique)
    with tempfile.TemporaryDirectory() as tmp:
        verify(data,args.emit or Path(tmp)/"Product.lean")
    files = {"tokens.css":css(data)}
    if "actions" in data:
        files["actions.js"] = javascript(data)
    for name,expected in files.items():
        path = args.dir/name
        if args.write:
            path.write_text(expected)
        require(path.read_text()==expected, f"{path} drifted. Review manifest then use --write.")
    print("Lean accepted the model. Matched", ", ".join(files))


if __name__ == "__main__":
    main()
