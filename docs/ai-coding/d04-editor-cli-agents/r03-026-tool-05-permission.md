---
title: "GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收"
description: "围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 CAN FD 位时序与仲裁段/数据段切换任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收

「GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收」面向需要交付结果的读者：读完应能说清对象 GitHub Copilot CLI（终端编码代理 · GitHub）、关键参数与如何证明结果正确。本页锚点：价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制…；验收以 `copilot --version` 与「GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-new-026）。

## 事实锚点（D04-new-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-new-026 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 CAN FD 位时序与仲裁段/数据段切换任务 · 记录 D04-new-026 |
| 关键参数/锚点 | 价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context…；记录… · 记录 D04-new-026 |
| 寄存器/事实/环境 | 命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；视角：事实核验 · 记录 D04-new-026 |
| 主验证命令 | `copilot --version` · 记录 D04-new-026 |
| 验收指标 | GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-026） · 记录 D04-new-026 |
| 适用版本/核验日期 | 2026-12 当前公开版；视角事实核验；核验日期：2026-12-16 · 记录 D04-new-026 |

## 场景拆解与适用边界（D04-new-026）

tool-05-permission 页面（D04-new-026）回答的核心问题是：如何把「GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收」变成可验收的工程动作。答案包括固定对象 GitHub Copilot CLI（终端编码代理 · GitHub）、准备 Copilot CLI 文档章节、记录命令与 diff，以及把围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置… 纳入清单。

本页 tool-05-permission 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置… 的寄存器、时序或电气参数必须回到 Copilot CLI 文档核对并标注验证方式（记录 D04-new-026）。

记录 D04-new-026 的复核提示：把 Copilot CLI 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 tool-05-permission。

## 实践要点速览（D04-new-026）

1. **目标与边界。** 「GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收」的目标不是堆叠术语，而是把「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」变成可复跑的动作、参数与证据，默认只改允许目录。本页的适用对象为 GitHub Copilot CLI（终端编码代理 · GitHub），先对照 2026-12 当前公开版；视角事实核验确认前提，再决定采用哪条命令、模板或规格（记录 D04-new-026）。围绕 D04-new-026 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-026）。
2. **输入与上下文。** 上下文从 Copilot CLI 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-new-026）。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-026） 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」直接相关的片段。在 D04-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-026）。
3. **事实与参数。** 关键事实以价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-new-026）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-new-026。在 D04-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-026）。
4. **执行与步骤。** 落地「GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收」时先运行 `copilot --version` 记录当前状态，再按单变量原则修改；每次修改后用 `copilot --version` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-026）。对于 D04-new-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-026）。
5. **验证与证据。** 验收证据必须覆盖 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `copilot --version` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-new-026）。复验时对照 GitHub Copilot CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-026）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。在 D04-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-026）。
6. **风险与反例。** 最常见失误是把默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…… 当成小问题跳过，结果在 GitHub Copilot CLI（终端编码代理 · GitHub） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-new-026）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Copilot CLI 文档对照版本，再运行 `copilot --version` 或人工复核（记录 D04-new-026）。在 D04-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-026）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关（记录 D04-new-026）。…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-026）。围绕 D04-new-026 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-026）。
8. **复盘与迁移。** 复盘「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D04-new-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-026）。

