---
title: "深化：Continue 权限与沙箱——多文件冲突复盘"
description: "多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue 的权限与沙箱，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-068-tool-12-permission.md"
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 权限与沙箱——多文件冲突复盘

「深化：Continue 权限与沙箱——多文件冲突复盘」面向需要交付结果的读者：读完应能说清对象 Continue（IDE 插件与 CLI 配置框架 · Continue）、关键参数与如何证明结果正确。本页锚点：价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file…；验收以 `侧栏打开 Continue` 与「Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-068）。

## 输入与约束锚点（D04-deepen-068）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D04-deepen-068 |
| 主题焦点 | 多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue 的权限与沙箱，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-068 |
| 关键参数/锚点 | 价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定…；记录… · 记录 D04-deepen-068 |
| 寄存器/事实/环境 | 命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的…；视角：多文件冲突复盘 · 记录 D04-deepen-068 |
| 主验证命令 | `侧栏打开 Continue` · 记录 D04-deepen-068 |
| 验收指标 | Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-068） · 记录 D04-deepen-068 |
| 适用版本/核验日期 | 2026-12 当前版本；视角多文件冲突复盘；核验日期：2026-12-16 · 记录 D04-deepen-068 |

## 场景拆解与适用边界（D04-deepen-068）

tool-12-permission-conflict 页面（D04-deepen-068）回答的核心问题是：如何把「深化：Continue 权限与沙箱——多文件冲突复盘」变成可验收的工程动作。答案包括固定对象 Continue（IDE 插件与 CLI 配置框架 · Continue）、准备 Continue 文档章节、记录命令与 diff，以及把多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue 的权限与沙箱… 纳入清单。

若要把本页 tool-12-permission-conflict 迁移到新芯片、新 SDK 或新工具版本，先重跑侧栏打开 Continue 与关键边界样例，确认 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue… 的检查仍然有效，再更新来源日期与适用版本（记录 D04-deepen-068）。

场景补充（tool-12-permission-conflict）：对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），当前核验的版本与日期是 2026-12 当前版本；视角多文件冲突复盘。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-068）。

## 核心结论（D04-deepen-068）

1. **目标与边界。** 「深化：Continue 权限与沙箱——多文件冲突复盘」的目标不是堆叠术语，而是把「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 Continue（IDE 插件与 CLI 配置框架 · Continue），所有结论都要落到价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-deepen-068）。本页记录 D04-deepen-068 要求把「深化：Continue 权限与沙箱——多文件冲突复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 Continue 文档的版本/章节/访问记录，以及命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-deepen-068）。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-068） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：Continue 权限与沙箱——多文件冲突复盘」的每次判断都能回溯到原始证据。围绕 D04-deepen-068 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-068）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub…；限制：支持 @file… 与命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue…；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-068）。涉及 Continue（IDE 插件与 CLI 配置框架 · Continue） 的运行环境与版本前提（2026-12 当前版本；视角多文件冲突复盘）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D04-deepen-068 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-068）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue…」→ 运行 `侧栏打开 Continue` → 归档证据；`侧栏打开 Continue` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-068）。对于 D04-deepen-068，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
5. **验证与证据。** 验收证据必须覆盖 Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `侧栏打开 Continue` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-deepen-068）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-068）。本页记录 D04-deepen-068 要求把「深化：Continue 权限与沙箱——多文件冲突复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化：Continue 权限与沙箱——多文件冲突复盘」中最容易踩的坑是 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Continue 文档对照版本，再运行 `侧栏打开 Continue` 或人工复核（记录 D04-deepen-068）。围绕 D04-deepen-068 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-068）。
7. **权限、合规与成本。** 执行「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理……；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-deepen-068）。围绕 D04-deepen-068 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-068）。
8. **复盘与迁移。** 交付后在记录中写清「深化：Continue 权限与沙箱——多文件冲突复盘」的适用边界、多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Continue… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `侧栏打开 Continue` 与关键样例，对比 Continue 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-068） 是否退化，再决定是否迁移并更新来源日期。在 D04-deepen-068 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-068）。

