"""Check organization profile entry points and public discovery."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "organization.json").read_text(encoding="utf-8"))
for entry in manifest["entryPoints"].values():
    path = (ROOT / entry).resolve()
    if ROOT not in path.parents or not path.is_file():
        raise SystemExit(f"Missing profile entry point: {entry}")
profile = (ROOT / manifest["entryPoints"]["profile"]).read_text(encoding="utf-8")
for reference in ("github.com/open-orbit/orbit", "github.com/open-orbit/orbit-registry", "progress.svg",
                  manifest["canonicalEcosystem"]):
    if reference not in profile:
        raise SystemExit(f"Missing canonical profile link: {reference}")
print("Organization profile checks passed.")
