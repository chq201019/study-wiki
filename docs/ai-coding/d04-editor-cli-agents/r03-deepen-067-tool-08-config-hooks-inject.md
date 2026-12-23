---
title: "深化：Continue 配置文件与规则——hooks 故障注入"
description: "hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue 的配置文件与规则，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-067-tool-12-config.md"
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 配置文件与规则——hooks 故障注入

本页解决「深化：Continue 配置文件与规则——hooks 故障注入」中的具体环节——「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file…；验收以 `侧栏打开 Continue` 与「Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-067）。

## 输入与约束锚点（D04-deepen-067）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D04-deepen-067 |
| 主题焦点 | hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue 的配置文件与规则，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-067 |
| 关键参数/锚点 | 价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定…；记录… · 记录 D04-deepen-067 |
| 寄存器/事实/环境 | 命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…；视角：hooks 故障注入 · 记录 D04-deepen-067 |
| 主验证命令 | `侧栏打开 Continue` · 记录 D04-deepen-067 |
| 验收指标 | Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-067） · 记录 D04-deepen-067 |
| 适用版本/核验日期 | 2026-12 当前版本；视角 hooks 故障注入；核验日期：2026-12-16 · 记录 D04-deepen-067 |

## 场景拆解与适用边界（D04-deepen-067）

在标识 tool-12-config-hooks-inject 的记录中，我们围绕「深化：Continue 配置文件与规则——hooks 故障注入」给出一条可复跑路径：先固定 Continue（IDE 插件与 CLI 配置框架 · Continue） 的版本，再把 hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue… 拆成最小步骤，最后用证据表判断通过还是驳回。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D04-deepen-067）。对 Continue（IDE 插件与 CLI 配置框架 · Continue） 而言，特别要检查 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D04-deepen-067）。

对 tool-12-config-hooks-inject 的后续维护：关注 Continue 文档的版本更新与条款变化，定期检查 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-067）。

## 核心结论（D04-deepen-067）

1. **目标与边界。** 处理「深化：Continue 配置文件与规则——hooks 故障注入」时先把「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」的完成定义写清：Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。对象是 Continue（IDE 插件与 CLI 配置框架 · Continue），所有结论都要落到价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-deepen-067）。本页记录 D04-deepen-067 要求把「深化：Continue 配置文件与规则——hooks 故障注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「深化：Continue 配置文件与规则——hooks 故障注入」收集证据时优先给路径、章节号与版本：Continue 文档为主来源，命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 作为核对字段与反例来源。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-067） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：Continue 配置文件与规则——hooks 故障注入」的每次判断都能回溯到原始证据。在 D04-deepen-067 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-067）。
3. **事实与参数。** 参数侧先记录价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file…；涉及寄存器或配置字段时按命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-deepen-067）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-deepen-067。围绕 D04-deepen-067 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」→ 运行 `侧栏打开 Continue` → 归档证据；`侧栏打开 Continue` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Continue 的IDE 插件与 CLI 配置框架选型、配置、权限与验收·hooks 故障注入」的原始目标重新拆分。本页记录 D04-deepen-067 要求把「深化：Continue 配置文件与规则——hooks 故障注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `侧栏打开 Continue` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-deepen-067）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Continue 配置文件与规则——hooks 故障注入」的遗留清单中跟踪到关闭；证据存放位置统一。本页记录 D04-deepen-067 要求把「深化：Continue 配置文件与规则——hooks 故障注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-deepen-067）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」补一条回归用例。在 D04-deepen-067 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-067）。
7. **权限、合规与成本。** 执行「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：预算口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-067）。本页记录 D04-deepen-067 要求把「深化：Continue 配置文件与规则——hooks 故障注入」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化：Continue 配置文件与规则——hooks 故障注入」的适用边界、hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象 Continue…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D04-deepen-067，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。

