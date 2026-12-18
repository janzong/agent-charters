# 邮件触达方案（2026-12-13）

> **待人发送。** 这是草稿，不是已发送记录。发出去之前逐封读一遍。
> 邮件触达不自动计入判据 6：只有收件人自己运行 `compare` 或贴回结果，才算外部使用者。

## 先纠正一件事

上一条把“邮件”和“中文社区”当成两选一。实际不是：邮件是渠道，中文社区是受众。
候选里真正具备发送条件的只有少数几家，最稳的是 **GitHub Discussions 公开讨论**；
发到维护者公开邮箱的短邮件作为补充。两者都只发 1–3 封，不群发。

## 首选：两家 `CLAUDE.md` 是指针的仓库

> ⚠️ **2026-12-18 更正（Nacos #16155 回帖）**：单行 `@AGENTS.md` 是 Claude Code
> 文档化的导入方式；仓库内 `@path` 在会话启动时展开，导入层级最多四层，审批框只针对
> 工作目录外的导入。因此“仓库内单行导入可能没生效”这个前提**不成立**，下面的
> Nacos / doocs/md 文案不再按原样发送。Nacos 帖已由作者在回帖中承认这一点。

2026-12-12 用 GitHub API 实查：

| 仓库 | AGENTS.md | CLAUDE.md | 估算覆盖 | Discussions | 依据 |
|---|---:|---:|---:|---|---|
| `alibaba/nacos` | 24,727 B | 11 B，正文 `@AGENTS.md` | 7/9，缺 `environment`、`gotchas` | 有，Q&A 类，最近仍有回复 | `work/outreach/snippets-2026-12-12.md` |
| `doocs/md` | 11,110 B | 11 B，正文 `@AGENTS.md` | 6/9，缺 `boundaries`、`gotchas`、`agent_meta` | 有，部分讨论更新到 2026-07 | 同上 |

~~两家共同的问题不是“章程写得不好”，而是：**Claude Code 默认优先读 `CLAUDE.md`**。
`CLAUDE.md` 只写一行 `@AGENTS.md`，Claude Code 是否真的展开这种导入，取决于版本与配置；
不同工具的行为不一致。~~ **这段前提已被 Nacos #16155 的回帖推翻**：仓库内的 `@AGENTS.md`
是官方支持的导入写法；不同工具（非 Claude Code）的行为仍需分别核验，但不能把
“Claude Code 可能读不到”当作外联依据。

这不是要求改名，也不是说现有写法一定坏。原计划的两个问题**已作废**，不要原样发送：

1. 你们是否知道 Claude Code 会先读 `CLAUDE.md`？
2. 如果 `CLAUDE.md` 没有被展开，`AGENTS.md` 里的规则就完全不生效，这个风险是否已评估？

## 备选：`thunderbird/thunderbolt`

- `AGENTS.md` 与 `CLAUDE.md` 都是 48,924 B，但 **sha 不同**（不是符号链接，是两份独立副本）。
- 覆盖 6/9，缺 `overview`、`gotchas`、`agent_meta`。
- Discussions 最近仍有活动，仓库不是 fork。
- 价值在“两份副本会漂移”：建议其中一份作为唯一来源，另一份用链接或生成方式保持同步。
- ⚠️ 不要在邮件里断言“两份内容已经不一致”；未经逐行 diff，只说“两份独立副本有漂移风险”。

## 不推荐优先发的

- `lobehub/lobehub`：覆盖率最高（8/9），但 Discussions 停在 2025-02；其公开邮箱是
  `hello@lobehub.com`，属于产品/商务入口，发技术建议大概率转不到维护者。
- `ZhuLinsen/daily_stock_analysis`：没有公开邮箱，Discussions 关闭，只有 Issues。
- `Tencent/AI-Infra-Guard`、`Mai-with-u/MaiBot`、`langbot-app/LangBot`：
  虽然开源，但讨论页主要是公告，维护者公开邮箱缺失或属于团队入口。
- 任何 `support@` / 公司总邮箱：只用于“联系”，不适合承载一次具体诊断。

## 邮件正文 A：`alibaba/nacos`（❌ 已发出，且前提已被回帖更正；勿重发）

