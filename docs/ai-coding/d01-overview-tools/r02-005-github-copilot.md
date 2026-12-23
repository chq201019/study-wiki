---
title: "「GitHub Copilot」事实核验卡：从官方文档到可用命令"
description: "围绕 GitHub Copilot 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「GitHub Copilot」事实核验卡：从官方文档到可用命令

本页解决「「GitHub Copilot」事实核验卡：从官方文档到可用命令」中的一个具体环节——「围绕 GitHub Copilot 的定价、许可、数据条款、上下文限制、平台模型…」，所有建议都尽量落到命令、表格或检查项上。本页锚点：价格口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月…；验收以 `VS Code 中 Ctrl+Alt+I 打开 Chat` 与「GitHub Copilot 价格档位/计费单位、许可、数据条款…」为准（核验日期 2026-12-16）（记录 D01-new-005）。

## 本页事实速查

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub / Microsoft） · 记录 D01-new-005 |
| 主题焦点 | 围绕 GitHub Copilot 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验 · 记录 D01-new-005 |
| 关键参数/锚点 | 价格口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约…；限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断…；页签 D01-new-005 · 记录 D01-new-005 |
| 寄存器/事实/环境 | 命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于 GitHub 账户设置。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…；视角（基础事实核验） · 记录 D01-new-005 |
| 主验证命令 | `VS Code 中 Ctrl+Alt+I 打开 Chat` · 记录 D01-new-005 |
| 验收指标 | GitHub Copilot 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D01-new-005） · 记录 D01-new-005 |
| 适用版本/核验日期 | 2026-12 当前订阅与插件版本（基础事实核验）；核验日期：2026-12-16 · 记录 D01-new-005 |

## 关键要点与操作口径