## 工具事实核验表（D04-deepen-068）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Continue · IDE 插件与 CLI 配置框架 · Continue · 记录 D04-deepen-068 |
| 定价档位与计费单位 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。（记录 D04-deepen-068） |
| 许可与分发 | Apache-2.0 开源（continuedev/continue 仓库为准）。（记录 D04-deepen-068） |
| 数据留存/训练条款 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。（记录 D04-deepen-068） |
| 上下文窗口与限制 | 支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度。（记录 D04-deepen-068） |
| 可用平台与模型 | VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI 兼容端点）。（记录 D04-deepen-068） |
| CLI/配置命令实例 | `侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/。`（记录 D04-deepen-068） |
| 权限/沙箱能力 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。（记录 D04-deepen-068） |
| 补充事实与适用版本 | 支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。适用版本：2026-12 当前版本（记录 D04-deepen-068） |
| 官方来源与核验日期 | [Continue 文档](https://docs.continue.dev/)；[Continue 仓库](https://github.com/continuedev/continue)；核验日期：2026-12-16（记录 D04-deepen-068） |

## 实战示例与命令（D04-deepen-068）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-068）
# 工具：Continue（IDE 插件与 CLI 配置框架 / Continue）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
侧栏打开 Continue
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。
侧栏打开 Continue | tee /tmp/r03_D04-deepen-068.log
# 4) 记录价格/许可/数据条款核对：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。
# 官方来源：https://docs.continue.dev/
```

- 针对「深化：Continue 权限与沙箱——多文件冲突复盘」的落地顺序：先核对 Continue 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-068）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-068）。

## 核验维度与判定表（D04-deepen-068）

| 维度 | 「深化：Continue 权限与沙箱——多文件冲突复盘」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Continue 处理 Continue（IDE 插件与 CLI 配置框架 · Continue） 的权限与沙箱 | 官方文档：Continue 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| settings/规则文件/审批记录 | 记录 D04-deepen-068 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-068 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Continue 权限与沙箱——多文件冲突复盘） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 记录与判定表（D04-deepen-068）

| 检查维度 | 「深化：Continue 权限与沙箱——多文件冲突复盘」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-068） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-068） |
| 执行复现 | `侧栏打开 Continue` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-068） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP… | 反例、日志或测试用例 | 记录 D04-deepen-068 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-068 |

## 误区对照（D04-deepen-068）

1. **误区（D04-deepen-068）：** 在「深化：Continue 权限与沙箱——多文件冲突复盘」中把「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象…」当成口号，没有写成可执行验收标准（D04-deepen-068）；**纠正：** 改写为运行 `侧栏打开 Continue` 并通过 Continue 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-068）：** 处理「深化：Continue 权限与沙箱——多文件冲突复盘」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D04-deepen-068）；**纠正：** 为 D04-deepen-068 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-068）：** 撰写「深化：Continue 权限与沙箱——多文件冲突复盘」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D04-deepen-068）；**纠正：** 回到 D04-deepen-068 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-068）：** 推进「深化：Continue 权限与沙箱——多文件冲突复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-068）；**纠正：** 对 D04-deepen-068 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-068）：** 交付「深化：Continue 权限与沙箱——多文件冲突复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-068）；**纠正：** 为 D04-deepen-068 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D04-deepen-068）

- [ ] 已写明「深化：Continue 权限与沙箱——多文件冲突复盘」的范围、禁止项与完成定义（D04-deepen-068）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-068）
- [ ] 已确认关键参数价格口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D04-deepen-068）
- [ ] 已运行 `侧栏打开 Continue` 并保存输出、退出码或波形/日志证据（D04-deepen-068）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D04-deepen-068）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-068）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-068）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-068）

## 延伸阅读（D04-deepen-068）

- 基础页：[r03-068-tool-12-permission.md](r03-068-tool-12-permission.md)
- 同模块关联：[r03-deepen-016-tool-01-multifile-sandbox-escape.md](r03-deepen-016-tool-01-multifile-sandbox-escape.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-068）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-068）

## 来源（D04-deepen-068）

以下来源用于「深化：Continue 权限与沙箱——多文件冲突复盘」口径核对（记录 D04-deepen-068），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）

---

**上一篇**：[Continue 配置文件与规则——hooks 故障注入](./r03-deepen-067-tool-08-config-hooks-inject.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 非交互批量模式——成本耗时对比](./r03-deepen-069-tool-10-noninteractive-cost-time.md)
