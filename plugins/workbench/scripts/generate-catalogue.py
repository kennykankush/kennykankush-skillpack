#!/usr/bin/env python3
"""Regenerate ~/.agents/CATEGORIES.md from the live cross-runtime install state.

Sources of truth (all probed gracefully if present):
  - ~/.agents/skills/            flat universal skills (npx skills + local), lock at ~/.agents/.skill-lock.json
  - ~/.claude/plugins/           Claude Code installed plugins
  - ~/.claude/skills/lazyweb*    Lazyweb installer (also checks ~/.lazyweb/repos/lazyweb-skill/skills)
  - ~/.codex/plugins/cache/      Codex installed plugins
  - ~/.gemini/config/plugins/    Antigravity (agy) installed plugins
  - ~/.gemini/config/plugins.json / skills.json   Antigravity declared plugin & skill paths

Run after every install/uninstall. Referenced by workbench:skill-manager and workbench:skill-advisor.

Usage: generate-catalogue.py [--dry-run]
"""
import datetime
import glob
import json
import os
import pathlib
import re
import sys

HOME = pathlib.Path.home()
AGENTS = HOME / ".agents"
CLAUDE = HOME / ".claude"
CODEX = HOME / ".codex"
GEMINI_CFG = HOME / ".gemini/config"

# Frontend is filed by STAGE OF THE JOB, not by topic — "when do I reach for this"
# is the question that keeps a large toolkit legible. Ordered: first match wins,
# so specific patterns go before generic ones.
CATEGORIES = [
    ("🎨 FRONTEND ① DECIDE — aesthetic direction, before any code",
     r"frontend-design|design-taste|high-end-visual|create-design-md|ui-skills-root|workbench:frontend|refero-design|ui-ux-pro-max"),
    ("🎨 FRONTEND ② BUILD — component craft and feel",
     r"emil-design|impeccable|component-design|design-system-patterns|composition-patterns|better-icons"),
    ("🎨 FRONTEND ③ MOVE — motion and animation",
     r"motion|gsap|lottie|animate|interaction-design|remotion"),
    ("🎨 FRONTEND ④ FIX — upgrade what already exists",
     r"redesign-existing|improve-ui|baseline-ui|fluid-responsive|responsive-design"),
    ("🎨 FRONTEND ⑤ VERIFY — prove it is actually good",
     r"webapp-testing|playwright|browser|web-design-guidelines|web-quality|core-web-vitals|^seo$|:seo$|best-practices|fixing-|accessib|vercel-|performance|dataviz"),
    ("✍️ WORDS — copy that does not read as AI",
     r"writing-guidelines|avoid-ai-writing|ai-writing|humaniz|voice-preserving|false-positive|preservation-verifier|file-edit-in-place"),
    ("📊 DIAGRAMS", r"diagram"),
    ("🛡️ EVALS / SECURITY", r"promptfoo|security|redteam"),
    ("📱 MOBILE / NATIVE", r"mobile|react-native|ios|swift"),
    ("🔎 LAZYWEB", r"lazyweb"),
    ("🧠 MINE — workbench, hats, videos, extra", r"^(workbench|hats|agents|videos|extra):"),
    ("🔧 INFRA", r"find-skills|codex:|lsp|constant|x-search|improve$|untangle"),
    ("❓ OTHER", r"."),
]


def load_json_safe(path, default):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except Exception:
        return default


def frontmatter(path):
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None, ""
    block = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not block:
        return None, ""
    name = re.search(r"^name:\s*(.+)$", block[1], re.M)
    desc = re.search(r"^description:\s*(.*?)(?=\n[A-Za-z0-9_-]+:|\Z)", block[1], re.M | re.S)
    desc_text = ""
    if desc:
        desc_text = re.sub(r"\s+", " ", desc[1].lstrip(">-").strip()).strip("\"'")
    return (
        name[1].strip().strip("\"'") if name else None,
        desc_text,
    )


def semver_key(ver):
    if re.match(r"^\d+(\.\d+)*$", ver):
        return (1, tuple(int(x) for x in ver.split(".")))
    return (0, (0,))


def best_version(versions):
    clean = [v for v in versions if v and v != "?"]
    if not clean:
        return "?"
    return max(clean, key=lambda v: (semver_key(v), v))


def plugin_version(plugin_dir):
    for rel in (
        ".antigravity-plugin/plugin.json",
        "plugin.json",
        ".claude-plugin/plugin.json",
        ".codex-plugin/plugin.json",
        "gemini-extension.json",
    ):
        pj = plugin_dir / rel
        if pj.exists():
            data = load_json_safe(pj, {})
            if isinstance(data, dict) and data.get("version"):
                return str(data["version"]).split("+")[0]
    return "?"