1. **目标与边界。** 「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的目标不是堆更多技巧，而是让「围绕 GitHub Copilot 的定价、许可、数据条款、上下文限制、平台模型…」变成可检查、可复现、可交付的流程，范围限定在 GitHub Copilot 的 IDE 编码助手 / 订阅服务…。本页的适用对象为 GitHub Copilot（IDE 编码助手 / 订阅服务 ·…，先对照 2026-12 当前订阅与插件版本（基础事实核验） 确认前提，再决定采用哪条命令或模板（记录 D01-new-005）。若过程涉及企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 或代码片段与提示按 GitHub Copilot…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D01-new-005）。
2. **输入与上下文。** 为「「GitHub Copilot」事实核验卡：从官方文档到可用命令」收集证据时优先给路径、章节号与版本：GitHub Copilot 文档为主来源，命令：VS Code 中 Ctrl+Alt+I 打开 Chat… 作为核对字段。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D01-new… 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 GitHub Copilot 的定价、许可、数据条款…」直接相关的片段。这些输入共同服务于 GitHub Copilot（IDE 编码助手 / 订阅服务…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-new-005）。
3. **事实与参数。** 关键事实以价格口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D01-new-005）。在本页场景下，先确认 2026-12 当前订阅与插件版本（基础事实核验） 与硬件/仓库实际版本一致，再引用价格口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月… 的数字或条款（记录 D01-new-005）。把「围绕 GitHub Copilot 的定价、许可、数据条款…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「「GitHub Copilot」事实核验卡：从官方文档到可用命令」时先运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 记录当前状态，再按单变量原则修改；每次修改后用 `VS Code 中 Ctrl+Alt+I 打开 Chat` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「GitHub Copilot 的 IDE 编码助手…」的原始目标重新拆分，而不是继续扩大修改面（记录 D01-new-005）。
5. **验证与证据。** 验收证据必须覆盖 GitHub Copilot 价格档位/计费单位、许可、数据条款、上下文限制…：按官方来源核对 GitHub Copilot 的定价/许可/数据条款并运行 `VS Code 中…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D01-new-005）。复验时对照 GitHub Copilot 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D01-new-005）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「「GitHub Copilot」事实核验卡：从官方文档到可用命令」中最容易踩的坑是企业可关闭公开代码匹配建议、限制模型与 MCP 服务器…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把代码片段与提示按 GitHub Copilot… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D01-new-005）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「「GitHub Copilot」事实核验卡：从官方文档到可用命令」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D01-new-005）。成本口径同步记录：预算记录口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D01-new-005）。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令输出、权限配置片段与核验记… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D01-new-005）。跨工具或跨版本迁移前，把「围绕 GitHub Copilot 的定价、许可…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「GitHub Copilot 的 IDE 编码助手…」时直接复用而不是重新摸索（记录 D01-new-005）。

## 工具事实卡

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot · IDE 编码助手 / 订阅服务 · GitHub / Microsoft · （D01-new-005） |
| 定价档位与计费单位 | Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月，按付费周期与席位计。（D01-new-005） |
| 许可与分发 | 专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。（D01-new-005） |
| 数据留存/训练条款 | 代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。（D01-new-005） |
| 上下文窗口与限制 | 补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用。（D01-new-005） |
| 可用平台与模型 | VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google 等可选系列，以订阅档位开放列表为准。（D01-new-005） |
| CLI/配置命令或快捷键实例 | `VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于 GitHub 账户设置。`（D01-new-005） |
| 权限/沙箱能力 | 企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。（D01-new-005） |
| 补充事实与适用版本 | GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于 .github/copilot-instructions.md。适用版本：2026-12 当前订阅与插件版本（D01-new-005） |
| 官方来源 URL 与核验日期 | [GitHub Copilot 文档](https://docs.github.com/en/copilot)；[Copilot 定价](https://github.com/features/copilot/plans)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D01-new-005） |

## 示例脚本与模板

```bash
# 工具事实卡核验脚本（D01 ；核验日期：2026-12-16）
# 对象：GitHub Copilot（IDE 编码助手 / 订阅服务 / GitHub / Microsoft）
# 适用版本：2026-12 当前订阅与插件版本
VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于 GitHub 账户设置。
# 权限/沙箱核对：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。
# 数据条款核对：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。
# 官方来源：https://docs.github.com/en/copilot ； https://github.com/features/copilot/plans
# 记录：价格口径=Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月…；限制=补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持…
```

- 以上命令/模板针对 GitHub Copilot（IDE 编码助手 / 订阅服务 ·…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D01-new-005）。
- 执行顺序建议（记录 D01-new-005）：先核对 GitHub Copilot 文档的版本/章节，再运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D01-new-005）。

## 检查维度对照表

| 检查维度 | 「「GitHub Copilot」事实核验卡…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 GitHub Copilot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `VS Code 中 Ctrl+Alt+I 打开 Chat` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖企业可关闭公开代码匹配建议、限制模型与… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反模式与修正

1. **误区：** 在「「GitHub Copilot」事实核验卡：从官方文档到可用命令」中把「围绕 GitHub Copilot 的定价、许可…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 并通过 GitHub Copilot 价格档位/计费单位、许可、数据条款…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「GitHub Copilot」事实核验卡：从官方文档到可用命令」时忽略企业可关闭公开代码匹配建议、限制模型与 MCP… 的触发条件，只按顺利路径测试；**纠正：** 为「「GitHub Copilot」事实核验卡：从官方文档到可用命令」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「GitHub Copilot」事实核验卡：从官方文档到可用命令」时引用未标版本的二手资料或模型自造参数，替代 GitHub Copilot 文档；**纠正：** 回到「「GitHub Copilot」事实核验卡：从官方文档到可用命令」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「GitHub Copilot」事实核验卡：从官方文档到可用命令」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「GitHub Copilot」事实核验卡：从官方文档到可用命令」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「GitHub Copilot」事实核验卡：从官方文档到可用命令」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 GitHub Copilot（IDE 编码助手 /…）；**纠正：** 为「「GitHub Copilot」事实核验卡：从官方文档到可用命令」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单

- [ ] 已写明「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的范围、禁止项与完成定义
- [ ] 已核对「「GitHub Copilot」事实核验卡：从官方文档到可用命令」所用 GitHub Copilot 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「GitHub Copilot」事实核验卡：从官方文档到可用命令」关键参数价格口径：Free 档有限补全与聊天额度；Pro 约… 与 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub / Microsoft） 实际版本一致
- [ ] 已运行「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的 `VS Code 中 Ctrl+Alt+I 打开 Chat` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的企业可关闭公开代码匹配建议、限制模型与… 准备失败注入或反例检查
- [ ] 已确认「「GitHub Copilot」事实核验卡：从官方文档到可用命令」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「GitHub Copilot」事实核验卡：从官方文档到可用命令」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「GitHub Copilot」事实核验卡：从官方文档到可用命令」与相关页面互链并在团队模板/记录中归档

## 相关页面与深化

- 配套深化页：[r02-deepen-005-github-copilot-team-adoption.md](r02-deepen-005-github-copilot-team-adoption.md)
- 同模块关联：[r02-014-opencode.md](r02-014-opencode.md)（记录 D01-new-005）
- 跨模块阅读 D03：[r02-001-gpio-debounce-contract.md](../d03-spec-driven/r02-001-gpio-debounce-contract.md)（记录 D01-new-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-005）

## 来源核验

以下来源用于「「GitHub Copilot」事实核验卡…」口径核对（记录 D01-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）

---

**上一篇**：[选型核验：Gemini CLI 的价格、许可、上下文与平台能力](./r02-004-gemini-cli.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「GitHub Copilot CLI」深度事实卡：适用任务、限额与退出条件](./r02-006-github-copilot-cli.md)
