---
title: "深化：Roo Code 团队落地与选型——替代工具迁移"
description: "替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code 的团队落地与选型，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-054-tool-09-rollout.md"
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Roo Code 团队落地与选型——替代工具迁移

把「深化：Roo Code 团队落地与选型——替代工具迁移」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制…；验收以 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 与「Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-054）。

## 本页锚点与事实参数（D04-deepen-054）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-deepen-054 |
| 主题焦点 | 替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code 的团队落地与选型，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-054 |
| 关键参数/锚点 | 价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史…；记录… · 记录 D04-deepen-054 |
| 寄存器/事实/环境 | 命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…；视角：替代工具迁移 · 记录 D04-deepen-054 |
| 主验证命令 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` · 记录 D04-deepen-054 |
| 验收指标 | Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-054） · 记录 D04-deepen-054 |
| 适用版本/核验日期 | 2026-12 当前版本；视角替代工具迁移；核验日期：2026-12-16 · 记录 D04-deepen-054 |

## 场景拆解与适用边界（D04-deepen-054）

在标识 tool-09-rollout-migrate 的记录中，我们围绕「深化：Roo Code 团队落地与选型——替代工具迁移」给出一条可复跑路径：先固定 Roo Code（VS Code 编码代理扩展 · Roo Code） 的版本，再把替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code 的团队落地与选型… 拆成最小步骤，最后用证据表判断通过还是驳回。

从风险控制看，默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 是必须前置检查的项；同时要防止请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（记录 D04-deepen-054）。建议把这两项写成失败注入或反例，并在侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） 的复验记录中附上原始输出与结论（记录 D04-deepen-054）。

对 tool-09-rollout-migrate 的后续维护：关注 Roo Code 文档的版本更新与条款变化，定期检查默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-054）。

## 核心要点（D04-deepen-054）

1. **目标与边界。** 处理「深化：Roo Code 团队落地与选型——替代工具迁移」时先把「替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code…」的完成定义写清：Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上执行前先固定版本与基线：价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-deepen-054）。围绕 D04-deepen-054 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-054）。
2. **输入与上下文。** 为「深化：Roo Code 团队落地与选型——替代工具迁移」收集证据时优先给路径、章节号与版本：Roo Code 文档为主来源，命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置… 作为核对字段与反例来源。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-054） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：Roo Code 团队落地与选型——替代工具迁移」的每次判断都能回溯到原始证据。围绕 D04-deepen-054 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-054）。
3. **事实与参数。** 参数侧先记录价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式…；涉及寄存器或配置字段时按命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task…；权限：默认逐步批准文件修改与命令；可配置… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-deepen-054）。在本页场景下，先确认 2026-12 当前版本；视角替代工具迁移与硬件/仓库实际版本一致，再引用价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token…；限制：上下文包括自定义模式… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。本页记录 D04-deepen-054 要求把「深化：Roo Code 团队落地与选型——替代工具迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：Roo Code 团队落地与选型——替代工具迁移」时先运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 记录当前状态，再按单变量原则修改；每次修改后用 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Roo Code 的VS Code 编码代理扩展选型、配置、权限与验收·替代工具迁移」的原始目标重新拆分。对于 D04-deepen-054，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-054）。
5. **验证与证据。** 验收证据必须覆盖 Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 或按工具说明干跑…；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-deepen-054）。复验时对照 Roo Code 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-054）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。本页记录 D04-deepen-054 要求把「深化：Roo Code 团队落地与选型——替代工具迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化：Roo Code 团队落地与选型——替代工具迁移」中最容易踩的坑是默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Roo Code 文档对照版本，再运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 或人工复核（记录 D04-deepen-054）。对于 D04-deepen-054，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-054）。
7. **权限、合规与成本。** 执行「替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-054）。在 D04-deepen-054 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-054）。
8. **复盘与迁移。** 交付后在记录中写清「深化：Roo Code 团队落地与选型——替代工具迁移」的适用边界、替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo Code… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 与关键样例，对比 Roo Code 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-054） 是否退化，再决定是否迁移并更新来源日期。在 D04-deepen-054 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-054）。

## 工具事实核验表（D04-deepen-054）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Roo Code · VS Code 编码代理扩展 · Roo Code · 记录 D04-deepen-054 |
| 定价档位与计费单位 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（记录 D04-deepen-054） |
| 许可与分发 | Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（记录 D04-deepen-054） |
| 数据留存/训练条款 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D04-deepen-054） |
| 上下文窗口与限制 | 上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（记录 D04-deepen-054） |
| 可用平台与模型 | VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider。（记录 D04-deepen-054） |
| CLI/配置命令实例 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（记录 D04-deepen-054） |
| 权限/沙箱能力 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。（记录 D04-deepen-054） |
| 补充事实与适用版本 | Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。适用版本：2026-12 当前版本（记录 D04-deepen-054） |
| 官方来源与核验日期 | [Roo Code 文档](https://docs.roocode.com/)；[Roo Code 仓库](https://github.com/RooCodeInc/Roo-Code)；核验日期：2026-12-16（记录 D04-deepen-054） |

## 实战示例与命令（D04-deepen-054）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-054）
# 工具：Roo Code（VS Code 编码代理扩展 / Roo Code）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator） | tee /tmp/r03_D04-deepen-054.log
# 4) 记录价格/许可/数据条款核对：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code…
# 官方来源：https://docs.roocode.com/
```

