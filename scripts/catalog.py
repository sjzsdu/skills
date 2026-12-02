#!/usr/bin/env python3
"""OPC Skills 技能库管理器（CLI，入口见 bin/opc）。

用法：
    opc list [--category C] [--source S] [--status S] [--json]   列出技能
    opc search <关键词...>                                       搜索技能（多词同时命中）
    opc show <技能名>                                            查看单个技能的全貌
    opc install <技能名...> | --all [--dest 目录] [--dry-run]     链接进 agent 技能目录
    opc new <分类> <名称>                                        新建技能骨架
    opc sources [--json]                                         列出外来技能的上游登记与同步基线
    opc sync [--check] [--record] [--json]                       检查上游是否有更新 / 记录新基线
    opc check                                                    校验元数据与分类
    opc build                                                    校验并重建索引 / AGENTS.md 清单
    opc stats                                                    各分类数量与空缺

只依赖标准库；frontmatter 只支持本库用到的标量、列表与折叠块写法。
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CATALOG_DIR = ROOT / "catalog"
TAXONOMY = CATALOG_DIR / "taxonomy.yaml"
INDEX = CATALOG_DIR / "index.md"
AGENTS = ROOT / "AGENTS.md"
TEMPLATE = ROOT / "template" / "SKILL.md"
UPSTREAM = CATALOG_DIR / "upstream.yaml"
LOCK = CATALOG_DIR / "upstream.lock.json"

REQUIRED_FIELDS = ("name", "description", "category", "status", "source")
STATUSES = {"draft", "beta", "stable", "deprecated"}
SOURCES = {"self", "upstream", "community"}
AGENTS_START = "<!-- SKILLS:START -->"
AGENTS_END = "<!-- SKILLS:END -->"
DESC_LIMIT = 1024


# --------------------------------------------------------------------------- 读取


def read(path):
    return path.read_text(encoding="utf-8")


def load_taxonomy():
    """解析 catalog/taxonomy.yaml（只认本库用到的字段）。"""
    cats, cur = [], None
    for raw in read(TAXONOMY).splitlines():
        line = raw.rstrip()
        m = re.match(r"\s*-\s*id:\s*(.+)$", line)
        if m:
            cur = {"id": m.group(1).strip().strip('"')}
            cats.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r"\s+(name|en|focus|when|priority):\s*(.+)$", line)
        if m:
            cur[m.group(1)] = m.group(2).strip().strip('"')
    return cats


def parse_frontmatter(text):
    """返回 (meta, body)。支持 key: value、[a, b]、> 折叠块。"""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    block, body = text[3:end], text[end + 4:]
    data, key = {}, None
    for raw in block.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw[:1] in (" ", "\t") and key:
            data[key] = (data.get(key) or "") + " " + raw.strip()
            continue
        if ":" not in raw:
            continue
        k, v = raw.split(":", 1)
        key, v = k.strip(), v.strip()
        if v in (">", "|", ">-", "|-", ">+", "|+"):
            data[key] = ""
        elif v.startswith("[") and v.endswith("]"):
            data[key] = [i.strip().strip('"').strip("'") for i in v[1:-1].split(",") if i.strip()]
        else:
            data[key] = v.strip('"').strip("'")
    return data, body


def load_skills():
    out = []
    for path in sorted(SKILLS_DIR.iterdir()):
        if not path.is_dir() or path.name.startswith("."):
            continue
        rec = {"dir": path.name, "path": path, "meta": {}}
        skill_md = path / "SKILL.md"
        rec["has_file"] = skill_md.is_file()
        if rec["has_file"]:
            rec["meta"], _ = parse_frontmatter(read(skill_md))
        out.append(rec)
    return out


def field(skill, key, default=""):
    value = skill["meta"].get(key, default)
    return value if isinstance(value, str) else default


def tags_of(skill):
    value = skill["meta"].get("tags", [])
    if isinstance(value, list):
        return [t for t in value if t]
    return [t for t in str(value).replace(",", " ").split() if t]


def haystack(skill):
    return " ".join(
        [
            field(skill, "name") or skill["dir"],
            skill["dir"],
            field(skill, "description"),
            field(skill, "category"),
            field(skill, "status"),
            field(skill, "source"),
            " ".join(tags_of(skill)),
        ]
    ).lower()


def find_skill(skills, key):
    key = key.strip().lower()
    for s in skills:
        if s["dir"].lower() == key or field(s, "name").lower() == key:
            return s
    return None


def record(skill):
    return {
        "name": field(skill, "name") or skill["dir"],
        "category": field(skill, "category"),
        "tags": tags_of(skill),
        "status": field(skill, "status"),
        "source": field(skill, "source"),
        "license": field(skill, "license"),
        "description": field(skill, "description"),
        "path": str(skill["path"].relative_to(ROOT)),
    }


# --------------------------------------------------------------------------- 校验


def validate():
    cats = load_taxonomy()
    cat_ids = {c["id"] for c in cats}
    skills = load_skills()
    errors, warnings, names = [], [], {}

    for s in skills:
        d = s["dir"]
        if not s["has_file"]:
            errors.append(f"{d}: 缺少 SKILL.md")
            continue
        meta = s["meta"]
        for f in REQUIRED_FIELDS:
            if not meta.get(f):
                errors.append(f"{d}: frontmatter 缺少 {f}")
        name = field(s, "name")
        if name and name != d:
            errors.append(f"{d}: name '{name}' 与目录名不一致")
        if name:
            if name in names:
                errors.append(f"{d}: name '{name}' 与 {names[name]} 重复")
            names[name] = d
        cat = field(s, "category")
        if cat and cat not in cat_ids:
            errors.append(f"{d}: category '{cat}' 不在 catalog/taxonomy.yaml 中")
        status = field(s, "status")
        if status and status not in STATUSES:
            errors.append(f"{d}: status '{status}' 无效（可选 {', '.join(sorted(STATUSES))}）")
        source = field(s, "source")
        if source and source not in SOURCES:
            errors.append(f"{d}: source '{source}' 无效（可选 {', '.join(sorted(SOURCES))}）")
        desc = field(s, "description")
        if len(desc) > DESC_LIMIT:
            errors.append(f"{d}: description 过长（{len(desc)} > {DESC_LIMIT}）")
        if source in ("upstream", "community") and not meta.get("license"):
            warnings.append(f"{d}: 外来技能应补 license 字段")
        if status == "deprecated":
            warnings.append(f"{d}: 已标记 deprecated，确认无引用后可删除目录")

    # 外来技能必须有上游登记，登记过的技能必须存在——否则无从检查更新
    try:
        upstream = load_upstream()
    except OSError as exc:
        errors.append(f"catalog/upstream.yaml 读取失败：{exc}")
        upstream = []
    registered, seen = {}, set()
    for rec in upstream:
        name = rec.get("skill", "")
        if not name:
            errors.append("upstream.yaml: 有一条登记缺少 skill 字段")
            continue
        if name in seen:
            errors.append(f"upstream.yaml: '{name}' 重复登记")
        seen.add(name)
        registered[name] = rec
        if not (SKILLS_DIR / name).is_dir():
            errors.append(f"upstream.yaml: 登记的 '{name}' 在 skills/ 下不存在")
        for f in ("repo", "path"):
            if not rec.get(f):
                errors.append(f"upstream.yaml: '{name}' 缺少 {f}")
    for s in skills:
        if s["has_file"] and field(s, "source") in ("upstream", "community"):
            if s["dir"] not in registered:
                warnings.append(
                    f"{s['dir']}: 外来技能未在 catalog/upstream.yaml 登记，无法检查上游更新"
                )

    # 附件目录规范：只允许 scripts/ references/ assets/，外加自带的工具链目录
    std_dirs = {"scripts", "references", "assets"}
    tool_dirs = {"ooxml", "core"}
    keep_files = {"SKILL.md", "LICENSE.txt", "LICENSE", "requirements.txt"}
    for s in skills:
        if not s["has_file"]:
            continue
        for p in sorted(s["path"].iterdir()):
            if p.name.startswith(".") or p.name in keep_files:
                continue
            if p.is_dir() and p.name in std_dirs | tool_dirs:
                continue
            if p.is_dir():
                warnings.append(
                    f"{s['dir']}/{p.name}: 非标准附件目录（统一用 scripts/、references/、assets/）"
                )
            elif p.suffix.lower() in (".md", ".py", ".js", ".json", ".txt"):
                warnings.append(
                    f"{s['dir']}/{p.name}: 散落文件，应放进 references/ 或 scripts/"
                )

    return skills, cats, errors, warnings


def cmd_check(_args):
    skills, cats, errors, warnings = validate()
    for w in warnings:
        print(f"  warn  {w}")
    for e in errors:
        print(f"  ERROR {e}")
    print(
        f"\n{len(skills)} 个技能 · {len(cats)} 个分类 · "
        f"{len(errors)} 个错误 · {len(warnings)} 条提醒"
    )
    return 1 if errors else 0


# --------------------------------------------------------------------------- 查询


def render_rows(cats, rows):
    order = {c["id"]: i for i, c in enumerate(cats)}
    names = {c["id"]: c["name"] for c in cats}
    rows = sorted(rows, key=lambda s: (order.get(field(s, "category"), 99), s["dir"]))
    lines = []
    current = None
    for s in rows:
        cat = field(s, "category")
        if cat != current:
            if lines:
                lines.append("")
            lines.append(f"[{names.get(cat, cat or '未归类')}]")
            current = cat
        lines.append(
            f"  {s['dir']:<26}{field(s, 'status'):<9}{field(s, 'source'):<9}"
            f"{one_line(field(s, 'description'), 60)}"
        )
    return lines


def cmd_list(args):
    skills, cats, _, _ = validate()
    rows = [
        s
        for s in skills
        if (not args.category or field(s, "category") == args.category)
        and (not args.source or field(s, "source") == args.source)
        and (not args.status or field(s, "status") == args.status)
        and s["has_file"]
    ]
    if args.json:
        print(json.dumps([record(s) for s in rows], ensure_ascii=False, indent=2))
        return 0
    if not rows:
        print("没有符合条件的技能。用 opc stats 看看哪些分类空缺。")
        return 1
    print("\n".join(render_rows(cats, rows)))
    print(f"\n共 {len(rows)} 个")
    return 0


def cmd_search(args):
    skills, cats, _, _ = validate()
    keys = [k.lower() for k in args.keyword]
    rows = [s for s in skills if s["has_file"] and all(k in haystack(s) for k in keys)]
    if not rows:
        print(f"没有匹配「{' '.join(args.keyword)}」的技能。")
        print("要么换个词，要么这个能力还没收进来——用 opc new <分类> <名称> 建一个。")
        return 1
    print("\n".join(render_rows(cats, rows)))
    print(f"\n命中 {len(rows)} 个")
    return 0


def cmd_show(args):
    skills, _, _, _ = validate()
    s = find_skill(skills, args.name)
    if not s:
        print(f"没有找到技能 '{args.name}'。用 opc search <关键词> 找找。")
        return 1
    rec = record(s)
    print(f"名称  {rec['name']}")
    print(f"分类  {rec['category']}")
    print(f"状态  {rec['status']}")
    print(f"来源  {rec['source']}")
    print(f"许可  {rec['license'] or '-'}")
    print(f"标签  {', '.join(rec['tags']) or '-'}")
    print(f"路径  {rec['path']}")
    up = next((r for r in load_upstream() if r.get("skill") == s["dir"]), None)
    if up:
        print(f"上游  {up.get('repo')} · {up.get('path')} @ {up.get('ref', 'main')}")
        base = load_lock()["skills"].get(s["dir"], {})
        print(f"基线  {base.get('commit', '未记录')[:12] or '未记录'}（{base.get('synced_at', '-')}）")
    extras = sorted(p.name for p in s["path"].iterdir() if p.name != "SKILL.md")
    print(f"附件  {', '.join(extras) or '-'}")
    print(f"\n{rec['description']}")
    return 0


def cmd_install(args):
    skills, _, _, _ = validate()
    dest_root = Path(args.dest).expanduser()
    if args.all:
        chosen = [s for s in skills if s["has_file"] and field(s, "status") != "deprecated"]
    else:
        chosen = []
        for name in args.names:
            s = find_skill(skills, name)
            if not s:
                print(f"  跳过：没有找到 '{name}'")
                continue
            chosen.append(s)
    if not chosen:
        print("没有要安装的技能。用 opc list 看清单，或 opc install --all。")
        return 1

    print(f"目标目录：{dest_root}")
    done = 0
    for s in chosen:
        dest = dest_root / s["dir"]
        if dest.is_symlink() or dest.exists():
            print(f"  已存在，跳过：{s['dir']}")
            continue
        if args.dry_run:
            print(f"  [dry-run] {s['dir']} → {s['path']}")
            done += 1
            continue
        dest_root.mkdir(parents=True, exist_ok=True)
        dest.symlink_to(s["path"], target_is_directory=True)
        print(f"  已链接：{s['dir']}")
        done += 1
    print(f"\n{done} 个技能{'将' if args.dry_run else '已'}就位（目标目录原有内容不会被覆盖）。")
    return 0


# --------------------------------------------------------------------------- 上游来源


def load_upstream():
    """解析 catalog/upstream.yaml：每个外来技能一条登记。"""
    if not UPSTREAM.is_file():
        return []
    recs, cur = [], None
    for raw in read(UPSTREAM).splitlines():
        line = raw.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"\s*-\s*(?:skill|id):\s*(.+)$", line)
        if m:
            cur = {"skill": m.group(1).strip().strip('"').strip("'")}
            recs.append(cur)
            continue
        m = re.match(r"\s+(skill|repo|ref|path|license|notice|note):\s*(.+)$", line)
        if m and cur is not None:
            cur[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return recs


def load_lock():
    """读取同步基线（生成物）。缺失或损坏时返回空基线。"""
    empty = {"checked_at": "", "skills": {}}
    if not LOCK.is_file():
        return empty
    try:
        data = json.loads(read(LOCK))
    except json.JSONDecodeError:
        return empty
    data.setdefault("checked_at", "")
    data.setdefault("skills", {})
    return data


def save_lock(lock):
    LOCK.write_text(
        json.dumps(lock, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def dir_sha(path):
    """技能目录的内容指纹：本地改过就能看出来。"""
    digest = hashlib.sha256()
    for p in sorted(path.rglob("*")):
        if p.is_file():
            digest.update(str(p.relative_to(path)).encode("utf-8"))
            digest.update(p.read_bytes())
    return digest.hexdigest()[:16]


_TOKEN_CACHE = []


def github_token():
    """GitHub API 令牌：环境变量优先，否则借用已登录的 gh CLI。

    匿名调用每小时只有 60 次，28 个技能一轮就能耗光。
    """
    if _TOKEN_CACHE:
        return _TOKEN_CACHE[0]
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip()
    if not token:
        try:
            out = subprocess.run(
                ["gh", "auth", "token"], capture_output=True, text=True, timeout=5
            )
            if out.returncode == 0:
                token = out.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            token = ""
    _TOKEN_CACHE.append(token)
    return token


def gh_latest_commit(repo, path, ref="main"):
    """取上游某路径最近一次提交，返回 (sha, date)。"""
    url = "https://api.github.com/repos/{}/commits?path={}&sha={}&per_page=1".format(
        repo, urllib.parse.quote(path), urllib.parse.quote(ref or "main")
    )
    headers = {"User-Agent": "opc-skills-manager", "Accept": "application/vnd.github+json"}
    token = github_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not data:
        raise RuntimeError("上游路径下没有提交记录")
    return data[0]["sha"], data[0]["commit"]["committer"]["date"]


def cmd_sources(args):
    skills, _, _, _ = validate()
    upstream = load_upstream()
    base = load_lock()["skills"]
    by_name = {s["dir"]: s for s in skills if s["has_file"]}

    if args.json:
        print(json.dumps({"upstream": upstream, "baseline": base}, ensure_ascii=False, indent=2))
        return 0
    if not upstream:
        print("还没有登记任何上游来源。在 catalog/upstream.yaml 里加一条，再跑 opc sync --record。")
        return 1

    groups = {}
    for rec in upstream:
        groups.setdefault(rec.get("repo", "?"), []).append(rec)
    for repo, recs in groups.items():
        print(f"\n{repo} @ {recs[0].get('ref', 'main')}  ·  {len(recs)} 个技能")
        for rec in recs:
            name = rec.get("skill", "")
            state = base.get(name, {})
            mark = state.get("commit", "")[:12] or "未记录基线"
            drift = ""
            if state.get("local_sha") and name in by_name:
                drift = " · 本地已改动" if dir_sha(by_name[name]["path"]) != state["local_sha"] else ""
            print(f"  {name:<24}{rec.get('license', '-'):<14}{mark}{drift}")
            print(f"    {rec.get('path', '-')}")

    own = [s["dir"] for s in skills if s["has_file"] and field(s, "source") == "self"]
    print(f"\n外来 {len(upstream)} 个 · 自有 {len(own)} 个")
    print("用 opc sync --check 查有没有更新。")
    return 0


def cmd_sync(args):
    skills, _, _, _ = validate()
    upstream = load_upstream()
    if not upstream:
        print("catalog/upstream.yaml 里没有登记来源，无从检查。")
        return 1
    by_name = {s["dir"]: s for s in skills if s["has_file"]}
    lock = load_lock()
    base = lock["skills"]
    today = date.today().isoformat()

    changed, fresh, same, failed = [], [], [], []
    for rec in upstream:
        name = rec.get("skill", "")
        try:
            sha, when = gh_latest_commit(
                rec["repo"], rec.get("path", name), rec.get("ref", "main")
            )
        except (urllib.error.URLError, RuntimeError, KeyError, ValueError, OSError) as exc:
            failed.append((name, str(exc)))
            continue
        old = (base.get(name) or {}).get("commit", "")
        if not old:
            fresh.append((name, sha, when))
        elif old != sha:
            changed.append((name, old, sha, when))
        else:
            same.append(name)
        base[name] = {
            "repo": rec["repo"],
            "path": rec.get("path", name),
            "ref": rec.get("ref", "main"),
            "commit": sha,
            "commit_date": when,
            "local_sha": dir_sha(by_name[name]["path"]) if name in by_name else "",
            "synced_at": today if (args.record or not old) else (base.get(name) or {}).get("synced_at", today),
        }

    if args.json:
        print(
            json.dumps(
                {"changed": changed, "fresh": fresh, "same": same, "failed": failed},
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for name, old, new, when in changed:
            rec = next(r for r in upstream if r.get("skill") == name)
            print(f"  有更新  {name:<32}{old[:12]} → {new[:12]}  ({when[:10]})")
            print(f"          https://github.com/{rec['repo']}/commits/{rec.get('ref', 'main')}/{rec.get('path', name)}")
        for name, sha, when in fresh:
            print(f"  新基线  {name:<32}{sha[:12]}  ({when[:10]})")
        for name, err in failed:
            print(f"  取不到  {name:<32}{err}")
        if failed and any("403" in err or "rate limit" in err for _, err in failed):
            if github_token():
                print("          令牌已限流或权限不足；确认 GITHUB_TOKEN 有效，或 gh auth login 换一个账号。")
            else:
                print("          匿名 API 每小时 60 次已用尽；gh auth login 后可直接复用 gh 令牌，或设 GITHUB_TOKEN。")
        print(
            f"\n有更新 {len(changed)} · 无变化 {len(same)} · 待建基线 {len(fresh)} · 取不到 {len(failed)}"
        )
        if args.record:
            print("已写入 catalog/upstream.lock.json（下次检查以上面的提交为基线）。")
        elif changed or fresh:
            print("看完 diff、同步完内容后跑 opc sync --record 更新基线。")

    if args.record:
        lock["skills"] = base
        lock["checked_at"] = today
        save_lock(lock)
        return 0
    return 1 if (changed or fresh or failed) else 0


# --------------------------------------------------------------------------- 生成


def esc(text):
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def one_line(text, limit=200):
    text = " ".join((text or "").split())
    text = text.replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def render_index(cats, skills):
    by_cat = {c["id"]: [] for c in cats}
    orphans = []
    for s in skills:
        cat = field(s, "category")
        (by_cat[cat] if cat in by_cat else orphans).append(s)

    lines = [
        "# 技能索引",
        "",
        "> 由 `python3 scripts/catalog.py build` 生成，请勿手工编辑。",
        "",
        f"共 **{len(skills)}** 个技能 · {len(cats)} 个分类 · 生成于 {date.today().isoformat()}",
        "",
        "## 目录",
        "",
    ]
    for c in cats:
        items = by_cat[c["id"]]
        mark = " （空缺）" if not items else ""
        lines.append(f"- [{c['name']}](#{c['id']}) · {len(items)}{mark}")
    if orphans:
        lines.append(f"- [未归类](#uncategorized) · {len(orphans)}")

    for c in cats:
        items = by_cat[c["id"]]
        lines += [
            "",
            f'<a id="{c["id"]}"></a>',
            "",
            f'## {c["name"]} · `{c["id"]}`',
            "",
            f"**关注**：{c.get('focus', '')}",
            "",
            f"**适用**：{c.get('when', '')}",
            "",
        ]
        if not items:
            lines.append("_空缺。这是下一步最该补的分类。_")
            continue
        lines += ["| 技能 | 一句话 | 状态 | 来源 |", "| --- | --- | --- | --- |"]
        for s in sorted(items, key=lambda x: x["dir"]):
            lines.append(
                f"| [`{s['dir']}`](../skills/{s['dir']}/SKILL.md) "
                f"| {one_line(field(s, 'description'))} "
                f"| {field(s, 'status')} | {field(s, 'source')} |"
            )

    if orphans:
        lines += ["", '<a id="uncategorized"></a>', "", "## 未归类", ""]
        for s in sorted(orphans, key=lambda x: x["dir"]):
            lines.append(f"- `{s['dir']}`（category: {field(s, 'category') or '缺失'}）")

    lines += [
        "",
        "## 收录标准",
        "",
        "相关性 3 · 可执行 2 · 可验证 2 · 复用性 2 · 成本 1，满分 10，≥4 收录。",
        "判断细则见根目录 `SKILL.md`。",
        "",
    ]
    return "\n".join(lines)


def render_agents_block(skills, cats):
    order = {c["id"]: i for i, c in enumerate(cats)}
    shown = [s for s in skills if field(s, "status") != "deprecated"]
    shown.sort(key=lambda s: (order.get(field(s, "category"), 99), s["dir"]))

    lines = ["<available_skills>", ""]
    for s in shown:
        lines += [
            "<skill>",
            f"<name>{esc(field(s, 'name') or s['dir'])}</name>",
            f"<description>{esc(one_line(field(s, 'description'), 300))}</description>",
            f"<category>{esc(field(s, 'category'))}</category>",
            "<location>project</location>",
            "</skill>",
            "",
        ]
    lines.append("</available_skills>")
    return "\n".join(lines)


def cmd_build(_args):
    skills, cats, errors, warnings = validate()
    if errors:
        for e in errors:
            print(f"  ERROR {e}")
        print("\n校验未通过，未生成任何文件。先修上面的错误。")
        return 1

    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(render_index(cats, skills), encoding="utf-8")

    if AGENTS.is_file() and AGENTS_START in read(AGENTS) and AGENTS_END in read(AGENTS):
        text = read(AGENTS)
        head, rest = text.split(AGENTS_START, 1)
        _, tail = rest.split(AGENTS_END, 1)
        block = f"{AGENTS_START}\n{render_agents_block(skills, cats)}\n{AGENTS_END}"
        AGENTS.write_text(head + block + tail, encoding="utf-8")
        agents_note = "AGENTS.md 已更新"
    else:
        agents_note = "AGENTS.md 缺少 SKILLS 标记，跳过"

    print(f"索引：{INDEX.relative_to(ROOT)}（{len(skills)} 个技能）")
    print(agents_note)
    for w in warnings:
        print(f"  warn  {w}")
    return 0


# --------------------------------------------------------------------------- 脚手架


def cmd_new(args):
    cats = [c["id"] for c in load_taxonomy()]
    if args.category not in cats:
        print(f"未知分类 '{args.category}'，可选：{', '.join(cats)}")
        return 1
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.name):
        print("技能名需为 kebab-case：小写字母、数字、连字符")
        return 1
    target = SKILLS_DIR / args.name
    if target.exists():
        print(f"{target.relative_to(ROOT)} 已存在")
        return 1

    text = read(TEMPLATE)
    text = text.replace("name: skill-name", f"name: {args.name}", 1)
    text = text.replace("category: strategy", f"category: {args.category}", 1)
    text = text.replace("# 技能名称", f"# {args.name}", 1)
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text(text, encoding="utf-8")
    print(f"已创建 {target.relative_to(ROOT)}/SKILL.md，填写 description 后运行 build")
    return 0


def cmd_stats(_args):
    skills, cats, _, _ = validate()
    by_cat = {c["id"]: [] for c in cats}
    for s in skills:
        by_cat.setdefault(field(s, "category"), []).append(s)

    print(f"{'分类':<16}{'数量':>4}  优先级")
    for c in cats:
        print(f"{c['name']:<14}{len(by_cat[c['id']]):>6}  {c.get('priority', '-')}")
    empties = [c for c in cats if not by_cat[c["id"]]]
    gaps = [c for c in empties if c.get("priority") == "core"]
    sources = {}
    statuses = {}
    for s in skills:
        sources[field(s, "source")] = sources.get(field(s, "source"), 0) + 1
        statuses[field(s, "status")] = statuses.get(field(s, "status"), 0) + 1
    print(f"\n来源：{sources}")
    print(f"状态：{statuses}")
    print(f"覆盖：{len(cats) - len(empties)}/{len(cats)} 个分类有技能")
    if gaps:
        print(f"核心空缺：{', '.join(c['name'] + '(' + c['id'] + ')' for c in gaps)}")
    if empties:
        print(f"全部空缺：{', '.join(c['id'] for c in empties)}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="OPC Skills 技能库管理器")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="校验元数据与分类").set_defaults(func=cmd_check)
    sub.add_parser("build", help="校验并重建索引").set_defaults(func=cmd_build)
    sub.add_parser("stats", help="统计各分类数量").set_defaults(func=cmd_stats)
    p_list = sub.add_parser("list", help="列出技能")
    p_list.add_argument("--category")
    p_list.add_argument("--source")
    p_list.add_argument("--status")
    p_list.add_argument("--json", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="按关键词搜索技能")
    p_search.add_argument("keyword", nargs="+")
    p_search.set_defaults(func=cmd_search)

    p_show = sub.add_parser("show", help="查看单个技能的元数据")
    p_show.add_argument("name")
    p_show.set_defaults(func=cmd_show)

    p_install = sub.add_parser("install", help="把技能链接进 agent 的技能目录")
    p_install.add_argument("names", nargs="*")
    p_install.add_argument("--all", action="store_true")
    p_install.add_argument("--dest", default=str(Path.home() / ".agents" / "skills"))
    p_install.add_argument("--dry-run", action="store_true")
    p_install.set_defaults(func=cmd_install)

    p_sources = sub.add_parser("sources", help="列出上游来源与同步基线")
    p_sources.add_argument("--json", action="store_true")
    p_sources.set_defaults(func=cmd_sources)

    p_sync = sub.add_parser("sync", help="检查上游更新，或记录新基线")
    p_sync.add_argument("--check", action="store_true", help="只检查（默认行为）")
    p_sync.add_argument("--record", action="store_true", help="把当前上游提交记为基线")
    p_sync.add_argument("--json", action="store_true")
    p_sync.set_defaults(func=cmd_sync)

    p_new = sub.add_parser("new", help="新建技能骨架")
    p_new.add_argument("category")
    p_new.add_argument("name")
    p_new.set_defaults(func=cmd_new)

    args = parser.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
