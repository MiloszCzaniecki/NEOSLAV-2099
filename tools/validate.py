"""Offline static checks; does not parse Skript or launch Minecraft."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
districts = json.loads((ROOT / "design/districts.json").read_text(encoding="utf-8"))
expected = {"PL","CZ","SK","UA","BY","RU","SI","HR","BA","RS","ME","MK","BG"}
if len(districts) != 13 or {d["code"] for d in districts} != expected or {d["id"] for d in districts} != set(range(1,14)):
    errors.append("Districts must have exactly the 13 expected codes and IDs")
for folder in ("design", "server", "resource-pack-source"):
    for path in (ROOT / folder).rglob("*"):
        if path.is_file() and path.suffix in (".json",".mcmeta"):
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except (ValueError, UnicodeError) as exc:
                errors.append(f"{path}: {exc}")
base = ROOT / "server/world/datapacks/neoslav/data/neoslav/function"
for name in ["build/start", "build/hub", "encounter/cleanup"] + [f"{kind}_{n}" for n in range(1,14) for kind in ("build/prepare","build/district","encounter/hunt","encounter/wave","encounter/boss")]:
    if not (base / (name + ".mcfunction")).is_file():
        errors.append(f"Missing function: {name}")
for path in base.rglob("*.mcfunction"):
    for ref in re.findall(r"\bfunction neoslav:([a-z0-9_/]+)",path.read_text(encoding="utf-8")):
        if not (base / (ref + ".mcfunction")).is_file():
            errors.append(f"{path.name}: missing reference {ref}")
for n in range(1,14):
    for name in (f"items/relic_{n}.json",f"models/item/relic_{n}.json",f"textures/item/relic_{n}.png"):
        if not (ROOT / "resource-pack-source/assets/neoslav" / name).is_file():
            errors.append(f"Missing resource: {name}")
for name in ("NEOSLAV-resourcepack.zip","server/server-icon.png","server/plugins/Skript/scripts/neoslav.sk"):
    if not (ROOT / name).is_file():
        errors.append(f"Missing: {name}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print("Static validation passed. Runtime tests still required.")
