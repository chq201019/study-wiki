---
title: "Gemini CLI 权限与沙箱实战：R03 配置、权限与验收"
description: "围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI DMA 传输与缓冲区生命周期 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI 权限与沙箱实战：R03 配置、权限与验收

「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」面向需要交付结果的读者：读完应能说清对象 Gemini CLI（终端编码代理 · Google）、关键参数与如何证明结果正确。 本页锚点：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制…；验收以 `gemini --version` 与「Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-new-014）。

## 对象、参数与验收锚点（D04-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D04-new-014 |
| 主题焦点 | 围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI DMA 传输与缓冲区生命周期 任务 · 记录 D04-new-014 |
| 关键参数/锚点 | 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token…；记录… · 记录 D04-new-014 |
| 寄存器/事实/环境 | 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；视角：R03 事实核验 · 记录 D04-new-014 |
| 主验证命令 | `gemini --version` · 记录 D04-new-014 |
| 验收指标 | Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-014） · 记录 D04-new-014 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-014 |

## 场景拆解与适用边界（D04-new-014）

在标识 tool-03-permission 的 R03 记录中，我们围绕「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」给出一条可复跑路径：先固定 Gemini CLI（终端编码代理 · Google） 的版本，再把 围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱… 拆成最小步骤，最后用证据表判断通过还是驳回。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D04-new-014）。对 Gemini CLI（终端编码代理 · Google） 而言，特别要检查 approval-mode 含 default/auto_edit/yolo/plan… 与 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D04-new-014）。

场景补充（tool-03-permission）：对象为 Gemini CLI（终端编码代理 · Google），当前核验的版本与日期是 2026-12 当前稳定版；视角 R03 事实核验。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 预算口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-new-014）。

## 方法要点（8 条）（D04-new-014）

1. **目标与边界。** 「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」的目标不是堆叠术语，而是把「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 Gemini CLI（终端编码代理 · Google），所有结论都要落到 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-new-014）。 对于 D04-new-014，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-014）。
2. **输入与上下文。** 输入先准备 Gemini CLI 文档 的版本/章节/访问记录，以及 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-new-014）。 长材料只保留与「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-014） 不进入主提示词。 本页记录 D04-new-014 要求把「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 与 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-new-014）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-new-014。 对于 D04-new-014，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-014）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」→ 运行 `gemini --version` → 归档证据；`gemini --version` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Gemini CLI 的终端编码代理选型、配置、权限与验收」的原始目标重新拆分（记录 D04-new-014）。 在 D04-new-014 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-014）。
5. **验证与证据。** 验证侧以 `gemini --version` 为主命令，记录 Gemini CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-014），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。 复验时对照 Gemini CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-014）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 在 D04-new-014 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-014）。
6. **风险与反例。** 在「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」中最容易踩的坑是 approval-mode 含 default/auto_edit/yolo/plan，默认询问……；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D04-new-014）。 在 D04-new-014 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-014）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-new-014）。 本页记录 D04-new-014 要求把「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-014） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。 跨工具或跨版本迁移前，把「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 在 D04-new-014 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-014）。

## 工具事实核验表（D04-new-014）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Gemini CLI · 终端编码代理 · Google · 记录 D04-new-014 |
| 定价档位与计费单位 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或 Vertex AI 计费。（记录 D04-new-014） |
| 许可与分发 | Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（记录 D04-new-014） |
| 数据留存/训练条款 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（记录 D04-new-014） |
| 上下文窗口与限制 | 上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（记录 D04-new-014） |
| 可用平台与模型 | macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（记录 D04-new-014） |
| CLI/配置命令实例 | `gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（记录 D04-new-014） |
| 权限/沙箱能力 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（记录 D04-new-014） |
| 补充事实与适用版本 | 支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。 适用版本：2026-12 当前稳定版（记录 D04-new-014） |
| 官方来源与核验日期 | [Gemini CLI 文档](https://google-gemini.github.io/gemini-cli/)；[Gemini API 定价](https://ai.google.dev/gemini-api/docs/pricing)；核验日期：2026-12-16（记录 D04-new-014） |

## 实战示例与命令（D04-new-014）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-014）
# 工具：Gemini CLI（终端编码代理 / Google）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
gemini --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与…
gemini --version | tee /tmp/r03_D04-new-014.log
# 4) 记录价格/许可/数据条款核对：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini…
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

- 针对「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」的落地顺序：先核对 Gemini CLI 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-014）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-014）。

## 核验维度与判定表（D04-new-014）

| 维度 | 「Gemini CLI 权限与沙箱实战：R03 配置…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Gemini CLI 处理 Gemini CLI（终端编码代理 · Google） 的 权限与沙箱 | 官方文档：Gemini CLI 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS… | settings/规则文件/审批记录 | 记录 D04-new-014 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认… | 隐私条款/DPA/脱敏清单 | 记录 D04-new-014 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 Gemini CLI 权限与沙箱实战：R03 配置…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 风险与证据矩阵（D04-new-014）

| 检查维度 | 「Gemini CLI 权限与沙箱实战：R03 配置…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-014） |
| 事实来源 | 是否标注 Gemini CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-014） |
| 执行复现 | `gemini --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-014） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D04-new-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-014 |

## 常见误区（D04-new-014）

1. **误区（D04-new-014）：** 在「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」中把「围绕 Gemini CLI 的权限与沙箱（审批档位、命令白名单…」当成口号，没有写成可执行验收标准（D04-new-014）；**纠正：** 改写为运行 `gemini --version` 并通过 Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-014）：** 处理「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」时忽略 approval-mode 含 default/auto_edit… 的触发条件，只按顺利路径测试（D04-new-014）；**纠正：** 为 D04-new-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-014）：** 撰写「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D04-new-014）；**纠正：** 回到 D04-new-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-014）：** 推进「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-014）；**纠正：** 对 D04-new-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-014）：** 交付「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-014）；**纠正：** 为 D04-new-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-014）

- [ ] 已写明「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-014）
- [ ] 已核对 Gemini CLI 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-014）
- [ ] 已确认关键参数 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D04-new-014）
- [ ] 已运行 `gemini --version` 并保存输出、退出码或波形/日志证据（D04-new-014）
- [ ] 已为 approval-mode 含 default/auto_edit… 准备失败注入或反例检查（D04-new-014）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-014）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-014）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-014）

## 关联阅读（D04-new-014）

- R03 配套深化页：[r03-deepen-014-tool-17-permission-conflict.md](r03-deepen-014-tool-17-permission-conflict.md)
- 同模块关联：[r03-003-tool-01-noninteractive.md](r03-003-tool-01-noninteractive.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-014）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-014）

## 资料来源（D04-new-014）

以下来源用于「Gemini CLI 权限与沙箱实战：R03 配置、权限与验收」口径核对（记录 D04-new-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
