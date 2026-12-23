---
title: "深化：GitHub Copilot CLI 权限与沙箱——团队准入清单"
description: "团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot CLI 的权限与沙箱，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-026-tool-05-permission.md"
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 权限与沙箱——团队准入清单

面对「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot CLI…」展开。本页锚点：价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制…；验收以 `copilot --version` 与「GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-deepen-026）。

## 场景锚点与输入事实（D04-deepen-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-deepen-026 |
| 主题焦点 | 团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot CLI 的权限与沙箱，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-026 |
| 关键参数/锚点 | 价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context…；记录… · 记录 D04-deepen-026 |
| 寄存器/事实/环境 | 命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；视角：团队准入清单 · 记录 D04-deepen-026 |
| 主验证命令 | `copilot --version` · 记录 D04-deepen-026 |
| 验收指标 | GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-026） · 记录 D04-deepen-026 |
| 适用版本/核验日期 | 2026-12 当前公开版；视角团队准入清单；核验日期：2026-12-16 · 记录 D04-deepen-026 |

## 场景拆解与适用边界（D04-deepen-026）

这条页面的唯一标识是 tool-05-permission-team-gate，主题为「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」。它强调先写清范围与禁止项，再用团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot CLI… 驱动实现，避免把 GitHub Copilot CLI（终端编码代理 · GitHub） 的未验证假设写成既成事实。

从风险控制看，默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险… 是必须前置检查的项；同时要防止遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……（记录 D04-deepen-026）。建议把这两项写成失败注入或反例，并在 copilot --version 的复验记录中附上原始输出与结论（记录 D04-deepen-026）。

场景补充（tool-05-permission-team-gate）：对象为 GitHub Copilot CLI（终端编码代理 · GitHub），当前核验的版本与日期是 2026-12 当前公开版；视角团队准入清单。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-026）。

## 关键结论（8 条）（D04-deepen-026）

1. **目标与边界。** 「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」的目标不是堆叠术语，而是把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot…」变成可复跑的动作、参数与证据，默认只改允许目录。在 GitHub Copilot CLI（终端编码代理 · GitHub） 上执行前先固定版本与基线：价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-deepen-026）。对于 D04-deepen-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-026）。
2. **输入与上下文。** 上下文从 Copilot CLI 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-deepen-026）。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-026） 应裁剪或摘要成带路径的索引；长材料只保留与「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot…」直接相关的片段。围绕 D04-deepen-026 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-026）。
3. **事实与参数。** 参数侧先记录价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库…；涉及寄存器或配置字段时按命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-deepen-026）。在本页场景下，先确认 2026-12 当前公开版；视角团队准入清单与硬件/仓库实际版本一致，再引用价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。在 D04-deepen-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot…」→ 运行 `copilot --version` → 归档证据；`copilot --version` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「GitHub Copilot CLI 的终端编码代理选型、配置、权限与验收·团队准入清单」的原始目标重新拆分。对于 D04-deepen-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-026）。
5. **验证与证据。** 验收证据必须覆盖 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `copilot --version` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-deepen-026）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-026）。对于 D04-deepen-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-026）。
6. **风险与反例。** 风险侧重点检查默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…… 与遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-deepen-026）。反例：把遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D04-deepen-026）。围绕 D04-deepen-026 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-026）。
7. **权限、合规与成本。** 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-026）。本页记录 D04-deepen-026 要求把「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」的适用边界、团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub Copilot… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `copilot --version` 与关键样例，对比 GitHub Copilot CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-026） 是否退化，再决定是否迁移并更新来源日期。对于 D04-deepen-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-026）。

