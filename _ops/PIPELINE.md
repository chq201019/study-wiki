# study-wiki 长期扩充流水线（PIPELINE）

> 这份文档是「下一轮怎么开工」的唯一入口。任何时候接手，先读它，再读 `_ops/wiki_state.json`。
> 原则：**先查权威资料，再动笔；每一页都可追溯；不设回退次数上限，失败了从断点继续。**

## 1. 两条线，四个动作

```mermaid
flowchart LR
  Q[队列 / 台账] --> V[校验线 V]
  Q --> E[扩充线 E]
  E --> E1[E1 扩充现有页]
  E --> E2[E2 开新内容]
  V --> R[权威资料核对]
  E1 --> R
  E2 --> R
  R --> W[写作 / 修订]
  W --> G[质量门禁]
  G -->|通过| B[本地构建]
  G -->|不通过| W
  B --> D[服务器发布]
  D --> P[GitHub 推送]
  P --> S[回写台账]
  S --> Q
```

| 线 | 代号 | 做什么 | 完成标准 |
| --- | --- | --- | --- |
| 校验 | `V` | 抽出页面里可核查的事实（引脚、寄存器、电压/电流、时序、API、命令），对照数据手册/官方文档逐条核对，只改有证据的错误 | 每条 claim 有结论（正确/已改正/无法核实并降级表述），页面 `## 参考资料` 有可访问来源 |
| 扩充-现有 | `E1` | 把过短、缺原理、缺验证的页面补成完整一课 | 250～450 行，骨架齐全，至少 1 mermaid + 1 表格 + 2 段代码，来源可访问 |
| 扩充-新开 | `E2` | 从 backlog 里开新栏目/新页 | 同上；另外侧边栏、栏目首页、上下页互链齐全 |

**没有回退次数上限**：任何一步失败就停在该步，状态保留，下次从该步继续；不设「最多重试 N 次」，也不自动丢弃已完成的页面。

## 2. 状态文件（唯一事实来源）

`_ops/wiki_state.json`：

```json
{
  "schema": 1,
  "round": 1,
  "updated_at": "2026-12-12T16:30:00+08:00",
  "pages": {
    "docs/software/python/perf.mdx": {
      "title": "性能剖析",
      "section": "software/python",
      "lines": 300,
      "status": "verified",
      "lane": "V",
      "round": 1,
      "claims_checked": 8,
      "fixes": 2,
      "sources": [{"url": "https://...", "title": "..."}],
      "last_verified": "2026-12-12",
      "last_edited": "2026-12-12",
      "issues": []
    }
  },
  "backlog": [
    {"slug": "hardware/motor", "title": "电机控制（FOC）", "priority": 2, "why": "...", "sources": ["..."]}
  ],
  "rounds": [
    {"round": 1, "started_at": "...", "closed_at": "...", "tasks": 10, "deployed": true, "commit": "..."}
  ]
}
```

状态取值：`baseline`（未动）→ `queued` → `writing` → `gated` → `built` → `deployed` → `verified` / `expanded` / `created`。
`issues` 存门禁告警；`sources` 存本轮实际打开过的权威链接。

## 3. 一轮的七个阶段

### 阶段 0 · 选页（10 分钟）

```powershell
node _ops/pipeline.mjs status
node _ops/pipeline.mjs select --lane V --count 4
node _ops/pipeline.mjs select --lane E1 --count 3
node _ops/pipeline.mjs select --lane E2 --count 2
```

把结果写进 `_ops/rounds/round-NNN.json`。选页优先级：

1. 有 `TODO/占位` 的页；
2. 事实密度高、数字多、易过时的页（V）；
3. 篇幅明显不足且不是「分页目录」的页（E1，排除 `index.mdx` 与分页索引页）；
4. backlog 里 `priority` 最小的主题（E2）；
5. `Q-*`（站点导航与口径一致性，如板块首页的栏目入口与专题计数）不单独派出写作分支：把它的 `path` 一并写进 E2 分支的任务里（`lane` 仍标 `Q`），并由 E2 验收「板块首页对应栏目行 + 三处计数」。三条写作分支都不含 `docs/hardware/index.mdx`，Q 只登记不分配就必然每轮漏一次（第 9～14 轮已连续六次靠集中修复补）。

### 阶段 1 · 查权威资料（每页 ≥ 2 个来源）

- 只认：芯片数据手册/参考手册/Errata、厂商 App Note、语言/框架官方文档、标准原文（IEEE/RFC/ISO）、内核文档。
- 不认：博客园/CSDN/知乎/百度百科/内容农场。
- 每个要写进正文的具体数字，必须在 round 文件或台账里留下 URL；查不到就改写方法，不猜。
- 工具：`web_fetch` 打开原文；`node _ops/pipeline.mjs sources --round ...` 批量验链。

### 阶段 2 · 写作/修订

按 `_ops/WRITING_SPEC.md`。额外约束：

