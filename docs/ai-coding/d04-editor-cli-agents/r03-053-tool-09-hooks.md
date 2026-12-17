---
title: "Roo Code hooks 与自定义命令实战：R03 配置、权限与验收"
description: "围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 传感器读写驱动 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Roo Code hooks 与自定义命令实战：R03 配置、权限与验收

面对「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置…」展开。 本页锚点：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制…；验收以 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 与「Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-new-053）。

## 本页事实速查（D04-new-053）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-new-053 |
| 主题焦点 | 围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 传感器读写驱动 任务 · 记录 D04-new-053 |
| 关键参数/锚点 | 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史…；记录 D04-new-053 · 记录 D04-new-053 |
| 寄存器/事实/环境 | 命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…；视角：R03 事实核验 · 记录 D04-new-053 |
| 主验证命令 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` · 记录 D04-new-053 |
| 验收指标 | Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-053） · 记录 D04-new-053 |
| 适用版本/核验日期 | 2026-12 当前版本；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-053 |

## 场景拆解与适用边界（D04-new-053）

tool-09-hooks 页面（D04-new-053）回答的核心问题是：如何把「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」变成可验收的工程动作。答案包括固定对象 Roo Code（VS Code 编码代理扩展 · Roo Code）、准备 Roo Code 文档 章节、记录命令与 diff，以及把 围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令… 纳入清单。

若要把本页 tool-09-hooks 迁移到新芯片、新 SDK 或新工具版本，先重跑 侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） 与关键边界样例，确认 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 与 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 的检查仍然有效，再更新来源日期与适用版本（记录 D04-new-053）。

记录 D04-new-053 的复核提示：把 Roo Code 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 tool-09-hooks。

## 关键要点与操作口径（D04-new-053）

1. **目标与边界。** 围绕「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」，本页把「围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 Roo Code 的VS Code 编码代理扩展选型、配置、权限与验收，不顺手改写无关模块。 在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上执行前先固定版本与基线：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-new-053）。 本页记录 D04-new-053 要求把「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 Roo Code 文档 的版本/章节/访问记录，以及 命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-new-053）。 把 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-053） 排除在主上下文之外，用文件路径和行号按需引用，保证「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的每次判断都能回溯到原始证据。 对于 D04-new-053，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-053）。
3. **事实与参数。** 关键事实以 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-new-053）。 涉及 Roo Code（VS Code 编码代理扩展 · Roo Code） 的运行环境与版本前提（2026-12 当前版本；视角 R03 事实核验）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-053）。 在 D04-new-053 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-053）。
4. **执行与步骤。** 落地「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」时先运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 记录当前状态，再按单变量原则修改；每次修改后用 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-053）。 在 D04-new-053 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-053）。
5. **验证与证据。** 对「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的验收要把 核对其官方来源并运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 或按工具说明干跑… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-053）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 对于 D04-new-053，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-053）。
6. **风险与反例。** 在「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」中最容易踩的坑是 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode……；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Roo Code 文档 对照版本，再运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 或人工复核（记录 D04-new-053）。 对于 D04-new-053，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-053）。
7. **权限、合规与成本。** 执行「围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 数据侧注意：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（记录 D04-new-053）。…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-053）。 在 D04-new-053 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-053）。
8. **复盘与迁移。** 复盘「围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 2026-12 当前版本；视角 R03 事实核验；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-new-053）。 本页记录 D04-new-053 要求把「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D04-new-053）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Roo Code · VS Code 编码代理扩展 · Roo Code · 记录 D04-new-053 |
| 定价档位与计费单位 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（记录 D04-new-053） |
| 许可与分发 | Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（记录 D04-new-053） |
| 数据留存/训练条款 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D04-new-053） |
| 上下文窗口与限制 | 上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（记录 D04-new-053） |
| 可用平台与模型 | VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider。（记录 D04-new-053） |
| CLI/配置命令实例 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（记录 D04-new-053） |
| 权限/沙箱能力 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。（记录 D04-new-053） |
| 补充事实与适用版本 | Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。 适用版本：2026-12 当前版本（记录 D04-new-053） |
| 官方来源与核验日期 | [Roo Code 文档](https://docs.roocode.com/)；[Roo Code 仓库](https://github.com/RooCodeInc/Roo-Code)；核验日期：2026-12-16（记录 D04-new-053） |

## 实战示例与命令（D04-new-053）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-053）
# 工具：Roo Code（VS Code 编码代理扩展 / Roo Code）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） | tee /tmp/r03_D04-new-053.log
# 4) 记录价格/许可/数据条款核对：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code…
# 官方来源：https://docs.roocode.com/
```

- 针对「Roo Code hooks 与自定义命令实战：R03 配置…」的落地顺序：先核对 Roo Code 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-053）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-053）。

## 核验维度与判定表（D04-new-053）

| 维度 | 「Roo Code hooks 与自定义命令实战…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Roo Code 处理 Roo Code（VS Code 编码代理扩展 · Roo Code） 的 hooks 与自定义命令 | 官方文档：Roo Code 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。 | settings/规则文件/审批记录 | 记录 D04-new-053 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。 | 隐私条款/DPA/脱敏清单 | 记录 D04-new-053 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 Roo Code hooks 与自定义命令实战…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 检查维度对照表（D04-new-053）

| 检查维度 | 「Roo Code hooks 与自定义命令实战：R03 配置…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-053） |
| 事实来源 | 是否标注 Roo Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-053） |
| 执行复现 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-053） |
| 风险样例 | 是否覆盖 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式… | 反例、日志或测试用例 | 记录 D04-new-053 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-053 |

## 反模式与修正（D04-new-053）

1. **误区（D04-new-053）：** 在「Roo Code hooks 与自定义命令实战：R03 配置…」中把「围绕 Roo Code 的hooks 与自定义命令（工具调用前后门禁…」当成口号，没有写成可执行验收标准（D04-new-053）；**纠正：** 改写为运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并通过 Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-053）：** 处理「Roo Code hooks 与自定义命令实战：R03 配置…」时忽略 默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-new-053）；**纠正：** 为 D04-new-053 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-053）：** 撰写「Roo Code hooks 与自定义命令实战：R03 配置…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-new-053）；**纠正：** 回到 D04-new-053 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-053）：** 推进「Roo Code hooks 与自定义命令实战：R03 配置…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-053）；**纠正：** 对 D04-new-053 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-053）：** 交付「Roo Code hooks 与自定义命令实战：R03 配置…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-053）；**纠正：** 为 D04-new-053 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D04-new-053）

- [ ] 已写明「Roo Code hooks 与自定义命令实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-053）
- [ ] 已核对 Roo Code 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-053）
- [ ] 已确认关键参数 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担… 与 Roo Code（VS Code 编码代理扩展 · Roo Code… 实际版本一致（D04-new-053）
- [ ] 已运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并保存输出、退出码或波形/日志证据（D04-new-053）
- [ ] 已为 默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-new-053）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-053）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-053）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-053）

## 相关页面与深化（D04-new-053）

- R03 配套深化页：[r03-deepen-053-tool-09-hooks-team-gate.md](r03-deepen-053-tool-09-hooks-team-gate.md)
- 同模块关联：[r03-031-tool-06-config.md](r03-031-tool-06-config.md)（记录 D04-new-053）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-053）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-053）

## 来源核验（D04-new-053）

以下来源用于「Roo Code hooks 与自定义命令实战：R03 配置…」口径核对（记录 D04-new-053），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-053）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-053）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-053）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-053）
