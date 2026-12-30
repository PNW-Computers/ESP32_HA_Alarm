#!/usr/bin/env python3
"""Check that the YAML in this repository can be used as published.

Every .yaml file and every ```yaml block in a .md file has to parse. Files that describe an
ESPHome device also go through `esphome config`, with made-up secrets in a temporary folder.
That reads the configuration only: it doesn't compile it, and no device is involved.

The names that the Home Assistant files use for the house siren are compared with the names
that its ESPHome file gives them.

Run from the repository root:  pip install esphome && python3 .github/scripts/check_config.py
"""
import base64
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import yaml

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

# Broken today, each with its item in TODO.md. An entry here that starts to pass is an error
# too, so whoever fixes a file also takes it off this list.
KNOWN_BROKEN = {
    "car_security_tdisplay_s3.yaml": "ALARM-05",
}


class Loader(yaml.SafeLoader):
    """Plain YAML, plus the tags ESPHome and Home Assistant add."""


for tag in ("!secret", "!lambda", "!include", "!include_dir_merge_list", "!include_dir_merge_named", "!input"):
    Loader.add_constructor(tag, lambda loader, node: str(node.value))


def sources():
    """Yield (name, text) for each YAML file and each YAML block in a Markdown file."""
    for path in sorted(p for p in ROOT.rglob("*") if p.suffix in (".yaml", ".yml", ".md")):
        name = path.relative_to(ROOT).as_posix()
        if name.startswith((".git/", ".esphome/")) or path.name == "secrets.yaml":
            continue
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".md":
            blocks = re.findall(r"^```ya?ml\n(.*?)^```", text, flags=re.M | re.S)
            for number, block in enumerate(blocks, 1):
                yield f"{name}, block {number}", block
        else:
            yield name, text


def esphome_problem(text):
    """Return what `esphome config` objects to, or None."""
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        (folder / "device.yaml").write_text(text, encoding="utf-8")
        key = base64.b64encode(os.urandom(32)).decode()
        names = set(re.findall(r"!secret\s+([\w-]+)", text))
        (folder / "secrets.yaml").write_text(
            "".join(f'{n}: "{key if "key" in n else "placeholder"}"\n' for n in sorted(names)), encoding="utf-8")
        result = subprocess.run(["esphome", "config", "device.yaml"], cwd=folder, capture_output=True, text=True,
                                timeout=300)
    if result.returncode == 0:
        return None
    lines = [line.strip() for line in (result.stdout + result.stderr).splitlines() if line.strip()]
    start = lines.index("Failed config") + 1 if "Failed config" in lines else 0
    return "esphome config failed: " + " | ".join(lines[start:start + 12])


def problem_in(text):
    try:
        data = yaml.load(text, Loader)
    except yaml.YAMLError as error:
        return "not valid YAML: " + " ".join(str(error).split())
    if isinstance(data, dict) and "esphome" in data:
        return esphome_problem(text)
    return None


def siren_names(device):
    """Return the Home Assistant names of what the siren file defines."""
    def slug(text):
        return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")

    unit = slug(device["esphome"]["friendly_name"])
    names = {f"esphome.{slug(device['esphome']['name'])}_{action['action']}" for action in device["api"]["actions"]}
    for kind, domain in (("switch", "switch"), ("light", "light"), ("binary_sensor", "binary_sensor"),
                         ("sensor", "sensor"), ("text_sensor", "sensor")):   # Home Assistant has no text_sensor
        names |= {f"{domain}.{unit}_{slug(part['name'])}" for part in device.get(kind, []) if "name" in part}
    return names


def main():
    if not shutil.which("esphome"):
        print("::error::esphome is not installed: pip install esphome")
        return 1
    failed, seen = 0, set()
    defined = siren_names(yaml.load((ROOT / "house_siren_wroom32.yaml").read_text(encoding="utf-8"), Loader))
    for name, text in sources():
        seen.add(name)
        for used in sorted(set(re.findall(r"\b\w+\.house_siren_\w+", text)) - defined):
            failed += 1
            print(f"::error::{name}: house_siren_wroom32.yaml doesn't define {used}")
        problem, item = problem_in(text), KNOWN_BROKEN.get(name)
        if problem and item:
            print(f"known   {name}: see {item} in TODO.md")
        elif problem:
            failed += 1
            print(f"::error::{name}: {problem}")
        elif item:
            failed += 1
            print(f"::error::{name} is fixed: take it off KNOWN_BROKEN in this script and close {item}")
        else:
            print(f"ok      {name}")
    for name in sorted(set(KNOWN_BROKEN) - seen):
        failed += 1
        print(f"::error::{name} is on KNOWN_BROKEN but no longer exists")
    print(f"{len(seen)} checked, {len(KNOWN_BROKEN)} known to be broken, {failed} new problem(s).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
