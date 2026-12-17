---
title: "GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收"
description: "围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件、配置优先级与生效范围核验）：配置、命令、权限沙箱、失败回退与可复现验证，服务 CAN 验收过滤器与接收队列 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收

本页解决「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」中的具体环节——「围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件、配置优先级与生效范围核验）…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制…；验收以 `copilot --version` 与「GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-new-025）。

## 对象、参数与验收锚点（D04-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-new-025 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件、配置优先级与生效范围核验）：配置、命令、权限沙箱、失败回退与可复现验证，服务 CAN 验收过滤器与接收队列 任务 · 记录 D04-new-025 |
| 关键参数/锚点 | 价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context…；记录… · 记录 D04-new-025 |
| 寄存器/事实/环境 | 命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；视角：R03 事实核验 · 记录 D04-new-025 |
| 主验证命令 | `copilot --version` · 记录 D04-new-025 |
| 验收指标 | GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-025） · 记录 D04-new-025 |
| 适用版本/核验日期 | 2026-12 当前公开版；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-025 |

## 场景拆解与适用边界（D04-new-025）

本页标识 tool-05-config（记录 D04-new-025）对应的工程场景是：GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收。它的价值不在于堆叠术语，而在于把 围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件、配置优先级与生效范围核验）… 拆成可执行的输入、动作、证据与回滚，并明确 GitHub Copilot CLI（终端编码代理 · GitHub） 上的适用版本与边界。

若要把本页 tool-05-config 迁移到新芯片、新 SDK 或新工具版本，先重跑 copilot --version 与关键边界样例，确认 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险… 与 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…… 的检查仍然有效，再更新来源日期与适用版本（记录 D04-new-025）。

对 tool-05-config 的后续维护：关注 Copilot CLI 文档 的版本更新与条款变化，定期检查 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-new-025）。

## 方法要点（8 条）（D04-new-025）

1. **目标与边界。** 处理「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」时先把「围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件…」的完成定义写清：GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。 本页的适用对象为 GitHub Copilot CLI（终端编码代理 · GitHub），先对照 2026-12 当前公开版；视角 R03 事实核验 确认前提，再决定采用哪条命令、模板或规格（记录 D04-new-025）。 围绕 D04-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-025）。
2. **输入与上下文。** 上下文从 Copilot CLI 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-new-025）。 与本页无关的内容如 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-025） 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件…」直接相关的片段。 本页记录 D04-new-025 要求把「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-new-025）。 涉及 GitHub Copilot CLI（终端编码代理 · GitHub） 的运行环境与版本前提（2026-12 当前公开版；视角 R03 事实核验）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-025）。 在 D04-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-025）。
4. **执行与步骤。** 落地「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」时先运行 `copilot --version` 记录当前状态，再按单变量原则修改；每次修改后用 `copilot --version` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的结果。 本页记录 D04-new-025 要求把「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的验收要把 核对其官方来源并运行 `copilot --version` 或按工具说明干跑，记录输出版本与权限行为 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-025）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D04-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-025）。
6. **风险与反例。** 在「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」中最容易踩的坑是 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）……；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D04-new-025）。 对于 D04-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关（记录 D04-new-025）。…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-025）。 围绕 D04-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-025）。
8. **复盘与迁移。** 交付后在记录中写清「GitHub Copilot CLI 配置文件与规则实战：R03 配置、权限与验收」的适用边界、围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 2026-12 当前公开版；视角 R03 事实核验；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-new-025）。 在 D04-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-025）。

