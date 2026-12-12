# 纵向面板 T1 报告（2026-12-10）

> 本期按 `work/longitudinal-T1-preregistration.md` 读法执行：只加期、不改 558 仓面板、
> 不重标 T0 / T0.5、不因单点新增维度。本报告区分 **T0 → T1**（预注册主口径）与
> **T0.5 → T1**（同一采集 schema 的短期对照）。

## 1. 采集合约

```text
collection_date:  2026-12-10
timer:            agent-charters-panel.timer
triggered:        yes，systemd journal 03:37:01 启动、03:37:50 完成
command:          .venv/bin/python work/panel_run.py --date 2026-12-10
rows:             558
frame:            data/processed/baseline-2026-09-10.tsv（558 仓 vintage 2026-09）
ruleset_version:  ruleset_v0.1.9
extractor_version: extract_v1
```

采集前备份 `data/raw/full_manifest.pre-T1.jsonl` 在 2026-12-10 事后核对时**不存在**；
本期是 timer 自动采集，采集已完成后无法补造备份。该缺口不影响本报告的面板指标，但
预注册 §2 的备份动作**未留证据**，记录在此，不在事后文件上补写。

## 2. 产物与校验和

```text
data/processed/baseline-2026-12-10.tsv
  c8a38d8ab0d2fcfe1bd7cd482a2659589dfede791ec0f376a8d78db301693d9c
data/processed/panel-2026-12-10.json
  35fa705f2c19d6f626911cc57e1368f3211a3efdffedddd8e0810a1b1f800283
work/longitudinal-T1-report.md
  本文件（提交后由 Git 记录；不把报告自身哈希写死）
```

路径说明：预注册 §6 把 sidecar 写成 `work/panel-2026-12-10.json`，实际实现沿用 T0.5
与 `panel_run.py` 的既定落点 `data/processed/panel-2026-12-10.json`。数据内容不变，仅修正
预注册中的过时路径；**不移动 T0.5 sidecar**。

TSV 保持 T0/T0.5 的六列 schema：

```text
repo_full_name  file_path  file_sha  bytes  doc_language  retrieved_at
```

行数 558；`retrieved_at` 全为 `2026-12-10`。`fetch_status` 在 sidecar 的 `repos[*].status`。

## 3. 行数与状态

```text
expected_repositories: 558
rows_written:          558
present:               551（非空 file_sha）
missing:                 4
dead:                    3
unknown:                 0
moved:                   0
archived:                7
alive（ok + archived）: 551 / 558 = 98.7%
```

状态计数：

```text
ok        544
archived    7
missing     4
dead        3
```

7 个无文件 sha 的仓库与 `missing 4 / dead 3` 逐一对应，没有把抓取抖动计入死亡。
死亡与消失名单：

```text
dead:    NomaDamas/katok
         YurunChen/repo-docs-skills
         ministryofjustice/hmpps-contacts-ui
missing: Fergana-Labs/stash
         oldantique/zotkit
         openinterpreter/openinterpreter
         udecode/plate
```

相对 T0.5 新归档 4 个：`RightNow-AI/openfang`、`campfirein/byterover-cli`、
`luminik-io/alfred`、`rufolangus/AAOSP`；T0.5 的 3 个归档仓库在 T1 仍归档。
本期的 4 个 missing 与 3 个 dead 都是相对 T0.5 新增。

## 4. 在场与内容变化

### 4.1 预注册主口径：T0 → T1

以 T0 的 558 个仓库为同框基准：

```text
T0 unchanged:      204
T0 changed:        347
T0 newly missing:    7（4 missing + 3 dead，T0 时有 sha）
new in frame:        0
changed / 558:      62.2%
changed / present:  63.0%（347 / 551）
```

### 4.2 短期对照：T0.5 → T1

```text
T0.5 unchanged:    208
T0.5 changed:      343
T0.5 newly missing:  7
new in frame:        0
changed / 558:      61.5%
changed / present:  62.3%（343 / 551）
```

这里只能说明文件 sha 变了，不能据此推断章程质量、合规率或生态迁移。

## 5. 语义稳态

预注册定义：**仓库在本期有 push，但章程 sha 未变 / 未变文件数**。