- 针对「深化：Roo Code 团队落地与选型——替代工具迁移」的落地顺序：先核对 Roo Code 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-054）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-054）。

## 核验维度与判定表（D04-deepen-054）

| 维度 | 「深化：Roo Code 团队落地与选型——替代工具迁…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Roo Code 处理 Roo Code（VS Code 编码代理扩展 · Roo Code） 的团队落地与选型 | 官方文档：Roo Code 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。| settings/规则文件/审批记录 | 记录 D04-deepen-054 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-054 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Roo Code 团队落地与选型——替代工具迁…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-deepen-054）

| 检查维度 | 「深化：Roo Code 团队落地与选型——替代工具迁移」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-054） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-054） |
| 执行复现 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-054） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式… | 反例、日志或测试用例 | 记录 D04-deepen-054 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-054 |

## 常见误区与纠正（D04-deepen-054）

1. **误区（D04-deepen-054）：** 在「深化：Roo Code 团队落地与选型——替代工具迁移」中把「替代工具迁移：把规则、命令、工作流映射到替代工具并保留回滚路径；对象 Roo…」当成口号，没有写成可执行验收标准（D04-deepen-054）；**纠正：** 改写为运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并通过 Roo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-054）：** 处理「深化：Roo Code 团队落地与选型——替代工具迁移」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-deepen-054）；**纠正：** 为 D04-deepen-054 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-054）：** 撰写「深化：Roo Code 团队落地与选型——替代工具迁移」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-deepen-054）；**纠正：** 回到 D04-deepen-054 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-054）：** 推进「深化：Roo Code 团队落地与选型——替代工具迁移」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-054）；**纠正：** 对 D04-deepen-054 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-054）：** 交付「深化：Roo Code 团队落地与选型——替代工具迁移」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-054）；**纠正：** 为 D04-deepen-054 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-deepen-054）

- [ ] 已写明「深化：Roo Code 团队落地与选型——替代工具迁移」的范围、禁止项与完成定义（D04-deepen-054）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-054）
- [ ] 已确认关键参数价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担… 与 Roo Code（VS Code 编码代理扩展 · Roo Code… 实际版本一致（D04-deepen-054）
- [ ] 已运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 并保存输出、退出码或波形/日志证据（D04-deepen-054）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-deepen-054）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-054）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-054）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-054）

## 延伸阅读（D04-deepen-054）

- 基础页：[r03-054-tool-09-rollout.md](r03-054-tool-09-rollout.md)
- 同模块关联：[r03-deepen-051-tool-07-noninteractive-cost-time.md](r03-deepen-051-tool-07-noninteractive-cost-time.md)（记录 D04-deepen-054）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-054）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-054）

## 资料来源与核验（D04-deepen-054）

以下来源用于「深化：Roo Code 团队落地与选型——替代工具迁移」口径核对（记录 D04-deepen-054），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-054）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-054）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-054）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-054）

---

**上一篇**：[Roo Code hooks 与自定义命令——团队准入清单](./r03-deepen-053-tool-09-hooks-team-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 配置文件与规则——权限边界实测](./r03-deepen-055-tool-11-config-perm-audit.md)
