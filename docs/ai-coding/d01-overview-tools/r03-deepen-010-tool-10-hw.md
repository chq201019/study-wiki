---
title: "深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘"
description: "深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比、团队落地清单与可复现核验记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r03", "总览与工具选型", "深化", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d01-overview-tools/r03-010-tool-10-rules.md"
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘

围绕「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比、团队落地清单与可复现核验记录」。 本页锚点：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制…；验收以 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 与「Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D01-deepen-010）。

## 场景锚点与输入事实（D01-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D01-deepen-010 |
| 主题焦点 | 深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-010 |
| 关键参数/锚点 | 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史…；记录… · 记录 D01-deepen-010 |
| 寄存器/事实/环境 | 命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…；视角：嵌入式硬件任务适配 · 记录 D01-deepen-010 |
| 主验证命令 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` · 记录 D01-deepen-010 |
| 验收指标 | Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D01-deepen-010） · 记录 D01-deepen-010 |
| 适用版本/核验日期 | 2026-12 当前版本；视角 嵌入式硬件任务适配；核验日期：2026-12-16 · 记录 D01-deepen-010 |

## 场景拆解与适用边界（D01-deepen-010）

在标识 tool-10-hw-deepen 的 R03 记录中，我们围绕「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」给出一条可复跑路径：先固定 Roo Code（VS Code 编码代理扩展 · Roo Code） 的版本，再把 深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比、团队落地清单与可复现核验记录 拆成最小步骤，最后用证据表判断通过还是驳回。

从风险控制看，默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 是必须前置检查的项；同时要防止 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（记录 D01-deepen-010）。建议把这两项写成失败注入或反例，并在 侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） 的复验记录中附上原始输出与结论（记录 D01-deepen-010）。

对 tool-10-hw-deepen 的后续维护：关注 Roo Code 文档 的版本更新与条款变化，定期检查 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D01-deepen-010）。

## 关键结论（8 条）（D01-deepen-010）

1. **目标与边界。** 「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的目标不是堆叠术语，而是把「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上执行前先固定版本与基线：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D01-deepen-010）。 对于 D01-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-deepen-010）。
2. **输入与上下文。** 上下文从 Roo Code 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D01-deepen-010）。 长材料只保留与「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D01-deepen-010） 不进入主提示词。 围绕 D01-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-deepen-010）。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式… 与 命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D01-deepen-010）。 在本页场景下，先确认 2026-12 当前版本；视角 嵌入式硬件任务适配 与硬件/仓库实际版本一致，再引用 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。 本页记录 D01-deepen-010 要求把「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」时先运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 记录当前状态，再按单变量原则修改；每次修改后用 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-deepen-010）。 围绕 D01-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-deepen-010）。
5. **验证与证据。** 对「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的验收要把 核对其官方来源并运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 或按工具说明干跑… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D01-deepen-010）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D01-deepen-010）。 本页记录 D01-deepen-010 要求把「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 当成小问题跳过，结果在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D01-deepen-010）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比…」补一条回归用例。 在 D01-deepen-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
7. **权限、合规与成本。** 执行「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：预算口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D01-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-deepen-010）。
8. **复盘与迁移。** 将本页的 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D01-deepen-010） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。 本页结论只适用于已核验的 2026-12 当前版本；视角 嵌入式硬件任务适配；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D01-deepen-010）。 围绕 D01-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-deepen-010）。

## 工具事实核验表（D01-deepen-010）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Roo Code · VS Code 编码代理扩展 · Roo Code · 记录 D01-deepen-010 |
| 定价档位与计费单位 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（记录 D01-deepen-010） |
| 许可与分发 | Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（记录 D01-deepen-010） |
| 数据留存/训练条款 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D01-deepen-010） |
| 上下文窗口与限制 | 上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（记录 D01-deepen-010） |
| 可用平台与模型 | VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider。（记录 D01-deepen-010） |
| CLI/配置命令实例 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（记录 D01-deepen-010） |
| 权限/沙箱能力 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。（记录 D01-deepen-010） |
| 补充事实与适用版本 | Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。 适用版本：2026-12 当前版本（记录 D01-deepen-010） |
| 官方来源与核验日期 | [Roo Code 文档](https://docs.roocode.com/)；[Roo Code 仓库](https://github.com/RooCodeInc/Roo-Code)；核验日期：2026-12-16（记录 D01-deepen-010） |

## 实战示例与命令（D01-deepen-010）

```bash
# R03 D01 事实核验与门禁示例（记录 D01-deepen-010）
# 工具：Roo Code（VS Code 编码代理扩展 / Roo Code）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） | tee /tmp/r03_D01-deepen-010.log
# 4) 记录价格/许可/数据条款核对：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code…
# 官方来源：https://docs.roocode.com/
```

- 针对「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的落地顺序：先核对 Roo Code 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D01-deepen-010）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D01-deepen-010）。

## 核验维度与判定表（D01-deepen-010）

| 维度 | 「深化：Roo Code 嵌入式硬件任务适配——R03…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Roo Code 处理 Roo Code（VS Code 编码代理扩展 · Roo Code） 的 嵌入式硬件任务适配 | 官方文档：Roo Code 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。 | settings/规则文件/审批记录 | 记录 D01-deepen-010 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。 | 隐私条款/DPA/脱敏清单 | 记录 D01-deepen-010 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 深化：Roo Code 嵌入式硬件任务适配——R03…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 判定矩阵（D01-deepen-010）

| 检查维度 | 「深化：Roo Code 嵌入式硬件任务适配——R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-010） |
| 事实来源 | 是否标注 Roo Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-010） |
| 执行复现 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-010） |
| 风险样例 | 是否覆盖 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式… | 反例、日志或测试用例 | 记录 D01-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-010 |

## 反例与纠偏（D01-deepen-010）

1. **误区（D01-deepen-010）：** 在「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」中把「深化 Roo Code 的嵌入式硬件任务适配：补充失败案例、跨工具对比…」当成口号，没有写成可执行验收标准（D01-deepen-010）；**纠正：** 改写为运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并通过 Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-deepen-010）：** 处理「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」时忽略 默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D01-deepen-010）；**纠正：** 为 D01-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-010）：** 撰写「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D01-deepen-010）；**纠正：** 回到 D01-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D01-deepen-010）：** 推进「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-010）；**纠正：** 对 D01-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-010）：** 交付「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-010）；**纠正：** 为 D01-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D01-deepen-010）

- [ ] 已写明「深化：Roo Code 嵌入式硬件任务适配——R03 证据与反例复盘」的范围、禁止项与完成定义（D01-deepen-010）
- [ ] 已核对 Roo Code 文档 的版本/章节并记录核验日期 2026-12-16（D01-deepen-010）
- [ ] 已确认关键参数 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担… 与 Roo Code（VS Code 编码代理扩展 · Roo Code… 实际版本一致（D01-deepen-010）
- [ ] 已运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并保存输出、退出码或波形/日志证据（D01-deepen-010）
- [ ] 已为 默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D01-deepen-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-010）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D01-deepen-010）

## 相关页面（D01-deepen-010）

- R03 基础页：[r03-010-tool-10-rules.md](r03-010-tool-10-rules.md)
- 同模块关联：[r03-deepen-004-tool-04-sbom.md](r03-deepen-004-tool-04-sbom.md)（记录 D01-deepen-010）
- 跨模块阅读 D04：[r03-001-tool-01-config.md](../d04-editor-cli-agents/r03-001-tool-01-config.md)（记录 D01-deepen-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-deepen-010）

## 来源与核验日期（D01-deepen-010）

以下来源用于「深化：Roo Code 嵌入式硬件任务适配——R03…」口径核对（记录 D01-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）