## 工具事实核验表（D04-new-026）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot CLI · 终端编码代理 · GitHub · 记录 D04-new-026 |
| 定价档位与计费单位 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（记录 D04-new-026） |
| 许可与分发 | 专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（记录 D04-new-026） |
| 数据留存/训练条款 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-new-026） |
| 上下文窗口与限制 | 上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（记录 D04-new-026） |
| 可用平台与模型 | macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（记录 D04-new-026） |
| CLI/配置命令实例 | `copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（记录 D04-new-026） |
| 权限/沙箱能力 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（记录 D04-new-026） |
| 补充事实与适用版本 | 支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。适用版本：2026-12 当前公开版（记录 D04-new-026） |
| 官方来源与核验日期 | [Copilot CLI 文档](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)；[Copilot 定价](https://github.com/features/copilot/plans)；核验日期：2026-12-16（记录 D04-new-026） |

## 实战示例与命令（D04-new-026）

```bash
#  D04 事实核验与门禁示例（记录 D04-new-026）
# 工具：GitHub Copilot CLI（终端编码代理 / GitHub）
# 适用版本：2026-12 当前公开版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
copilot --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool…
copilot --version | tee /tmp/r03_D04-new-026.log
# 4) 记录价格/许可/数据条款核对：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli
```

- 针对「GitHub Copilot CLI 权限与沙箱实战：配置…」的落地顺序：先核对 Copilot CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-026）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-026）。

## 核验维度与判定表（D04-new-026）

| 维度 | 「GitHub Copilot CLI 权限与沙箱实战…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 GitHub Copilot CLI 处理 GitHub Copilot CLI（终端编码代理 · GitHub） 的权限与沙箱 | 官方文档：Copilot CLI 文档 | 适用版本 2026-12 当前公开版 |
| 权限与沙箱 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过… | settings/规则文件/审批记录 | 记录 D04-new-026 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 | 记录 D04-new-026 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 GitHub Copilot CLI 权限与沙箱实战…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 核验对照表（D04-new-026）

| 检查维度 | 「GitHub Copilot CLI 权限与沙箱实战：…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-026） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-026） |
| 执行复现 | `copilot --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-026） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-new-026 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-026 |

## 典型失败与纠正（D04-new-026）

1. **误区（D04-new-026）：** 在「GitHub Copilot CLI 权限与沙箱实战：配置…」中把「围绕 GitHub Copilot CLI 的权限与沙箱（审批档位、命令白名单…」当成口号，没有写成可执行验收标准（D04-new-026）；**纠正：** 改写为运行 `copilot --version` 并通过 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-026）：** 处理「GitHub Copilot CLI 权限与沙箱实战：配置…」时忽略默认对写文件与执行命令请求确认；--allow-all-tools… 的触发条件，只按顺利路径测试（D04-new-026）；**纠正：** 为 D04-new-026 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-026）：** 撰写「GitHub Copilot CLI 权限与沙箱实战：配置…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-new-026）；**纠正：** 回到 D04-new-026 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-026）：** 推进「GitHub Copilot CLI 权限与沙箱实战：配置…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-026）；**纠正：** 对 D04-new-026 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-026）：** 交付「GitHub Copilot CLI 权限与沙箱实战：配置…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-026）；**纠正：** 为 D04-new-026 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D04-new-026）

- [ ] 已写明「GitHub Copilot CLI 权限与沙箱实战：配置、权限与验收」的范围、禁止项与完成定义（D04-new-026）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-026）
- [ ] 已确认关键参数价格口径：随 Copilot Pro/Pro+/Business/Enterprise… 与 GitHub Copilot CLI（终端编码代理 · GitHub… 实际版本一致（D04-new-026）
- [ ] 已运行 `copilot --version` 并保存输出、退出码或波形/日志证据（D04-new-026）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tools… 准备失败注入或反例检查（D04-new-026）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-026）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-026）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-026）

## 延伸与互链（D04-new-026）

- 配套深化页：[r03-deepen-026-tool-12-permission-team-gate.md](r03-deepen-026-tool-12-permission-team-gate.md)
- 同模块关联：[r03-040-tool-07-multifile.md](r03-040-tool-07-multifile.md)（记录 D04-new-026）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-026）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-026）

## 参考来源（D04-new-026）

以下来源用于「GitHub Copilot CLI 权限与沙箱实战：…」口径核对（记录 D04-new-026），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-026）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-026）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-026）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-026）

---

**上一篇**：[GitHub Copilot CLI 配置文件与规则实战：配置、权限与验收](./r03-025-tool-05-config.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 非交互批量模式实战：配置、权限与验收](./r03-027-tool-05-noninteractive.md)
