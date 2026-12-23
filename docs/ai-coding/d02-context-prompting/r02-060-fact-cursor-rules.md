---
title: "「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验"
description: "核验 Cursor Rules 在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Cursor Rules 文档 · https://docs.cursor.com/context/rules · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验

本页解决「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」中的一个具体环节——「核验 Cursor Rules 在提示工程与上下文管理中的计费、许可、数据条款、限制…」，所有建议都尽量落到命令、表格或检查项上。本页锚点：价格口径：规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约 20 美元/月、Business……；验收以 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 与「Cursor Rules 价格档位/计费单位、许可、数据条款…」为准（核验日期 2026-12-16）。

## 本页事实速查

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cursor Rules（Cursor 项目/用户/团队规则 · Cursor） · 记录 D02-new-060 |
| 主题焦点 | 核验 Cursor Rules 在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实 · 记录 D02-new-060 |
| 关键参数/锚点 | 价格口径：规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约 20 美元/月、Business…；限制：规则按作用域匹配（Always/Agent Requested/Manual…；页签 D02-new-060 · 记录 D02-new-060 |
| 寄存器/事实/环境 | 命令：新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）；@Rule 引用；设置 Rules 面板管理 Team/User Rules。；权限：规则是提示而非权限；实际写入与命令控制依赖 Agent 审批、allowlist/denylist…；视角（基础事实核验） · 记录 D02-new-060 |
| 主验证命令 | `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` · 记录 D02-new-060 |
| 验收指标 | Cursor Rules 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D02-new-060） · 记录 D02-new-060 |
| 适用版本/核验日期 | 2026-12 当前稳定版（基础事实核验）；核验日期：2026-12-16 · 记录 D02-new-060 |

## 关键要点与操作口径