## 工具事实核验表（D04-new-025）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot CLI · 终端编码代理 · GitHub · 记录 D04-new-025 |
| 定价档位与计费单位 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（记录 D04-new-025） |
| 许可与分发 | 专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（记录 D04-new-025） |
| 数据留存/训练条款 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-new-025） |
| 上下文窗口与限制 | 上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（记录 D04-new-025） |
| 可用平台与模型 | macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（记录 D04-new-025） |
| CLI/配置命令实例 | `copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（记录 D04-new-025） |
| 权限/沙箱能力 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（记录 D04-new-025） |
| 补充事实与适用版本 | 支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。 适用版本：2026-12 当前公开版（记录 D04-new-025） |
| 官方来源与核验日期 | [Copilot CLI 文档](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)；[Copilot 定价](https://github.com/features/copilot/plans)；核验日期：2026-12-16（记录 D04-new-025） |

## 实战示例与命令（D04-new-025）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-025）
# 工具：GitHub Copilot CLI（终端编码代理 / GitHub）
# 适用版本：2026-12 当前公开版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
copilot --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool…
copilot --version | tee /tmp/r03_D04-new-025.log
# 4) 记录价格/许可/数据条款核对：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli
```

- 针对「GitHub Copilot CLI 配置文件与规则实战：R03…」的落地顺序：先核对 Copilot CLI 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-025）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-025）。

## 核验维度与判定表（D04-new-025）

| 维度 | 「GitHub Copilot CLI…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 GitHub Copilot CLI 处理 GitHub Copilot CLI（终端编码代理 · GitHub） 的 配置文件与规则 | 官方文档：Copilot CLI 文档 | 适用版本 2026-12 当前公开版 |
| 权限与沙箱 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过… | settings/规则文件/审批记录 | 记录 D04-new-025 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。 | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。 | 隐私条款/DPA/脱敏清单 | 记录 D04-new-025 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 GitHub Copilot CLI…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 风险与证据矩阵（D04-new-025）

| 检查维度 | 「GitHub Copilot CLI 配置文件与规则实战…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-025） |
| 事实来源 | 是否标注 Copilot CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-025） |
| 执行复现 | `copilot --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-025） |
| 风险样例 | 是否覆盖 默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-new-025 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-025 |

## 常见误区（D04-new-025）

1. **误区（D04-new-025）：** 在「GitHub Copilot CLI 配置文件与规则实战：R03…」中把「围绕 GitHub Copilot CLI 的配置文件与规则（项目级规则文件…」当成口号，没有写成可执行验收标准（D04-new-025）；**纠正：** 改写为运行 `copilot --version` 并通过 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-025）：** 处理「GitHub Copilot CLI 配置文件与规则实战：R03…」时忽略 默认对写文件与执行命令请求确认；--allow-all-tools… 的触发条件，只按顺利路径测试（D04-new-025）；**纠正：** 为 D04-new-025 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-025）：** 撰写「GitHub Copilot CLI 配置文件与规则实战：R03…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-new-025）；**纠正：** 回到 D04-new-025 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-025）：** 推进「GitHub Copilot CLI 配置文件与规则实战：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-025）；**纠正：** 对 D04-new-025 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-025）：** 交付「GitHub Copilot CLI 配置文件与规则实战：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-025）；**纠正：** 为 D04-new-025 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-025）

- [ ] 已写明「GitHub Copilot CLI 配置文件与规则实战：R03 配置…」的范围、禁止项与完成定义（D04-new-025）
- [ ] 已核对 Copilot CLI 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-025）
- [ ] 已确认关键参数 价格口径：随 Copilot Pro/Pro+/Business/Enterprise… 与 GitHub Copilot CLI（终端编码代理 · GitHub… 实际版本一致（D04-new-025）
- [ ] 已运行 `copilot --version` 并保存输出、退出码或波形/日志证据（D04-new-025）
- [ ] 已为 默认对写文件与执行命令请求确认；--allow-all-tools… 准备失败注入或反例检查（D04-new-025）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-025）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-025）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-025）

## 关联阅读（D04-new-025）

- R03 配套深化页：[r03-deepen-025-tool-11-config-sandbox-escape.md](r03-deepen-025-tool-11-config-sandbox-escape.md)
- 同模块关联：[r03-037-tool-07-config.md](r03-037-tool-07-config.md)（记录 D04-new-025）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-025）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-025）

## 资料来源（D04-new-025）

以下来源用于「GitHub Copilot CLI 配置文件与规则实战：R03…」口径核对（记录 D04-new-025），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
