---
title: "「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验"
description: "核验 GitHub Copilot Chat 上下文命令在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot Chat 速查 · https://docs.github.com/en/copilot/reference/cheat-sheet · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 自定义指令文档 · https://docs.github.com/en/copilot/how-tos/configure-custom-instructions · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验

本页从工程落地角度处理「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」，重点不是增加术语，而是把「核验 GitHub Copilot Chat 上下文命令在提示工程与上下文管理中的计费…」变成可验证的动作、参数与证据。本页锚点：价格口径：随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度，按订阅档与官网说明计。；限制…；验收以 `Chat 输入 @workspace 问架构` 与「GitHub Copilot Chat 上下文命令价格档位…」为准（核验日期 2026-12-16）。

## 本页锚点与事实参数

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot Chat 上下文命令（Copilot Chat 的 @/# 引用与斜杠命令 · GitHub） · 记录 D02-new-062 |
| 主题焦点 | 核验 GitHub Copilot Chat 上下文命令在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实 · 记录 D02-new-062 |
| 关键参数/锚点 | 价格口径：随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度，按订阅档与官网说明计。；限制：上下文由显式 #file/#selection、@workspace…；页签 D02-new-062 · 记录 D02-new-062 |
| 寄存器/事实/环境 | 命令：Chat 输入 @workspace 问架构；#file:path 指定文件；/explain、/fix、/tests、/new 调用内置命令；/clear 清空会话上下文（按当前版本）。；权限：Chat 的代理模式可提议文件编辑与终端命令，需用户确认或按设置允许；组织策略可限制代理/MCP…；视角（基础事实核验） · 记录 D02-new-062 |
| 主验证命令 | `Chat 输入 @workspace 问架构` · 记录 D02-new-062 |
| 验收指标 | GitHub Copilot Chat 上下文命令价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D02-new-062） · 记录 D02-new-062 |
| 适用版本/核验日期 | 2026-12 当前文档版本（基础事实核验）；核验日期：2026-12-16 · 记录 D02-new-062 |

## 核心要点

1. **目标与边界。** 处理「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」时先把「核验 GitHub Copilot Chat 上下文命令…」的完成定义写清：GitHub Copilot Chat 上下文命令价格档位/计费单位、许可…；范围之外的优化另开任务。在 GitHub Copilot Chat 上下文命令（Copilot… 上执行前先固定版本与基线：价格口径：随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度…，并在任务卡写明退出条件与回滚方式。若过程涉及 Chat 的代理模式可提议文件编辑与终端命令… 或引用文件、仓库与 GitHub 搜索内容会进入请求上…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-new-062）。
2. **输入与上下文。** 输入先准备 Copilot Chat 速查的版本/章节或访问记录，以及命令：Chat 输入 @workspace 问架构；#file:path 指定文件；… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D02-new… 应裁剪或摘要成带路径的索引；长材料只保留与「核验 GitHub Copilot Chat 上下文命令…」直接相关的片段。这些输入共同服务于 GitHub Copilot Chat…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-new-062）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度，按订阅档与官网说明计。… 与命令：Chat 输入 @workspace 问架构；#file:path…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前文档版本（基础事实核验） 与复查日期，不把某一时点信息当永久结论。把「核验 GitHub Copilot Chat 上下文命令…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `Chat 输入 @workspace 问架构` 建立基线，再完成「核验 GitHub Copilot Chat 上下文命令…」的最小改动，每一步运行 `Chat 输入 @workspace 问架构` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「GitHub Copilot Chat 上下文命令…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-new-062）。
5. **验证与证据。** 对「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的验收要把按官方来源核对 GitHub Copilot Chat 上下文命令的定价/许可… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。复验时对照 GitHub Copilot Chat 上下文命令事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-new-062）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 Chat 的代理模式可提议文件编辑与终端命令，需用户确认或按设置允许… 与引用文件、仓库与 GitHub 搜索内容会进入请求上下文…：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「核验 GitHub Copilot Chat 上下文命令…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「核验 GitHub Copilot Chat…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：引用文件、仓库与 GitHub 搜索内容会进入请求上下文；组织内容排除可阻止特定文件/仓库被索引…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-new-062）。成本口径同步记录：预算记录口径：随 Copilot 订阅提供；不同模型与代理模式消耗请求…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-new-062）。
8. **复盘与迁移。** 复盘「核验 GitHub Copilot Chat 上下文命令…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `Chat 输入 @workspace 问架构` 与关键样例，对比 GitHub Copilot Chat 上下文命令… 是否退化，再决定是否迁移并更新来源日期。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「GitHub Copilot Chat 上下文命令…」时直接复用而不是重新摸索（记录 D02-new-062）。