## 工具事实核验表（D04-deepen-067）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Continue · IDE 插件与 CLI 配置框架 · Continue · 记录 D04-deepen-067 |
| 定价档位与计费单位 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。（记录 D04-deepen-067） |
| 许可与分发 | Apache-2.0 开源（continuedev/continue 仓库为准）。（记录 D04-deepen-067） |
| 数据留存/训练条款 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。（记录 D04-deepen-067） |
| 上下文窗口与限制 | 支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。（记录 D04-deepen-067） |
| 可用平台与模型 | VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI 兼容端点）。（记录 D04-deepen-067） |
| CLI/配置命令实例 | `侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/。`（记录 D04-deepen-067） |
| 权限/沙箱能力 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。（记录 D04-deepen-067） |
| 补充事实与适用版本 | 支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。适用版本：2026-12 当前版本（记录 D04-deepen-067） |
| 官方来源与核验日期 | [Continue 文档](https://docs.continue.dev/)；[Continue 仓库](https://github.com/continuedev/continue)；核验日期：2026-12-16（记录 D04-deepen-067） |

## 实战示例与命令（D04-deepen-067）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-067）
# 工具：Continue（IDE 插件与 CLI 配置框架 / Continue）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
侧栏打开 Continue
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。
侧栏打开 Continue | tee /tmp/r03_D04-deepen-067.log
# 4) 记录价格/许可/数据条款核对：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。
# 官方来源：https://docs.continue.dev/
```

- 针对「深化：Continue 配置文件与规则——hooks 故障注入」的落地顺序：先核对 Continue 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-067）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-067）。

## 核验维度与判定表（D04-deepen-067）

| 维度 | 「深化：Continue 配置文件与规则——hooks…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Continue 处理 Continue（IDE 插件与 CLI 配置框架 · Continue） 的配置文件与规则 | 官方文档：Continue 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| settings/规则文件/审批记录 | 记录 D04-deepen-067 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-067 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Continue 配置文件与规则——hooks…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 记录与判定表（D04-deepen-067）

| 检查维度 | 「深化：Continue 配置文件与规则——hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-067） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-067） |
| 执行复现 | `侧栏打开 Continue` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-067） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP… | 反例、日志或测试用例 | 记录 D04-deepen-067 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-067 |

## 误区对照（D04-deepen-067）

1. **误区（D04-deepen-067）：** 在「深化：Continue 配置文件与规则——hooks 故障注入」中把「hooks 故障注入：注入格式检查失败、测试失败与危险命令验证门禁阻断；对象…」当成口号，没有写成可执行验收标准（D04-deepen-067）；**纠正：** 改写为运行 `侧栏打开 Continue` 并通过 Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-067）：** 处理「深化：Continue 配置文件与规则——hooks 故障注入」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D04-deepen-067）；**纠正：** 为 D04-deepen-067 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-067）：** 撰写「深化：Continue 配置文件与规则——hooks 故障注入」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D04-deepen-067）；**纠正：** 回到 D04-deepen-067 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-067）：** 推进「深化：Continue 配置文件与规则——hooks 故障注入」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-067）；**纠正：** 对 D04-deepen-067 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-067）：** 交付「深化：Continue 配置文件与规则——hooks 故障注入」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-067）；**纠正：** 为 D04-deepen-067 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D04-deepen-067）

- [ ] 已写明「深化：Continue 配置文件与规则——hooks 故障注入」的范围、禁止项与完成定义（D04-deepen-067）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-067）
- [ ] 已确认关键参数价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D04-deepen-067）
- [ ] 已运行 `侧栏打开 Continue` 并保存输出、退出码或波形/日志证据（D04-deepen-067）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D04-deepen-067）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-067）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-067）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-067）

## 延伸阅读（D04-deepen-067）

- 基础页：[r03-067-tool-12-config.md](r03-067-tool-12-config.md)
- 同模块关联：[r03-deepen-013-tool-14-config-hooks-inject.md](r03-deepen-013-tool-14-config-hooks-inject.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-067）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-067）

## 来源（D04-deepen-067）

以下来源用于「深化：Continue 配置文件与规则——hooks 故障注入」口径核对（记录 D04-deepen-067），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）

---

**上一篇**：[Aider 团队落地与选型——配置优先级排查](./r03-deepen-066-tool-07-rollout-config-precedence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 权限与沙箱——多文件冲突复盘](./r03-deepen-068-tool-09-permission-conflict.md)
