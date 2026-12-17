---
title: "opencode 权限与沙箱实战：R03 配置、权限与验收"
description: "围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI DMA 传输与缓冲区生命周期 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 权限与沙箱实战：R03 配置、权限与验收

「opencode 权限与沙箱实战：R03 配置、权限与验收」面向需要交付结果的读者：读完应能说清对象 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)）、关键参数与如何证明结果正确。 本页锚点：价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持…；验收以 `opencode` 与「opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-new-074）。

## 对象、参数与验收锚点（D04-new-074）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-new-074 |
| 主题焦点 | 围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI DMA 传输与缓冲区生命周期 任务 · 记录 D04-new-074 |
| 关键参数/锚点 | 价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置…；记录 D04-new-074 · 记录 D04-new-074 |
| 寄存器/事实/环境 | 命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；视角：R03 事实核验 · 记录 D04-new-074 |
| 主验证命令 | `opencode` · 记录 D04-new-074 |
| 验收指标 | opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-074） · 记录 D04-new-074 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-074 |

## 场景拆解与适用边界（D04-new-074）

以 tool-13-permission 为检索标识的这篇 R03 页面聚焦「opencode 权限与沙箱实战：R03 配置、权限与验收」。读者应先看对象 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 与验收命令 opencode，再按 围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱… 组织上下文，把每一步输出与官方文档章节一起归档。

本页 tool-13-permission 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱… 的寄存器、时序或电气参数必须回到 opencode 文档 核对并标注验证方式（记录 D04-new-074）。

场景补充（tool-13-permission）：对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)），当前核验的版本与日期是 2026-12 当前稳定版；视角 R03 事实核验。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 预算口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-new-074）。

## 方法要点（8 条）（D04-new-074）

