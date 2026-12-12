"""生成首批 outreach 候选清单（只派生统计，不复制章程原文）。

用法:
    .venv/bin/python work/build_outreach_candidates.py

数据来源:
  - data/processed/panel-2026-12-10.json  T1 sidecar（status / stars / pushed_at）
  - data/cache/panel/2026-12-10/          T1 原文缓存（只读，用于重跑规则）

产物:
  - work/outreach/candidates-2026-12-12.csv
  - work/outreach/snippets-2026-12-12.md

候选只用于人工挑选，不是外部使用者证据；判据 6 仍为 0，直到有人真的跑 compare。
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from agent_charters import (CATEGORIES, analyze_text, category_coverage,
                            load_corpus, substantive)

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "data/processed/panel-2026-12-10.json"
CACHE = ROOT / "data/cache/panel/2026-12-10"
OUT = ROOT / "work/outreach"
DATE = "2026-12-12"

# 构建/测试命令的存在性只用于诊断文案，不进入分类结果。
TEST_RE = re.compile(
    r"\b(pytest|npm (run )?test|yarn test|pnpm test|make test|go test|cargo test|"
    r"mvn test|gradlew? test|bundle exec rspec|dotnet test|phpunit|tox|nox|"
    r"just test|task test)\b",
    re.I,
)


def load_rows() -> list[dict]:
    panel = json.loads(PANEL.read_text(encoding="utf-8"))["repos"]
    rows = []
    for repo, meta in panel.items():
        if meta.get("status") != "ok" or (meta.get("stars") or 0) < 100:
            continue
        path = CACHE / (repo.replace("/", "__") + ".md")
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        rec = analyze_text(text, {"repo_full_name": repo})
        if not rec["is_substantive"] or rec["is_pointer"]:
            continue
        if rec["doc_language"] not in ("zh", "mixed"):
            continue
        absent = [c for c in CATEGORIES if c not in rec["categories"]]
        rec.update(
            repo=repo,
            stars=meta["stars"],
            pushed_at=(meta.get("pushed_at") or "")[:10],
            absent=absent,
            has_test=bool(TEST_RE.search(text)),
        )
        rows.append(rec)
    return rows


def coverage(cov: dict[str, float], cat: str) -> str:
    return f"{cov.get(cat, 0):.1f}%"


def diagnose(row: dict, cov: dict[str, float], lang: str = "zh") -> list[str]:
    """给出只依赖结构化字段的诊断，不臆测内容质量。"""
    out = []
    if "gotchas" not in row["categories"]:
        if lang == "zh":
            out.append(f"gotchas 为空：语料库中只有 {coverage(cov, 'gotchas')} 的实质文件写了踩坑，这一类也最容易被漏标")
        else:
            out.append(f"`gotchas` absent: only {coverage(cov, 'gotchas')} of substantive files in the corpus record pitfalls, and this is the class most often missed by the extractor")
    if "agent_meta" not in row["categories"]:
        if lang == "zh":
            out.append(f"agent_meta 为空：语料库覆盖 {coverage(cov, 'agent_meta')}，多用于交代 agent 该不该自己提交、开 PR、改生成文件")
        else:
            out.append(f"`agent_meta` absent: {coverage(cov, 'agent_meta')} corpus coverage; usually covers whether the agent may commit, open PRs, or edit generated files")
    if "boundaries" in row["categories"]:
        if lang == "zh":
            out.append(f"已有 boundaries（{row['category_counts']['boundaries']} 处）：可对照看是否只写了禁令、没写例外")
        else:
            out.append(f"`boundaries` present ({row['category_counts']['boundaries']} hits): worth checking whether it lists exceptions as well as prohibitions")
    if row["bytes"] < 2500:
        if lang == "zh":
            out.append(f"全文 {row['bytes']} B，偏薄：同框实质文件中位约 8 KB，短文件更容易漏掉 workflow/environment")
        else:
            out.append(f"{row['bytes']} B is thin: the median substantive file in this frame is about 8 KB, and short files tend to omit `workflow` / `environment`")
    if "build_test" not in row["categories"] and row["has_test"]:
        if lang == "zh":
            out.append("仓库里有测试命令，但章程没写该不该跑、跑哪一层")
        else:
            out.append("The repo has test commands, but the charter does not say whether or which layer to run")
    if row["ref_targets"] > 20:
        if lang == "zh":
            out.append(f"正文有 {row['ref_targets']} 处文件引用：这是待核验的引用，不能据此断言断链")
        else:
            out.append(f"{row['ref_targets']} file references: these are unverified targets, not evidence of broken links")
    return out[:3]


def zh_snippet(row: dict, cov: dict[str, float]) -> str:
    absent = "、".join(row["absent"]) if row["absent"] else "无"
    lines = [
        f"看到 `{row['repo']}` 的章程（{row['bytes']} B），拿 558 份语料库对照跑了一下：",
        f"九类里覆盖 {9 - len(row['absent'])}/9，缺的是 `{absent}`。",
        "",
        *[f"- {d}" for d in diagnose(row, cov, "zh")],
        "",
        "这不是评分，只是指出语料库里写得最多、而这份文件没覆盖的格子。",
        "完整输出：`pipx install agent-charters && agent-charters compare AGENTS.md`；"
        "或者把文件贴给我，我跑完把结果回在这里。",
    ]
    return "\n".join(lines)


def en_snippet(row: dict, cov: dict[str, float]) -> str:
    absent = ", ".join(f"`{c}`" for c in row["absent"]) or "none"
    lines = [
        f"I ran the corpus comparison against the {row['bytes']} B charter in `{row['repo']}`:",
        f"{9 - len(row['absent'])}/9 categories covered; absent: {absent}.",
        "",
        *[f"- {d}" for d in diagnose(row, cov, "en")],
        "",
        "This is not a score. It only flags categories that are common in the corpus and absent here.",
        "Full output: `pipx install agent-charters && agent-charters compare AGENTS.md`.",
    ]
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = load_rows()
    cov = category_coverage(substantive(load_corpus()))
    rows.sort(key=lambda r: (-(9 - len(r["absent"])), -r["stars"]))
    csv_path = OUT / f"candidates-{DATE}.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([
            "repo", "stars", "doc_language", "bytes", "sections", "ref_targets",
            "pushed_at", "covered", "absent", "diagnosis",
        ])
        for r in rows:
            w.writerow([
                r["repo"], r["stars"], r["doc_language"], r["bytes"],
                r["section_count"], r["ref_targets"], r["pushed_at"],
                9 - len(r["absent"]), ";".join(r["absent"]),
                " | ".join(diagnose(r, cov)),
            ])

    md_path = OUT / f"snippets-{DATE}.md"
    lines = [
        f"# Outreach 候选与可粘贴文案（{DATE}）",
        "",
        "> **待人发送。** 本文件由 `work/build_outreach_candidates.py` 生成，只读 T1 sidecar",
        "> 与本地原文缓存，只写派生统计，不含原文摘录。机器不自动发帖。",
        ">",
        "> 这不是外部使用者证据：判据 6 仍是 0，直到有非作者自己跑出结果并回帖。",
        "",
        "筛选口径：T1 `status == ok`、`stars >= 100`、实质文件、非指针、",
        f"`doc_language in (zh, mixed)`；共 **{len(rows)}** 仓。英文池另有约 392 仓，",
        "需要时把语言过滤去掉重跑。",
        "",
        "发送顺序建议：先 1–3 家高覆盖（8/9 或 7/9）且有近期 push 的仓库，",
        "文案里只谈缺的格子，不要断言文件质量差；有 `ref_targets` 的仓库只写",
        "“待核验引用”，不声称断链。",
        "",
        "## 候选总表",
        "",
        "| 仓库 | stars | 语言 | 字节 | 覆盖 | 缺 | 最近 push |",
        "|---|---:|---|---:|---:|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| `{r['repo']}` | {r['stars']} | {r['doc_language']} | {r['bytes']} | "
            f"{9 - len(r['absent'])}/9 | {', '.join(r['absent']) or '-'} | {r['pushed_at']} |"
        )
    lines += ["", "## 逐仓文案", ""]
    for r in rows:
        lines += [
            f"### `{r['repo']}`",
            "",
            f"- stars: {r['stars']} ｜ 语言: {r['doc_language']} ｜ 字节: {r['bytes']} ｜ "
            f"章节: {r['section_count']} ｜ refs: {r['ref_targets']}",
            f"- 覆盖: {9 - len(r['absent'])}/9 ｜ 缺: {', '.join(r['absent']) or '-'}",
            "",
            "```text",
            zh_snippet(r, cov),
            "```",
            "",
            "<details><summary>English variant</summary>",
            "",
            "```text",
            en_snippet(r, cov),
            "```",
            "",
            "</details>",
            "",
        ]
    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"candidates: {len(rows)}")
    print(csv_path.relative_to(ROOT))
    print(md_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