## 工具事实卡（核验）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot Chat 上下文命令 · Copilot Chat 的 @/# 引用与斜杠命令 · GitHub · （D02-new-062） |
| 定价档位与计费单位 | 随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度，按订阅档与官网说明计。（D02-new-062） |
| 许可与分发 | 专有服务（GitHub 条款）。（D02-new-062） |
| 数据留存/训练条款 | 引用文件、仓库与 GitHub 搜索内容会进入请求上下文；组织内容排除可阻止特定文件/仓库被索引，敏感仓库需启用策略。（D02-new-062） |
| 上下文窗口与限制 | 上下文由显式 #file/#selection、@workspace 索引与当前编辑器决定；大仓库检索返回片段，超出模型窗口会截断，需缩小引用范围。（D02-new-062） |
| 可用平台与模型 | VS Code、JetBrains、Visual Studio、GitHub.com Chat；支持 @workspace、@github、@terminal、#file、#selection、#problems 等参与者/变量。（D02-new-062） |
| CLI/配置命令或快捷键实例 | `Chat 输入 @workspace 问架构；#file:path 指定文件；/explain、/fix、/tests、/new 调用内置命令；/clear 清空会话上下文（按当前版本）。`（D02-new-062） |
| 权限/沙箱能力 | Chat 的代理模式可提议文件编辑与终端命令，需用户确认或按设置允许；组织策略可限制代理/MCP 与内容排除，@workspace 索引受仓库权限继承。（D02-new-062） |
| 补充事实与适用版本 | 把上下文引用写到最小：修一个函数用 #selection/#file，不要 @workspace 全仓；/fix 前先给失败日志与期望输出，减少工具往返。适用版本：2026-12 当前文档版本（D02-new-062） |
| 官方来源 URL 与核验日期 | [Copilot Chat 速查](https://docs.github.com/en/copilot/reference/cheat-sheet)；[Copilot 自定义指令文档](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-new-062） |

## 实战模板与可执行示例

```bash
# 工具事实卡核验脚本（D02 ；核验日期：2026-12-16）
# 对象：GitHub Copilot Chat 上下文命令（Copilot Chat 的 @/# 引用与斜杠命令 / GitHub）
# 适用版本：2026-12 当前文档版本
Chat 输入 @workspace 问架构；#file:path 指定文件；/explain、/fix、/tests、/new 调用内置命令；/clear 清空会话上下文（按当前版本）。
# 权限/沙箱核对：Chat 的代理模式可提议文件编辑与终端命令，需用户确认或按设置允许；组织策略可限制代理/MCP 与内容排除，@workspace 索引受仓库权限继承。
# 数据条款核对：引用文件、仓库与 GitHub 搜索内容会进入请求上下文；组织内容排除可阻止特定文件/仓库被索引，敏感仓库需启用策略。
# 官方来源：https://docs.github.com/en/copilot/reference/cheat-sheet ； https://docs.github.com/en/copilot/how-tos/configure-custom-instructions
# 记录：价格口径=随 Copilot 订阅提供；不同模型与代理模式消耗请求/额度，按订阅档与官网说明计。；限制=上下文由显式 #file/#selection、@workspace 索引与当前编辑器决定…
```

- 以上命令/模板针对 GitHub Copilot Chat 上下文命令（Copilot…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-new-062）。
- 执行顺序建议（记录 D02-new-062）：先核对 Copilot Chat 速查的版本/章节，再运行 `Chat 输入 @workspace 问架构` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-new-062）。

## 对照表与判定矩阵

| 检查维度 | 「「GitHub Copilot Chat…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Copilot Chat 速查版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `Chat 输入 @workspace 问架构` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 Chat 的代理模式可提议文件编辑与终端命令… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区与纠正

1. **误区：** 在「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」中把「核验 GitHub Copilot Chat…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `Chat 输入 @workspace 问架构` 并通过 GitHub Copilot Chat 上下文命令价格档位…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」时忽略 Chat 的代理模式可提议文件编辑与终端命令… 的触发条件，只按顺利路径测试；**纠正：** 为「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」时引用未标版本的二手资料或模型自造参数，替代 Copilot Chat 速查；**纠正：** 回到「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 GitHub Copilot Chat…）；**纠正：** 为「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单

- [ ] 已写明「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的范围、禁止项与完成定义
- [ ] 已核对「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」所用 Copilot Chat 速查的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」关键参数价格口径：随 Copilot 订阅提供… 与 GitHub Copilot Chat 上下文命令（Copilot Chat 的 @/# 引用与斜杠命令 · GitHub） 实际版本一致
- [ ] 已运行「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的 `Chat 输入 @workspace 问架构` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的 Chat 的代理模式可提议文件编辑与终端命令… 准备失败注入或反例检查
- [ ] 已确认「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「GitHub Copilot Chat 上下文命令」提示工具事实卡：计费、规则、上下文与命令核验」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 同模块关联：[r02-021-context-budget.md](r02-021-context-budget.md)（记录 D02-new-062）
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-new-062）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-062）

## 资料来源与核验

以下来源用于「「GitHub Copilot Chat…」口径核对（记录 D02-new-062），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot Chat 速查：[https://docs.github.com/en/copilot/reference/cheat-sheet](https://docs.github.com/en/copilot/reference/cheat-sheet)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- Copilot 自定义指令文档：[https://docs.github.com/en/copilot/how-tos/configure-custom-instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）

---

**上一篇**：[「GitHub Copilot custom instructions」提示工具事实卡：计费、规](./r02-061-fact-copilot-custom-instructions.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「Cline Rules & Workflows」提示工具事实卡：计费、规则、上下文与命令核验](./r02-063-fact-cline-rules-workflows.md)