```text
主题：AGENTS.md 24,727 B，但 CLAUDE.md 只有一行 @AGENTS.md

你好，

我在整理 GitHub 上 AGENTS.md 的公开语料，按 558 个仓库的规则对 nacos 的
AGENTS.md 做了一次对照：覆盖 7/9 类，没有 environment 和 gotchas。

比缺哪类更重要的是一个使用层面的细节：仓库根目录的 CLAUDE.md 只有 11 字节，
内容是 @AGENTS.md。Claude Code 默认优先读 CLAUDE.md，是否展开 @ 导入取决于
版本与配置；如果某个环境没有展开，AGENTS.md 里的规则就等于没读到。

我没有改你们任何文件，也没有断言现在一定出错。想确认的是：
1. 你们是否预期所有 agent 都读到 AGENTS.md？
2. 如果 CLAUDE.md 没有展开，是否有其他机制保证规则生效？

如果方便，可以在 Discussions 或回信里贴一份 AGENTS.md，我用
agent-charters compare 跑一遍，把完整输出回给你。也可以自己跑：
pipx install agent-charters && agent-charters compare AGENTS.md

——
Janz / github.com/janzong/agent-charters
```

## 邮件正文 B：`doocs/md`（❌ 前提已作废；勿按原文发送）

```text
主题：md 的 CLAUDE.md 只有 @AGENTS.md 一行，Claude Code 是否一定读到 AGENTS.md？

你好，

我在整理 AGENTS.md 语料时看到 doocs/md 的 AGENTS.md 有 11,110 B，
仓库根的 CLAUDE.md 只有 11 字节，内容是 @AGENTS.md。

Claude Code 默认优先读 CLAUDE.md，是否展开 @ 导入取决于版本与配置；
如果没有展开，AGENTS.md 里的规则就不会进入上下文。这不是说现有配置错了，
只是想确认你们是否有意用这种单行导入，以及有没有在多个工具上验证过。

另外按语料库对照，这份章程覆盖 6/9 类，缺 boundaries / gotchas / agent_meta。
gotchas 是整个语料库里最少人写、也最有用的一类：你们踩过的坑如果没写进去，
下一个 agent 会重新踩一遍。

想跑完整对照：
pipx install agent-charters && agent-charters compare AGENTS.md
也可以把文件贴给我，我跑完回结果。

——
Janz / github.com/janzong/agent-charters
```

## 发送检查清单

- [ ] 先发 `alibaba/nacos` 的 Discussions（Q&A 类），不要先发 Issue。
- [ ] 再发 `doocs/md` 的 Discussions，标题用“问题”而不是“建议”。
- [ ] 邮件只发给维护者个人公开邮箱；没有个人邮箱的仓库不发群发邮件。
- [ ] 每封邮件只提一个问题，不发附件，不贴对方原文整段。
- [ ] 发出后把链接/截图记到 `work/outreach/sent-2026-12-13.md`，包括对方是否回复。
- [ ] 对方回复后，把回帖链接或邮件摘要贴回本会话；判据 6 只在对方真的跑了
      `compare` 或其结果时记 1。

## 英文正文 C：`thunderbird/thunderbolt`（可直接粘贴）

```text
Subject: Two independent copies of the agent charter (AGENTS.md / CLAUDE.md)

Hi,

I maintain agent-charters, a public corpus of 558 AGENTS.md files and a small
comparison tool. I ran it against the AGENTS.md in thunderbolt: 6/9 categories
covered; absent are overview, gotchas, and agent_meta.

The structural thing I noticed is separate from coverage: AGENTS.md and
CLAUDE.md are both 48,924 B but have different blob SHAs, so they look like two
independent copies rather than a link. If that is intentional, fine. If not,
the two copies will drift the first time one is edited.

I have not changed anything in your repo and I am not claiming the copies
differ today. Two questions:

1. Is one of the two meant to be the source of truth?
2. Would a link (or a generated copy) be acceptable, or does your tooling
   require two real files?

Full output if you want to reproduce it:
pipx install agent-charters && agent-charters compare AGENTS.md

--
Janz / github.com/janzong/agent-charters
```

## 实查记录

```text
仓库                              AGENTS.md   CLAUDE.md   Discussions
alibaba/nacos                     24,727 B    11 B        yes（Q&A，2026-01 仍有回复）
doocs/md                          11,110 B    11 B        yes（部分更新到 2026-07）
thunderbird/thunderbolt           48,924 B    48,924 B    yes（近期有活动；两份 sha 不同）
lobehub/lobehub                   16,980 B    absent      yes（停在 2025-02）
ConardLi/easy-dataset              5,392 B    absent      yes（停在 2025-06）
```

数据来源：`gh api repos/<repo>/contents/<file>` 与 `gh api repos/<repo>/discussions`，
2026-12-12 实查。文件大小以 GitHub API 的 `size` 为准；覆盖率以 T1 sidecar + 本地缓存重跑为准。