```text
T0 → T1:
  unchanged files:                  204
  unchanged with push after T0:     145
  stable:                          145 / 204 = 71.1%

T0.5 → T1:
  unchanged files:                  208
  unchanged with push after T0.5:   146
  stable:                          146 / 208 = 70.2%
```

`146` 与 `208` 分别是**分子与分母**，不是互相替代的关系。若以 T0 为 push 起点，分子为
`145/204`；若以 T0.5 为起点，分子为 `146/208`。本报告以 T0.5 的短期读法报 70.2%，并在主口径
保留 T0 的 71.1%。

## 6. 模板簇与指针

同 sha 出现多于一次的文件：

```text
sha 681311eb9c…  23 个仓库  均为 9 B `CLAUDE.md`
sha e69de29bb2…   2 个仓库  均为 0 B
合计：2 簇 / 25 个仓库
```

9 B 的 `CLAUDE.md` 正文就是 `CLAUDE.md` 这一行（导入/指路形态），不是实质章程。
0 B 文件同样不能计入实质章程。两簇都**不是**机写实质模板的证据。

小文件异常探针：38 个文件小于 50 B，其中 24 个为 9 B、2 个为 0 B；另外有 13 B、
17 B、21 B、29 B 等更短的指路文件。严格按 `pointers.is_pointer_body` 复核，缓存正文中
只有 5 个满足“薄 + 在指路 + 自身无规则”的指针条件；**没有逐个跟随目标做外网可达性验证**，
因此本报告只报指针形态数量，不声称目标全部可达或断链。

相对 T0.5，9 B 同 sha 簇从 31 个仓库缩到 23 个，0 B 簇从 2 个保持 2 个；
总模板簇数从 3 降到 2。簇减少不能解释为生态转向，只能记为单点结构变化。

## 7. 与 T0 / T0.5 对照

| 指标 | T0.5 | T1 | 变化 |
|---|---:|---:|---|
| 存活 / 558 | 558 | 551 | −7 |
| dead | 0 | 3 | +3 |
| missing | 0 | 4 | +4 |
| archived | 3 | 7 | +4 |
| 同框内容未变 | 455 | 208 | −247 |
| 同框内容已改 | 103 | 343 | +240 |
| 模板簇 / 仓库 | 3 / 35 | 2 / 25 | −1 / −10 |

T0.5 的“内容未变 455 / 已改 103”是相对 T0 的 6 天短期读数；T1 的本节对照写的是
T0.5 → T1 的较长期读数。两者不能拼成同一条趋势线，T1 只能作为下一个点。

## 8. 口径检查

- `fetch_status` 只从 sidecar 读取，没有把状态新增到 TSV。
- `unknown = 0` 时没有把任何抓取失败当死亡；`moved = 0`。
- 归档仓库仍算存活，同时单列 `archived`；没有把归档计死。
- 内容变化只比较有 sha 的同框文件；missing/dead 单列，不混入“已改”。
- 模板簇只按同 `file_sha` 计数，不把指针/空文件解释成机写实质模板。
- 没有因 T1 改变采样框，也没有重标 T0 / T0.5。

## 9. 解释边界

T1 能回答：仓库是否仍存活、章程是否仍在原路径、文件 sha 是否变化、指针/空壳簇是否变化。

T1 不能回答：章程是否更有效、智能体是否更遵守、生态是否已经转向 `CLAUDE.md`、
机写比例是否上升、治理质量是否提高、长期存活原因。这些需要 T2/T3/T4 序列或外部证据。

**一句话结论**：面板仍稳定，558 仓中 551 仓在场；内容变化面相对 T0.5 明显扩大，
但模板簇没有增长，指针/空壳仍是结构最多的那一类。单期数据不支持任何生态趋势判断。

## 10. 提交契约

```text
data/processed/baseline-2026-12-10.tsv
data/processed/panel-2026-12-10.json
work/longitudinal-T1-report.md
STATE.md
```

提交信息：`data(panel): add 2026-12-10 T1 vintage`

下期 T2：`2027-03-10`，仍沿用同一面板与读法；`panel_run.py` 的 report-only 输出与
本报告口径一致，后续可直接复算。