1. **目标与边界。** 围绕「opencode 权限与沙箱实战：R03 配置、权限与验收」，本页把「围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 opencode 的终端编码代理 / 桌面端选型、配置、权限与验收，不顺手改写无关模块。 在 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 上执行前先固定版本与基线：价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-new-074）。 围绕 D04-new-074 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-074）。
2. **输入与上下文。** 为「opencode 权限与沙箱实战：R03 配置、权限与验收」收集证据时优先给路径、章节号与版本：opencode 文档 为主来源，命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash… 作为核对字段与反例来源。 把 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-074） 排除在主上下文之外，用文件路径和行号按需引用，保证「opencode 权限与沙箱实战：R03 配置、权限与验收」的每次判断都能回溯到原始证据。 围绕 D04-new-074 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-074）。
3. **事实与参数。** 参数侧先记录 价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断…；涉及寄存器或配置字段时按 命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-new-074）。 涉及 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的运行环境与版本前提（2026-12 当前稳定版；视角 R03 事实核验）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-074）。 在 D04-new-074 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-074）。
4. **执行与步骤。** 落地「opencode 权限与沙箱实战：R03 配置、权限与验收」时先运行 `opencode` 记录当前状态，再按单变量原则修改；每次修改后用 `opencode` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「opencode 权限与沙箱实战：R03 配置、权限与验收」的结果。 本页记录 D04-new-074 要求把「opencode 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `opencode` 为主命令，记录 opencode 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-074），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。 复验时对照 opencode 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-074）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 围绕 D04-new-074 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-074）。
6. **风险与反例。** 在「opencode 权限与沙箱实战：R03 配置、权限与验收」中最容易踩的坑是 permission 可按 edit/bash/webfetch 设 ask/allow/deny……；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 opencode 文档 对照版本，再运行 `opencode` 或人工复核（记录 D04-new-074）。 在 D04-new-074 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-074）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「opencode 权限与沙箱实战：R03 配置、权限与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（记录 D04-new-074）。…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-074）。 在 D04-new-074 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-074）。
8. **复盘与迁移。** 复盘「围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `opencode` 与关键样例，对比 opencode 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-074） 是否退化，再决定是否迁移并更新来源日期。 本页记录 D04-new-074 要求把「opencode 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D04-new-074）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | opencode · 终端编码代理 / 桌面端 · opencode (SST 社区项目) · 记录 D04-new-074 |
| 定价档位与计费单位 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。（记录 D04-new-074） |
| 许可与分发 | 开源项目（许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状））。（记录 D04-new-074） |
| 数据留存/训练条款 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D04-new-074） |
| 上下文窗口与限制 | 支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（记录 D04-new-074） |
| 可用平台与模型 | macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持 多家 provider（数量随版本变化，以官方文档为准）与本地模型。（记录 D04-new-074） |
| CLI/配置命令实例 | `opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider、permission 与 agent。`（记录 D04-new-074） |
| 权限/沙箱能力 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（记录 D04-new-074） |
| 补充事实与适用版本 | opencode.json 支持 $schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。 适用版本：2026-12 当前稳定版（记录 D04-new-074） |
| 官方来源与核验日期 | [opencode 文档](https://opencode.ai/docs/)；[opencode 仓库](https://github.com/sst/opencode)；核验日期：2026-12-16（记录 D04-new-074） |

## 实战示例与命令（D04-new-074）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-074）
# 工具：opencode（终端编码代理 / 桌面端 / opencode (SST 社区项目)）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
opencode
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。
opencode | tee /tmp/r03_D04-new-074.log
# 4) 记录价格/许可/数据条款核对：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按…
# 官方来源：https://opencode.ai/docs/
```

- 针对「opencode 权限与沙箱实战：R03 配置、权限与验收」的落地顺序：先核对 opencode 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-074）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-074）。

## 核验维度与判定表（D04-new-074）

| 维度 | 「opencode 权限与沙箱实战：R03 配置…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 opencode 处理 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的 权限与沙箱 | 官方文档：opencode 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切… | settings/规则文件/审批记录 | 记录 D04-new-074 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。 | 隐私条款/DPA/脱敏清单 | 记录 D04-new-074 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 opencode 权限与沙箱实战：R03 配置…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 风险与证据矩阵（D04-new-074）

| 检查维度 | 「opencode 权限与沙箱实战：R03 配置、权限与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-074） |
| 事实来源 | 是否标注 opencode 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-074） |
| 执行复现 | `opencode` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-074） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-new-074 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-074 |

## 常见误区（D04-new-074）

1. **误区（D04-new-074）：** 在「opencode 权限与沙箱实战：R03 配置、权限与验收」中把「围绕 opencode 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）…」当成口号，没有写成可执行验收标准（D04-new-074）；**纠正：** 改写为运行 `opencode` 并通过 opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-074）：** 处理「opencode 权限与沙箱实战：R03 配置、权限与验收」时忽略 permission 可按 edit/bash/webfetch 设… 的触发条件，只按顺利路径测试（D04-new-074）；**纠正：** 为 D04-new-074 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-074）：** 撰写「opencode 权限与沙箱实战：R03 配置、权限与验收」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-new-074）；**纠正：** 回到 D04-new-074 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-074）：** 推进「opencode 权限与沙箱实战：R03 配置、权限与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-074）；**纠正：** 对 D04-new-074 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-074）：** 交付「opencode 权限与沙箱实战：R03 配置、权限与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-074）；**纠正：** 为 D04-new-074 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-074）

- [ ] 已写明「opencode 权限与沙箱实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-074）
- [ ] 已核对 opencode 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-074）
- [ ] 已确认关键参数 价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选… 与 opencode（终端编码代理 / 桌面端 · opencode… 实际版本一致（D04-new-074）
- [ ] 已运行 `opencode` 并保存输出、退出码或波形/日志证据（D04-new-074）
- [ ] 已为 permission 可按 edit/bash/webfetch 设… 准备失败注入或反例检查（D04-new-074）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-074）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-074）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-074）

## 关联阅读（D04-new-074）

- R03 配套深化页：[r03-deepen-074-tool-17-permission-noninteractive-fail.md](r03-deepen-074-tool-17-permission-noninteractive-fail.md)
- 同模块关联：[r03-005-tool-01-hooks.md](r03-005-tool-01-hooks.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-074）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-074）

## 资料来源（D04-new-074）

以下来源用于「opencode 权限与沙箱实战：R03 配置、权限与验收」口径核对（记录 D04-new-074），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-074）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-074）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-074）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-074）

> **第 2 层 R04 易变信息复查修订（2026-12-16）**：复核页面 `d04-editor-cli-agents/r03-074-tool-13-permission.md` 时发现原表述（旧仓库 MIT 许可声明与旧 provider 数量口径）与当前官方来源/版本口径不一致，已改为「许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状）; 开源项目（许可证以官方仓库为准」。修订依据：官方仓库 LICENSE、opencode 文档与工具事实卡（核验日期 2026-12-16）；本页 URL、标题与其余正文保持不变。