def collect():
    lock = load_json_safe(AGENTS / ".skill-lock.json", {}).get("skills", {})
    flat = []
    seen_flat = set()

    # 1. Universal ~/.agents/skills/
    skills_dir = AGENTS / "skills"
    if skills_dir.is_dir():
        for folder in sorted(skills_dir.iterdir()):
            if not folder.is_dir():
                continue
            name, desc = frontmatter(folder / "SKILL.md")
            if name:
                source = lock.get(folder.name, {}).get("source", "local")
                flat.append((name, desc, f"npx · {source}" if folder.name in lock else "local · ~/.agents/skills"))
                seen_flat.add(name)

    # 2. Lazyweb self-managed skills
    lazyweb_globs = [
        str(CLAUDE / "skills/lazyweb*/SKILL.md"),
        str(HOME / ".lazyweb/repos/lazyweb-skill/skills/*/SKILL.md"),
    ]
    for pattern in lazyweb_globs:
        for path in sorted(glob.glob(pattern)):
            name, desc = frontmatter(path)
            if name and name not in seen_flat:
                flat.append((name, desc, "lazyweb installer"))
                seen_flat.add(name)

    # 3. Plugin-bundled skills across Claude, Codex, and Antigravity (merged by plugin:skill)
    bundled_map = {}  # "plugin:skill" -> {"desc": ..., "versions": set(), "hosts": set()}
    plugins_summary = {}  # (host, key) -> {"version": ..., "updated": ..., "skills": int}

    def add_plugin_skill(plugin_name, skill_name, desc, host, version):
        fq = f"{plugin_name}:{skill_name}"
        rec = bundled_map.setdefault(fq, {"desc": desc, "versions": set(), "hosts": set()})
        if desc and not rec["desc"]:
            rec["desc"] = desc
        if version and version != "?":
            rec["versions"].add(version)
        rec["hosts"].add(host)

    # 3a. Claude Code plugins
    claude_installed = load_json_safe(CLAUDE / "plugins/installed_plugins.json", {}).get("plugins", {})
    for key, meta in claude_installed.items():
        if not meta:
            continue
        plugin = key.split("@")[0]
        version = str(meta[0].get("version", "?")).split("+")[0]
        count = 0
        for path in sorted(glob.glob(f"{meta[0]['installPath']}/skills/*/SKILL.md")):
            name, desc = frontmatter(path)
            if name:
                add_plugin_skill(plugin, name, desc, "Claude", version)
                count += 1
        plugins_summary[("Claude", key)] = {
            "version": version,
            "updated": str(meta[0].get("lastUpdated", ""))[:10],
            "skills": count,
        }

    # 3b. Codex plugin cache
    codex_cache = CODEX / "plugins/cache"
    if codex_cache.is_dir():
        for mp_dir in sorted(p for p in codex_cache.iterdir() if p.is_dir()):
            for pl_dir in sorted(p for p in mp_dir.iterdir() if p.is_dir()):
                ver_dirs = [p for p in pl_dir.iterdir() if p.is_dir()]
                if not ver_dirs:
                    continue
                latest = max(ver_dirs, key=lambda p: (semver_key(p.name.split("+")[0]), p.stat().st_mtime))
                version = plugin_version(latest)
                count = 0
                for sm in sorted(set(list(latest.glob("skills/*/SKILL.md")) + list(latest.glob(".agents/skills/*/SKILL.md")))):
                    name, desc = frontmatter(sm)
                    if name:
                        add_plugin_skill(pl_dir.name, name, desc, "Codex", version)
                        count += 1
                plugins_summary[("Codex", f"{pl_dir.name}@{mp_dir.name}")] = {
                    "version": version,
                    "updated": "",
                    "skills": count,
                }

    # 3c. Antigravity (agy) installed plugins + plugins.json declared plugins
    agy_plugin_dirs = []
    agy_installed_root = GEMINI_CFG / "plugins"
    if agy_installed_root.is_dir():
        agy_plugin_dirs += [p for p in sorted(agy_installed_root.iterdir()) if p.is_dir()]

    agy_plugins_json = load_json_safe(GEMINI_CFG / "plugins.json", {})
    for entry in agy_plugins_json.get("entries", []):
        p = pathlib.Path(os.path.expanduser(entry.get("path", "")))
        if p.is_dir():
            agy_plugin_dirs += [c for c in sorted(p.iterdir()) if c.is_dir() and not c.name.startswith(".")]

    seen_agy_plugins = set()
    for pdir in agy_plugin_dirs:
        pname = pdir.name
        if pname in seen_agy_plugins:
            continue
        has_manifest = any(
            (pdir / m).exists()
            for m in (".antigravity-plugin/plugin.json", "plugin.json", ".gemini-plugin/plugin.json")
        )
        if not has_manifest:
            continue
        seen_agy_plugins.add(pname)
        version = plugin_version(pdir)
        count = 0
        for sm in sorted(pdir.glob("skills/*/SKILL.md")):
            name, desc = frontmatter(sm)
            if name:
                add_plugin_skill(pname, name, desc, "Antigravity", version)
                count += 1
        plugins_summary[("Antigravity", pname)] = {
            "version": version,
            "updated": "",
            "skills": count,
        }

    # 3d. Antigravity skills.json extra dirs (not already in ~/.agents/skills, lazyweb, or plugins)
    agy_skills_json = load_json_safe(GEMINI_CFG / "skills.json", {})
    for entry in agy_skills_json.get("entries", []):
        p = pathlib.Path(os.path.expanduser(entry.get("path", "")))
        if not p.is_dir():
            continue
        if p.resolve() == skills_dir.resolve() if skills_dir.exists() else False:
            continue
        if "lazyweb" in str(p):
            continue
        for sm in sorted(p.glob("*/SKILL.md")):
            name, desc = frontmatter(sm)
            if not name or name in seen_flat:
                continue
            # If this path is a plugin's skills/ dir, attribute as plugin:skill
            parent_plugin = p.parent.name if p.name == "skills" else ""
            if parent_plugin:
                add_plugin_skill(parent_plugin, name, desc, "Antigravity", plugin_version(p.parent))
            else:
                flat.append((name, desc, f"agy skills.json · {p.name}"))
                seen_flat.add(name)

    bundled = []
    for fq, rec in sorted(bundled_map.items()):
        hosts = ", ".join(sorted(rec["hosts"]))
        ver = best_version(rec["versions"])
        vtag = f" · v{ver}" if re.match(r"^\d", ver) else (f" · {ver}" if ver != "?" else "")
        bundled.append((fq, rec["desc"], f"plugin · {hosts}{vtag}"))

    return flat, bundled, plugins_summary