## 工具事实核验表（D04-deepen-026）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot CLI · 终端编码代理 · GitHub · 记录 D04-deepen-026 |
| 定价档位与计费单位 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（记录 D04-deepen-026） |
| 许可与分发 | 专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（记录 D04-deepen-026） |
| 数据留存/训练条款 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-deepen-026） |
| 上下文窗口与限制 | 上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（记录 D04-deepen-026） |
| 可用平台与模型 | macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（记录 D04-deepen-026） |
| CLI/配置命令实例 | `copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（记录 D04-deepen-026） |
| 权限/沙箱能力 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（记录 D04-deepen-026） |
| 补充事实与适用版本 | 支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。适用版本：2026-12 当前公开版（记录 D04-deepen-026） |
| 官方来源与核验日期 | [Copilot CLI 文档](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)；[Copilot 定价](https://github.com/features/copilot/plans)；核验日期：2026-12-16（记录 D04-deepen-026） |

## 实战示例与命令（D04-deepen-026）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-026）
# 工具：GitHub Copilot CLI（终端编码代理 / GitHub）
# 适用版本：2026-12 当前公开版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
copilot --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool…
copilot --version | tee /tmp/r03_D04-deepen-026.log
# 4) 记录价格/许可/数据条款核对：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli
```

- 针对「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」的落地顺序：先核对 Copilot CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-026）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-026）。

## 核验维度与判定表（D04-deepen-026）

| 维度 | 「深化：GitHub Copilot CLI…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 GitHub Copilot CLI 处理 GitHub Copilot CLI（终端编码代理 · GitHub） 的权限与沙箱 | 官方文档：Copilot CLI 文档 | 适用版本 2026-12 当前公开版 |
| 权限与沙箱 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过… | settings/规则文件/审批记录 | 记录 D04-deepen-026 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-026 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：GitHub Copilot CLI…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 判定矩阵（D04-deepen-026）

| 检查维度 | 「深化：GitHub Copilot CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-026） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-026） |
| 执行复现 | `copilot --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-026） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-deepen-026 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-026 |

## 反例与纠偏（D04-deepen-026）

1. **误区（D04-deepen-026）：** 在「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」中把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 GitHub…」当成口号，没有写成可执行验收标准（D04-deepen-026）；**纠正：** 改写为运行 `copilot --version` 并通过 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-026）：** 处理「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」时忽略默认对写文件与执行命令请求确认；--allow-all-tools… 的触发条件，只按顺利路径测试（D04-deepen-026）；**纠正：** 为 D04-deepen-026 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-026）：** 撰写「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-deepen-026）；**纠正：** 回到 D04-deepen-026 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-026）：** 推进「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-026）；**纠正：** 对 D04-deepen-026 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-026）：** 交付「深化：GitHub Copilot CLI 权限与沙箱——团队准入清…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-026）；**纠正：** 为 D04-deepen-026 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D04-deepen-026）

- [ ] 已写明「深化：GitHub Copilot CLI 权限与沙箱——团队准入清单」的范围、禁止项与完成定义（D04-deepen-026）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-026）
- [ ] 已确认关键参数价格口径：随 Copilot Pro/Pro+/Business/Enterprise… 与 GitHub Copilot CLI（终端编码代理 · GitHub… 实际版本一致（D04-deepen-026）
- [ ] 已运行 `copilot --version` 并保存输出、退出码或波形/日志证据（D04-deepen-026）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tools… 准备失败注入或反例检查（D04-deepen-026）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-026）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-026）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-026）

## 相关页面（D04-deepen-026）

- 基础页：[r03-026-tool-05-permission.md](r03-026-tool-05-permission.md)
- 同模块关联：[r03-deepen-045-tool-18-noninteractive-migrate.md](r03-deepen-045-tool-18-noninteractive-migrate.md)（记录 D04-deepen-026）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-026）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-026）

## 来源与核验日期（D04-deepen-026）

以下来源用于「深化：GitHub Copilot CLI…」口径核对（记录 D04-deepen-026），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-026）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-026）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-026）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-026）

---

**上一篇**：[GitHub Copilot CLI 配置文件与规则——沙箱逃逸检查](./r03-deepen-025-tool-11-config-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 非交互批量模式——替代工具迁移](./r03-deepen-027-tool-13-noninteractive-migrate.md)