1. **目标与边界。** 「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的目标不是堆更多技巧，而是让「核验 Cursor Rules 在提示工程与上下文管理中的计费、许可、数据条款…」变成可检查、可复现、可交付的流程，范围限定在 Cursor Rules 的 Cursor 项目/用户/团队规则…。本页的适用对象为 Cursor Rules（Cursor 项目/用户/团队规则 ·…，先对照 2026-12 当前稳定版（基础事实核验） 确认前提，再决定采用哪条命令或模板。若过程涉及规则是提示而非权限；实际写入与命令控制依赖 Agent… 或规则会被注入 Agent/Chat…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 为「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」收集证据时优先给路径、章节号与版本：Cursor Rules 文档为主来源，命令：新建 .cursor/rules/<name>.mdc… 作为核对字段。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D02-new… 应裁剪或摘要成带路径的索引；长材料只保留与「核验 Cursor Rules 在提示工程与上下文管理中的计费…」直接相关的片段。这些输入共同服务于 Cursor Rules（Cursor 项目/用户/团队规则…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 关键事实以价格口径：规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约 20 美元/月… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误。在本页场景下，先确认 2026-12 当前稳定版（基础事实核验） 与硬件/仓库实际版本一致，再引用价格口径：规则功能包含在 Cursor 订阅中（Hobby 免费… 的数字或条款。把「核验 Cursor Rules 在提示工程与上下文管理中的计…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」时先运行 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 记录当前状态，再按单变量原则修改；每次修改后用 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Cursor Rules 的 Cursor 项目…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验收证据必须覆盖 Cursor Rules 价格档位/计费单位、许可、数据条款、上下文限制、平台模型…：按官方来源核对 Cursor Rules 的定价/许可/数据条款并运行 `新建 .cursor…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据。复验时对照 Cursor Rules 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」中最容易踩的坑是规则是提示而非权限；实际写入与命令控制依赖 Agent 审批…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规则会被注入 Agent/Chat 上下文并可能发送给所… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：规则会被注入 Agent/Chat 上下文并可能发送给所选模型；不要把密钥、内部凭据或客户隐私写入规则…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据。成本口径同步记录：预算记录口径：规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令输出、权限配置片段与核验记… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-new-060）。跨工具或跨版本迁移前，把「核验 Cursor Rules 在提示工程与上下文管理中…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Cursor Rules 的 Cursor 项目…」时直接复用而不是重新摸索。

## 工具事实卡

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Cursor Rules · Cursor 项目/用户/团队规则 · Cursor · （D02-new-060） |
| 定价档位与计费单位 | 规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约 20 美元/月、Business/Enterprise 按席位），不单独收费；规则本身是仓库文本。（D02-new-060） |
| 许可与分发 | 规则文本由用户创作并随项目仓库许可；Cursor 客户端为专有软件。（D02-new-060） |
| 数据留存/训练条款 | 规则会被注入 Agent/Chat 上下文并可能发送给所选模型；不要把密钥、内部凭据或客户隐私写入规则，敏感路径用 .cursorignore 排除。（D02-new-060） |
| 上下文窗口与限制 | 规则按作用域匹配（Always/Agent Requested/Manual/文件 glob），多条规则会叠加并占用上下文；建议单条聚焦且控制总长度。（D02-new-060） |
| 可用平台与模型 | Cursor 编辑器（macOS/Linux/Windows）与 cursor-agent CLI；项目规则位于 .cursor/rules/*.mdc，另有 User Rules 与 Team Rules。（D02-new-060） |
| CLI/配置命令或快捷键实例 | `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）；@Rule 引用；设置 Rules 面板管理 Team/User Rules。`（D02-new-060） |
| 权限/沙箱能力 | 规则是提示而非权限；实际写入与命令控制依赖 Agent 审批、allowlist/denylist、.cursorignore 与受保护文件；企业可用 Team Rules 统一下发。（D02-new-060） |
| 补充事实与适用版本 | 推荐拆分：alwaysApply 只放仓库总约束，globs 规则按目录匹配，命令/验收清单用 Agent Requested；每次修改规则需做提示回归对比。适用版本：2026-12 当前稳定版（D02-new-060） |
| 官方来源 URL 与核验日期 | [Cursor Rules 文档](https://docs.cursor.com/context/rules)；[Cursor 文档](https://docs.cursor.com/)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-new-060） |

## 示例脚本与模板

```bash
# 工具事实卡核验脚本（D02 ；核验日期：2026-12-16）
# 对象：Cursor Rules（Cursor 项目/用户/团队规则 / Cursor）
# 适用版本：2026-12 当前稳定版
新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）；@Rule 引用；设置 Rules 面板管理 Team/User Rules。
# 权限/沙箱核对：规则是提示而非权限；实际写入与命令控制依赖 Agent 审批、allowlist/denylist、.cursorignore 与受保护文件；企业可用 Team Rules…
# 数据条款核对：规则会被注入 Agent/Chat 上下文并可能发送给所选模型；不要把密钥、内部凭据或客户隐私写入规则，敏感路径用 .cursorignore 排除。
# 官方来源：https://docs.cursor.com/context/rules ； https://docs.cursor.com/
# 记录：价格口径=规则功能包含在 Cursor 订阅中（Hobby 免费、Pro 约 20 美元/月、Business…；限制=规则按作用域匹配（Always/Agent Requested/Manual/文件 glob）…
```

- 以上命令/模板针对 Cursor Rules（Cursor 项目/用户/团队规则 ·…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-new-060）。
- 执行顺序建议（记录 D02-new-060）：先核对 Cursor Rules 文档的版本/章节，再运行 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-new-060）。

## 检查维度对照表

| 检查维度 | 「「Cursor Rules」提示工具事实卡：计费、规则…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Cursor Rules 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖规则是提示而非权限；实际写入与命令控制依赖… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反模式与修正

1. **误区：** 在「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」中把「核验 Cursor Rules 在提示工程与上下文管…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 并通过 Cursor Rules 价格档位/计费单位、许可、数据条款…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」时忽略规则是提示而非权限；实际写入与命令控制依赖… 的触发条件，只按顺利路径测试；**纠正：** 为「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」时引用未标版本的二手资料或模型自造参数，替代 Cursor Rules 文档；**纠正：** 回到「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 Cursor Rules（Cursor 项目/用户…）；**纠正：** 为「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单

- [ ] 已写明「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的范围、禁止项与完成定义
- [ ] 已核对「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」所用 Cursor Rules 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」关键参数价格口径：规则功能包含在 Cursor… 与 Cursor Rules（Cursor 项目/用户/团队规则 · Cursor） 实际版本一致
- [ ] 已运行「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的 `新建 .cursor/rules/<name>.mdc 并写 frontmatter（description、globs、alwaysApply）` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的规则是提示而非权限；实际写入与命令控制依赖… 准备失败注入或反例检查
- [ ] 已确认「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「Cursor Rules」提示工具事实卡：计费、规则、上下文与命令核验」与相关页面互链并在团队模板/记录中归档

## 相关页面与深化

- 同模块关联：[r02-015-task-brief-test-hil.md](r02-015-task-brief-test-hil.md)
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-new-060）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-060）

## 来源核验

以下来源用于「「Cursor Rules」提示工具事实卡：计费、规则…」口径核对（记录 D02-new-060），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Cursor Rules 文档：[https://docs.cursor.com/context/rules](https://docs.cursor.com/context/rules)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-060）
- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-060）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-060）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-060）

---

**上一篇**：[「Gemini context caching」提示工具事实卡：计费、规则、上下文与命令核验](./r02-059-fact-gemini-context-caching.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「GitHub Copilot custom instructions」提示工具事实卡：计费、规](./r02-061-fact-copilot-custom-instructions.md)