- 只改分配给你的文件；E2 的侧边栏由主控统一改，写作 agent 不碰 `sidebars.ts`。
- `Q-*` 任务若并入 E2：E2 除新页外，必须同时改板块首页（`docs/hardware/index.mdx`）的栏目标题计数与专题表行，并在交付说明里逐条对应；不要把它留给「Q 线」——工作流没有 Q 执行步骤。
- 保留原 `id`；标题可以改，但文件名不改（避免断链）。
- 站内链接必须先 glob 确认目标文件存在。
- 不在正文写「实测」除非真的跑过；写「预期输出」要说明判断依据。

### 阶段 3 · 门禁

```powershell
node _ops/pipeline.mjs gate --changed
node _ops/pipeline.mjs gate --round _ops/rounds/round-001.json --strict
node _ops/pipeline.mjs sources --round _ops/rounds/round-001.json
```

阻断项（errors）：frontmatter 缺失、`id` 与文件名不一致、H1 不是 1 个、代码围栏不配对、站内链接指向不存在的文件、新页缺 mermaid/表格/代码语言/参考资料、正文半角 `~`、TODO。
告警项（warnings）：description 过短/过长、标题跳级、代码块缺语言（存量页）、长页。

### 阶段 4 · 本地构建

```powershell
npm run build
```

构建失败不得发布；先修，再重跑门禁与构建。**不设重试次数上限**，但每次重试必须带新的修复，不允许原样空转。

### 阶段 5 · 发布服务器

```powershell
node _ops/pipeline.mjs publish --round _ops/rounds/round-001.json --message "第 N 轮：..."
```

`publish` 依次执行：门禁 → 构建 → `git add/commit/push` → `python _ops/deploy.py`（SFTP 上传、服务器构建、`publish.sh` 原子发布）→ 线上抽检 → 回写台账。
GitHub 推送成功、服务器发布失败时，台账记 `push_ok / deploy_failed`，下次只补发布，不重复提交。

### 阶段 6 · 回写台账与交接

```powershell
node _ops/pipeline.mjs record --round _ops/rounds/round-001.json --result _ops/rounds/round-001.result.json
```

更新每页的 status / lines / claims / fixes / sources，把本轮写进 `rounds`。然后更新 `HANDOVER.md` 的「下一轮待办」（只写 3～5 条）。

## 4. 命令速查

| 命令 | 作用 |
| --- | --- |
| `node _ops/pipeline.mjs status` | 台账概览：总数、各状态、backlog |
| `node _ops/pipeline.mjs seed` | 扫描 `docs/`，补齐新页，保留已有状态 |
| `node _ops/pipeline.mjs select --lane V\|E1\|E2 --count N` | 按启发式给出候选页（JSON） |
| `node _ops/pipeline.mjs gate --changed` | 只查本次改动的页（硬错误阻断） |
| `node _ops/pipeline.mjs gate --page docs/... --strict` | 单页严格门禁 |
| `node _ops/pipeline.mjs gate --round _ops/rounds/round-001.json --strict` | 本轮全部任务严格门禁 |
| `node _ops/pipeline.mjs sources --round ...` | 并发验证本轮引用 URL |
| `node _ops/pipeline.mjs build` | 本地构建（`npm run build`） |
| `node _ops/pipeline.mjs publish --round ... --message "..."` | 门禁+构建+推送+部署+抽检 |
| `node _ops/pipeline.mjs record --round ... --result ...` | 回写台账 |

## 5. 服务器与仓库

| 项 | 值 |
| --- | --- |
| 本地源码 | `D:\项目\study_wiki` |
| GitHub | `https://github.com/chq201019/study-wiki`（`main`） |
| 服务器 | `root@192.168.1.167`，源码 `/opt/study-wiki/app` |
| 线上 | `https://study.chennet.dpdns.org` |
| 部署脚本 | `_ops/deploy.py` + `_ops/sshlib.py`（密码不进仓库，见交接文档） |
| 构建产物 | 服务器 `/opt/study-wiki/www`，`publish.sh` 原子替换 |

## 6. 质量红线

1. 数字必须能指到「型号 + 文档 + 章节/表号」，或明确写「以数据手册为准」。
2. 不复制既有页面大段内容；需要背景就链过去。
3. 每页只有一个 H1；标题不跳级；MDX 里不写 `<!-- -->`。
4. 正文不出现半角 `~`（会被 MDX 当删除线），统一 `～`；代码块内不受限。
5. 站内链接必须真实存在；新增页必须同时进 `sidebars.ts`。
6. 构建失败一律不发布；线上永远保持上一个可用版本。

## 7. 每轮结束的检查清单

- [ ] `node _ops/pipeline.mjs gate --round ... --strict` 退出码 0
- [ ] `npm run build` 成功，页数 ≥ 上一轮
- [ ] `sources` 报告无 4xx/5xx（或已替换）
- [ ] GitHub `main` 已推送，`git status` 干净
- [ ] 服务器 `systemctl is-active nginx study-admin` 均 active
- [ ] 线上抽检：新页 200 且正文命中关键词；随机路径 404
- [ ] 台账 `rounds` 已追加，`HANDOVER.md` 待办已更新
