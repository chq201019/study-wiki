---
title: "「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验"
description: "核验 Continue Rules & Config 在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Continue 自定义规则 · https://docs.continue.dev/customize/rules · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 配置参考 · https://docs.continue.dev/reference · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验

把「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：开源免费（Apache-2.0）；Rules 配置免费；模型费用由 provider 计…；验收以 `新建 .continue/rules/*.md` 与「Continue Rules & Config 价格档位/计费单位…」为准（核验日期 2026-12-16）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue Rules & Config（Continue 的 rules/config.yaml · Continue） · 记录 D02-new-065 |
| 主题焦点 | 核验 Continue Rules & Config 在提示工程与上下文管理中的计费、许可、数据条款、限制、平台、命令与权限事实 · 记录 D02-new-065 |
| 关键参数/锚点 | 价格口径：开源免费（Apache-2.0）；Rules 配置免费；模型费用由 provider 计；Continue…；限制：Rules 支持 always/agent/manual 等策略并占用上下文…；页签 D02-new-065 · 记录 D02-new-065 |
| 寄存器/事实/环境 | 命令：新建 .continue/rules/*.md；run 调用手动规则；配置用 YAML 语法（continue 命令可打开配置/CLI）；支持 @docs 索引与 MCP 配置。；权限：Rules 是提示；工具调用与编辑提案需用户接受，允许/拒绝与 MCP 策略在 config…；视角（基础事实核验） · 记录 D02-new-065 |
| 主验证命令 | `新建 .continue/rules/*.md` · 记录 D02-new-065 |
| 验收指标 | Continue Rules & Config 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D02-new-065） · 记录 D02-new-065 |
| 适用版本/核验日期 | 2026-12 当前版本（基础事实核验）；核验日期：2026-12-16 · 记录 D02-new-065 |

## 方法要点（8 条）

1. **目标与边界。** 处理「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」时先把「核验 Continue Rules & Config…」的完成定义写清：Continue Rules & Config 价格档位/计费单位、许可…；范围之外的优化另开任务。在 Continue Rules & Config（Continue 的… 上执行前先固定版本与基线：价格口径：开源免费（Apache-2.0）；Rules 配置免费；模型费用由…，并在任务卡写明退出条件与回滚方式。若过程涉及 Rules 是提示；工具调用与编辑提案需用户接受，允许… 或 config.yaml 与 rules…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 Continue 自定义规则的版本/章节或访问记录，以及命令：新建 .continue/rules/*.md；run 调用手动规则；配置用… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D02-new… 应裁剪或摘要成带路径的索引；长材料只保留与「核验 Continue Rules & Config…」直接相关的片段。这些输入共同服务于 Continue Rules & Config（Contin…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源免费（Apache-2.0）；Rules 配置免费；模型费用由 provider… 与命令：新建 .continue/rules/*.md；run…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前版本（基础事实核验） 与复查日期，不把某一时点信息当永久结论（记录 D02-new-065）。把「核验 Continue Rules & Config…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `新建 .continue/rules/*.md` 建立基线，再完成「核验 Continue Rules & Config…」的最小改动，每一步运行 `新建 .continue/rules/*.md` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Continue Rules & Config 的…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的验收要把按官方来源核对 Continue Rules & Config 的定价/许可/数据条款并运行… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。复验时对照 Continue Rules & Config 事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 Rules 是提示；工具调用与编辑提案需用户接受，允许/拒绝与… 与 config.yaml 与 rules 本地可含自定义…：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「核验 Continue Rules & Config…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「核验 Continue Rules & Config…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：config.yaml 与 rules 本地可含自定义 endpoint 与密钥引用，切勿提交明文…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据。成本口径同步记录：预算记录口径：开源免费（Apache-2.0）；Rules 配置免费…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。
8. **复盘与迁移。** 复盘「核验 Continue Rules & Config…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `新建 .continue/rules/*.md` 与关键样例，对比 Continue Rules & Config 事实卡九项字段齐全… 是否退化，再决定是否迁移并更新来源日期。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Continue Rules & Config 的…」时直接复用而不是重新摸索。

## 工具事实与官方来源

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Continue Rules & Config · Continue 的 rules/config.yaml · Continue · （D02-new-065） |
| 定价档位与计费单位 | 开源免费（Apache-2.0）；Rules 配置免费；模型费用由 provider 计；Continue Hub 团队功能可选付费。（D02-new-065） |
| 许可与分发 | Apache-2.0 开源（continuedev/continue 仓库为准）。（D02-new-065） |
| 数据留存/训练条款 | config.yaml 与 rules 本地可含自定义 endpoint 与密钥引用，切勿提交明文 key；请求发往所选 provider，需核对其数据条款。（D02-new-065） |
| 上下文窗口与限制 | Rules 支持 always/agent/manual 等策略并占用上下文；config.yaml 定义模型角色（chat/edit/apply/embed/rerank）与上下文 provider。（D02-new-065） |
| 可用平台与模型 | VS Code、JetBrains 与 CLI；配置存于 ~/.continue/config.yaml 或项目 .continue/rules/、.continue/config.yaml。（D02-new-065） |
| CLI/配置命令或快捷键实例 | `新建 .continue/rules/*.md；run 调用手动规则；配置用 YAML 语法（continue 命令可打开配置/CLI）；支持 @docs 索引与 MCP 配置。`（D02-new-065） |
| 权限/沙箱能力 | Rules 是提示；工具调用与编辑提案需用户接受，允许/拒绝与 MCP 策略在 config/客户端设置控制；不要用 rules 替代权限配置。（D02-new-065） |
| 补充事实与适用版本 | config.yaml 可把不同任务路由到不同模型（如 apply 用轻量模型、chat 用强模型）；rules 按 always/agent/manual 拆分，降低常驻 token。适用版本：2026-12 当前版本（D02-new-065） |
| 官方来源 URL 与核验日期 | [Continue 自定义规则](https://docs.continue.dev/customize/rules)；[Continue 配置参考](https://docs.continue.dev/reference)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-new-065） |

## 落地模板

```bash
# 工具事实卡核验脚本（D02 ；核验日期：2026-12-16）
# 对象：Continue Rules & Config（Continue 的 rules/config.yaml / Continue）
# 适用版本：2026-12 当前版本
新建 .continue/rules/*.md；run 调用手动规则；配置用 YAML 语法（continue 命令可打开配置/CLI）；支持 @docs 索引与 MCP 配置。
# 权限/沙箱核对：Rules 是提示；工具调用与编辑提案需用户接受，允许/拒绝与 MCP 策略在 config/客户端设置控制；不要用 rules 替代权限配置。
# 数据条款核对：config.yaml 与 rules 本地可含自定义 endpoint 与密钥引用，切勿提交明文 key；请求发往所选 provider，需核对其数据条款。
# 官方来源：https://docs.continue.dev/customize/rules ； https://docs.continue.dev/reference
# 记录：价格口径=开源免费（Apache-2.0）；Rules 配置免费；模型费用由 provider 计…；限制=Rules 支持 always/agent/manual 等策略并占用上下文；config.yaml…
```

- 以上命令/模板针对 Continue Rules & Config（Continue 的…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-new-065）。
- 执行顺序建议（记录 D02-new-065）：先核对 Continue 自定义规则的版本/章节，再运行 `新建 .continue/rules/*.md` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-new-065）。

## 风险与证据矩阵

| 检查维度 | 「「Continue Rules & Config」提示工具事…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Continue 自定义规则版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `新建 .continue/rules/*.md` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 Rules 是提示；工具调用与编辑提案需用户… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」中把「核验 Continue Rules & Config…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `新建 .continue/rules/*.md` 并通过 Continue Rules & Config 价格档位/计费单位…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」时忽略 Rules 是提示；工具调用与编辑提案需用户接受… 的触发条件，只按顺利路径测试；**纠正：** 为「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」时引用未标版本的二手资料或模型自造参数，替代 Continue 自定义规则；**纠正：** 回到「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 Continue Rules & Config（Co…）；**纠正：** 为「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的范围、禁止项与完成定义
- [ ] 已核对「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」所用 Continue 自定义规则的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」关键参数价格口径：开源免费（Apache-2.0）… 与 Continue Rules & Config（Continue 的 rules/config.yaml · Continue） 实际版本一致
- [ ] 已运行「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的 `新建 .continue/rules/*.md` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的 Rules 是提示；工具调用与编辑提案需用户… 准备失败注入或反例检查
- [ ] 已确认「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「Continue Rules & Config」提示工具事实卡：计费、规则、上下文与命令核验」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 同模块关联：[r02-030-format-diff.md](r02-030-format-diff.md)（记录 D02-new-065）
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-new-065）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-065）

## 资料来源

以下来源用于「「Continue Rules & Config」提示工具事…」口径核对（记录 D02-new-065），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 自定义规则：[https://docs.continue.dev/customize/rules](https://docs.continue.dev/customize/rules)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-065）
- Continue 配置参考：[https://docs.continue.dev/reference](https://docs.continue.dev/reference)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-065）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-065）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-065）

---

**上一篇**：[「Roo Code Custom Modes & Rules」提示工具事实卡：计费、规则、上下文](./r02-064-fact-roo-custom-modes.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式任务书五件套：环境、目标、约束、验收与交付物——反例对照与修复](./r02-deepen-001-task-brief-embedded-counterexample.md)