def bucket(entries):
    buckets = {label: [] for label, _ in CATEGORIES}
    for entry in entries:
        for label, pattern in CATEGORIES:
            if re.search(pattern, entry[0]):
                buckets[label].append(entry)
                break
    return buckets


def render(flat, bundled, plugins_summary):
    buckets = bucket(flat + bundled)
    out = [
        "# User Skill & Plugin Index",
        "",
        f"*Last generated: {datetime.date.today()}*",
        "",
        f"**Global access:** {len(flat) + len(bundled)} skills — "
        f"{len(flat)} flat (`~/.agents/skills` + lazyweb) + {len(bundled)} plugin-bundled",
        "",
        "> Plugin skills are shown as `plugin:skill` (invoked as `plugin:skill` in Claude Code, `$plugin:skill` in Codex, or `/<skill>` in Antigravity).",
        "> Flat skills live in `~/.agents/skills/` and are shared across Antigravity, Claude Code, Codex, Gemini CLI, and other `.agents` runtimes.",
        "> Regenerate with `python3 plugins/workbench/scripts/generate-catalogue.py`.",
        "",
        "---",
        "",
        "## 🌍 Global Skills by Category",
    ]
    for label, _ in CATEGORIES:
        if not buckets[label]:
            continue
        out += ["", f"### {label}", ""]
        for name, desc, source in sorted(buckets[label]):
            out.append(f"- **`{name}`** *({source})*")
            if desc:
                out.append(f"  - {desc[:150]}")

    out += ["", "---", "", "## 🔌 Installed Plugins (by Runtime)", ""]
    for (host, key), meta in sorted(plugins_summary.items()):
        upd = f" — updated {meta['updated']}" if meta["updated"] else ""
        out.append(f"- **[{host}]** `{key}` v{meta['version']} ({meta['skills']} skills){upd}")

    marketplaces = load_json_safe(CLAUDE / "plugins/known_marketplaces.json", {})
    if marketplaces:
        out += ["", "## 🛒 Claude Marketplaces", ""]
        out += [f"- {name}" for name in sorted(marketplaces)]

    return "\n".join(out) + "\n"


def main():
    dry_run = "--dry-run" in sys.argv
    flat, bundled, plugins_summary = collect()
    rendered = render(flat, bundled, plugins_summary)

    if dry_run:
        print(rendered)
        return

    target = AGENTS / "CATEGORIES.md"
    existing = target.read_text(encoding="utf-8") if target.exists() else ""
    log = existing.split("## 🧹 Housekeeping log", 1)
    footer = "\n## 🧹 Housekeeping log\n" + log[1] if len(log) > 1 else ""

    target.write_text(rendered + footer, encoding="utf-8")
    print(f"{len(flat) + len(bundled)} skills ({len(flat)} flat, {len(bundled)} bundled) -> {target}")


if __name__ == "__main__":
    main()
