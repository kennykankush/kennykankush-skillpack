#!/usr/bin/env python3
"""Validate version sync, skill spec limits, and Antigravity plugin compliance.

Checks every plugin under plugins/* across:
  - .claude-plugin/plugin.json
  - .codex-plugin/plugin.json
  - .antigravity-plugin/plugin.json
  - gemini-extension.json (when present)
  - .claude-plugin/marketplace.json
  - .agents/plugins/marketplace.json
  - .agents/plugins.json
  - skills/*/SKILL.md frontmatter (name == dir, description <= 1024 chars, body <= 24000 bytes)
  - root hooks.json syntax (when present)
  - `agy plugin validate --json` (when `agy` is installed; filters known multi-tool warnings)

Usage: check-versions.py [--skip-agy]
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_AGY = "--skip-agy" in sys.argv
AGY_BODY_LIMIT = 24000
DESC_LIMIT = 1024
KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_MULTI_TOOL_WARNINGS = {
    "commands",
    "hooks/hooks.json",
    ".mcp.json",
    "mcp.json",
    "AGENTS.md",
}


def load_json(path, errors):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
        return None


def check_skills(plugin_dir, errors):
    skills_root = plugin_dir / "skills"
    if not skills_root.is_dir():
        return
    for skill_dir in sorted(p for p in skills_root.iterdir() if p.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
        if not m:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        fm, body = m.group(1), m.group(2)
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        name_val = nm.group(1).strip().strip("\"'") if nm else ""
        if name_val != skill_dir.name:
            errors.append(
                f"{skill_md.relative_to(ROOT)}: frontmatter name {name_val!r} != dir {skill_dir.name!r}"
            )
        dm = re.search(r"^description:\s*(.*?)(?=\n[A-Za-z0-9_-]+:|\Z)", fm, re.M | re.S)
        desc_val = re.sub(r"\s+", " ", dm.group(1).lstrip(">-").strip()) if dm else ""
        if not desc_val:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing description")
        elif len(desc_val) > DESC_LIMIT:
            errors.append(
                f"{skill_md.relative_to(ROOT)}: description is {len(desc_val)} chars (limit {DESC_LIMIT})"
            )
        body_bytes = len(body.encode("utf-8"))
        if body_bytes > AGY_BODY_LIMIT:
            errors.append(
                f"{skill_md.relative_to(ROOT)}: body is {body_bytes} bytes (Antigravity limit {AGY_BODY_LIMIT})"
            )


def check_agy_validate(plugin_dir, errors):
    res = subprocess.run(
        ["agy", "plugin", "validate", "--json", str(plugin_dir)],
        capture_output=True,
        text=True,
    )
    raw = res.stdout.strip()
    if not raw:
        if res.returncode != 0:
            errors.append(
                f"{plugin_dir.name}: agy plugin validate failed: {res.stderr.strip()}"
            )
        return
    try:
        report = json.loads(raw)
    except json.JSONDecodeError:
        errors.append(f"{plugin_dir.name}: could not parse agy plugin validate JSON")
        return

    manifest = report.get("manifest", "")
    for finding in report.get("findings", []):
        sev = finding.get("severity")
        fpath = finding.get("file", "")
        msg = finding.get("message", "")
        if sev == "error":
            errors.append(f"{plugin_dir.name} [agy error] {fpath}: {msg}")
        elif sev == "warning":
            if fpath in ALLOWED_MULTI_TOOL_WARNINGS:
                continue
            if fpath == "plugin.json" and manifest != "plugin.json":
                continue
            errors.append(f"{plugin_dir.name} [agy warning] {fpath}: {msg}")


def main():
    errors = []

    claude_mp_path = ROOT / ".claude-plugin/marketplace.json"
    claude_mp = load_json(claude_mp_path, errors) or {}
    claude_catalog = {p["name"]: p for p in claude_mp.get("plugins", [])}

    agents_mp_path = ROOT / ".agents/plugins/marketplace.json"
    agents_mp = load_json(agents_mp_path, errors) or {}
    agents_catalog = {p["name"]: p for p in agents_mp.get("plugins", [])}

    agents_plugins_cfg = ROOT / ".agents/plugins.json"
    if agents_plugins_cfg.exists():
        cfg = load_json(agents_plugins_cfg, errors) or {}
        for entry in cfg.get("entries", []):
            target = ROOT / entry.get("path", "")
            if not target.is_dir():
                errors.append(
                    f".agents/plugins.json: entry path does not exist: {entry.get('path')!r}"
                )

    plugin_dirs = sorted(
        p for p in (ROOT / "plugins").iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    use_agy = (not SKIP_AGY) and shutil.which("agy") is not None

    for plugin_dir in plugin_dirs:
        pname = plugin_dir.name
        claude_pj = plugin_dir / ".claude-plugin/plugin.json"
        if not claude_pj.exists():
            errors.append(f"{pname}: missing .claude-plugin/plugin.json")
            continue
        plugin = load_json(claude_pj, errors)
        if not plugin:
            continue
        version = plugin.get("version")
        if plugin.get("name") != pname:
            errors.append(f"{pname}: .claude-plugin name {plugin.get('name')!r} != folder name")

        # Claude marketplace sync
        entry = claude_catalog.get(pname)
        if entry is None:
            errors.append(f"{pname}: not listed in .claude-plugin/marketplace.json")
        elif entry.get("version") != version:
            errors.append(
                f"{pname}: .claude-plugin {version} != .claude-plugin/marketplace.json {entry.get('version')}"
            )

        # Codex marketplace sync
        aentry = agents_catalog.get(pname)
        if aentry is None:
            errors.append(f"{pname}: not listed in .agents/plugins/marketplace.json")
        else:
            src_path = (aentry.get("source") or {}).get("path", "")
            if not (ROOT / src_path).is_dir():
                errors.append(f"{pname}: .agents/plugins/marketplace.json path missing: {src_path!r}")

        # Codex plugin.json
        codex_pj = plugin_dir / ".codex-plugin/plugin.json"
        if codex_pj.exists():
            codex = load_json(codex_pj, errors)
            if codex:
                cv = codex.get("version", "")
                if cv and cv.split("+")[0] != version:
                    errors.append(f"{pname}: .codex-plugin {cv} != .claude-plugin {version}")

        # Antigravity plugin.json
        agy_pj = plugin_dir / ".antigravity-plugin/plugin.json"
        if not agy_pj.exists():
            errors.append(f"{pname}: missing .antigravity-plugin/plugin.json")
        else:
            agy_meta = load_json(agy_pj, errors)
            if agy_meta:
                if agy_meta.get("name") != pname:
                    errors.append(f"{pname}: .antigravity-plugin name {agy_meta.get('name')!r} != {pname!r}")
                if not KEBAB_RE.match(agy_meta.get("name", "")):
                    errors.append(f"{pname}: .antigravity-plugin name must be kebab-case")
                if agy_meta.get("version") != version:
                    errors.append(
                        f"{pname}: .antigravity-plugin {agy_meta.get('version')} != .claude-plugin {version}"
                    )
                prompts = agy_meta.get("suggestedPrompts", [])
                if len(prompts) > 3:
                    errors.append(f"{pname}: .antigravity-plugin suggestedPrompts has {len(prompts)} items (max 3)")

        # Gemini CLI extension manifest
        gemini_pj = plugin_dir / "gemini-extension.json"
        if gemini_pj.exists():
            gmeta = load_json(gemini_pj, errors)
            if gmeta:
                if gmeta.get("name") != pname:
                    errors.append(f"{pname}: gemini-extension.json name {gmeta.get('name')!r} != {pname!r}")
                if gmeta.get("version") != version:
                    errors.append(f"{pname}: gemini-extension.json {gmeta.get('version')} != {version}")

        # Root hooks.json JSON syntax
        root_hooks = plugin_dir / "hooks.json"
        if root_hooks.exists():
            load_json(root_hooks, errors)

        check_skills(plugin_dir, errors)
        if use_agy:
            check_agy_validate(plugin_dir, errors)

    if errors:
        print("skillpack validation failed:\n  " + "\n  ".join(errors), file=sys.stderr)
        sys.exit(1)

    agy_note = " + agy plugin validate" if use_agy else ""
    print(f"all {len(plugin_dirs)} plugins in sync (versions, skills, manifests{agy_note})")


if __name__ == "__main__":
    main()
