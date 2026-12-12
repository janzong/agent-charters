# 邮件触达：一步一步做（2026-12-13）

> 目标：让 1–3 位非作者真实跑一次 `compare` 或贴回结果。发送本身不计入判据 6。
> 下面三封都已在 2026-12-12 用 GitHub API 复核：文件仍在、字节数与缺口来自当前文件。
> `tw93/Waza`、`looplj/axonhub`、`xerrors/Yuxi` 的章程在 T1 后已改，旧数字作废，不放进首批。

## 发送顺序

| 顺序 | 对象 | 渠道 | 地址 | 为什么先发 |
|---|---|---|---|---|
| 1 | `ConardLi/easy-dataset` | 邮件 | `lisqpersonal@163.com` | 章程 5,392 B 未变；7/9；个人维护者；中文项目，邮件匹配度高 |
| 2 | `walkinglabs/hands-on-modern-rl` | 邮件 | `physicoada@gmail.com` | 章程 6,008 B 未变；6/9；有个人主页，身份可核 |
| 3 | `alibaba/nacos` | Discussions | <https://github.com/alibaba/nacos/discussions/new?category=q-a> | 24,727 B 正文 + 11 B `CLAUDE.md`；问题具体，适合公开问 |

先把第 1 封发出去。等 48 小时没有回复，再发第 2 封。Discussions 那条可以和第 1 封同一天发，
因为它是公开渠道，不占对方私人收件箱。

## 第 1 步：发 `ConardLi/easy-dataset`

1. 打开邮箱，新邮件。
2. 收件人：`lisqpersonal@163.com`
3. 主题：`easy-dataset 的 AGENTS.md 有 7/9 类，缺 boundaries 和 agent_meta`
4. 正文粘贴下面整段（从“你好”到最后一行）。发送前把 `[你的名字]`
   换成你的署名；其余数字已用当前文件复核，不需要改。

```text
你好，

我在整理 GitHub 上公开的 AGENTS.md，用 558 份语料库对 easy-dataset 的
AGENTS.md（5,392 B，推测是目前 main 上这份）跑了一次对照：

- 覆盖 7/9 类
- 缺 boundaries 和 agent_meta
- 正文里有 9 处文件引用（例如指向其他文档），这些目标我没有逐个核验，
  不断言断链

boundaries 在语料库里覆盖率 85.7%，是最厚的一类；agent_meta 覆盖 25.8%，
通常写 agent 能不能自己提交、开 PR、改生成文件。easy-dataset 是数据处理类
项目，这两类如果没写，agent 容易在“能不能直接改数据/提交”上做错决定。

这不是评分，也不要求你改仓库。想确认的是：这份章程是否还在维护？
如果方便，回一句“在维护”或者贴一份最新版本，我把完整对照结果回给你。
也可以自己跑：

pipx install agent-charters && agent-charters compare AGENTS.md

——
[你的名字]
github.com/janzong/agent-charters
```

5. 发送。
6. 把发送时间、主题复制到 `work/outreach/sent-2026-12-13.md` 的表格里。

## 第 2 步：发 `walkinglabs/hands-on-modern-rl`

1. 收件人：`physicoada@gmail.com`
2. 主题：`hands-on-modern-rl 的 AGENTS.md：6/9，缺 overview / environment / gotchas`
3. 正文（同样把 `[你的名字]` 换成你的署名）：

```text
Hi,

I maintain agent-charters, a public corpus of 558 AGENTS.md files and a small
comparison tool. I ran it against the AGENTS.md in hands-on-modern-rl
(6,008 B): 6/9 categories covered; absent are overview, environment, and gotchas.

The one I would look at first is environment. This is a hands-on RL course, so
the setup is the most likely place for an agent to go wrong: Python and CUDA
versions, GPU assumptions, whether notebooks are expected to run end to end.
In the corpus, environment appears in 45.0% of substantive charters; yours does
not currently have it.

gotchas is the other gap, and the one readers usually value most: the corpus
has only 13.6% coverage there, and the extractor is weakest on that class, so a
"missing" is not proof it is absent in spirit.

This is not a score and I am not asking you to change the repo. Two questions:

1. Is the 6,008 B AGENTS.md on main still the one you maintain?
2. If you paste the file back (or reply with a link), I will run the full
   comparison and send the output.

Reproduce locally:
pipx install agent-charters && agent-charters compare AGENTS.md

--
[你的名字]
github.com/janzong/agent-charters
```

4. 发送，并记到 `sent-2026-12-13.md`。

## 第 3 步：在 `alibaba/nacos` Discussions 发一条

1. 打开 <https://github.com/alibaba/nacos/discussions/new?category=q-a>
2. 标题：`AGENTS.md 24,727 B，但 CLAUDE.md 只有一行 @AGENTS.md`
3. 正文（同样把署名换掉）：

```text
我在整理公开的 AGENTS.md 语料，按 558 个仓库的规则对 nacos 的 AGENTS.md
做了一次对照：覆盖 7/9 类，没有 environment 和 gotchas。

比缺哪类更具体的是一个使用层面的细节：仓库根目录的 CLAUDE.md 只有 11 字节，
内容是 @AGENTS.md。Claude Code 默认优先读 CLAUDE.md，是否展开 @ 导入取决于
版本与配置；如果某个环境没有展开，AGENTS.md 里的规则就等于没读到。

我没有改任何文件，也不断言现在一定出错。想确认的是：
1. 你们是否预期所有 agent 都读到 AGENTS.md？
2. 如果 CLAUDE.md 没有展开，是否有其他机制保证规则生效？

如果方便，可以在这里贴一份 AGENTS.md，我用 agent-charters compare 跑一遍，
把完整输出回在这个帖子里。也可以自己跑：

pipx install agent-charters && agent-charters compare AGENTS.md
```

4. 发帖后复制帖子 URL，记到 `sent-2026-12-13.md`。

## 发完之后

- 有人回复“在维护 / 已改 / 贴文件”，回到本会话贴链接或原文摘要。
- 对方真的跑出 `compare` 输出：判据 6 从 0 记到 1，同时写进 `STATE.md` §2。
- 对方只回复“收到 / 谢谢”：只记“已触达”，判据 6 仍是 0。
- 两周没有回复：不再追同一封；下一批候选是 `thunderbird/thunderbolt` 和
  `doocs/md`，但换渠道前先重新核对文件是否又变了。

## 不要做

- 不要群发同一封邮件给多个 `support@` 地址。
- 不要在邮件里贴对方章程的整段原文。
- 不要说“你的文件有问题”“你缺了关键内容”；只说“语料库里这一类覆盖率高，
  这份文件当前没有”。
- 不要用旧字节数：`tw93/Waza`、`looplj/axonhub`、`xerrors/Yuxi` 在 T1 后已改，
  首批不引用它们。
