---
title: "GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收"
description: "围绕 GitHub Copilot CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 总线卡死检测与 9 脉冲恢复任务（核验日期 2026-12-16）。"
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

# GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收

把「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制…；验收以 `copilot --version` 与「GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-new-029）。

## 输入与约束锚点（D04-new-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-new-029 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 总线卡死检测与 9 脉冲恢复任务 · 记录 D04-new-029 |
| 关键参数/锚点 | 价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context…；记录… · 记录 D04-new-029 |
| 寄存器/事实/环境 | 命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；视角：事实核验 · 记录 D04-new-029 |
| 主验证命令 | `copilot --version` · 记录 D04-new-029 |
| 验收指标 | GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-029） · 记录 D04-new-029 |
| 适用版本/核验日期 | 2026-12 当前公开版；视角事实核验；核验日期：2026-12-16 · 记录 D04-new-029 |

## 场景拆解与适用边界（D04-new-029）

本页标识 tool-05-hooks（记录 D04-new-029）对应的工程场景是：GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收。它的价值不在于堆叠术语，而在于把围绕 GitHub Copilot CLI 的hooks 与自定义命令（工具调用前后门禁… 拆成可执行的输入、动作、证据与回滚，并明确 GitHub Copilot CLI（终端编码代理 · GitHub） 上的适用版本与边界。

从风险控制看，默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险… 是必须前置检查的项；同时要防止遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……（记录 D04-new-029）。建议把这两项写成失败注入或反例，并在 copilot --version 的复验记录中附上原始输出与结论（记录 D04-new-029）。

场景补充（tool-05-hooks）：对象为 GitHub Copilot CLI（终端编码代理 · GitHub），当前核验的版本与日期是 2026-12 当前公开版；视角事实核验。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-new-029）。

## 核心结论（D04-new-029）

1. **目标与边界。** 围绕「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」，本页把「围绕 GitHub Copilot CLI 的hooks 与自定义命令（工具调用前后门禁…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 GitHub Copilot CLI 的终端编码代理选型、配置、权限与验收，不顺手改写无关模块。本页的适用对象为 GitHub Copilot CLI（终端编码代理 · GitHub），先对照 2026-12 当前公开版；视角事实核验确认前提，再决定采用哪条命令、模板或规格（记录 D04-new-029）。在 D04-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-029）。
2. **输入与上下文。** 为「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」收集证据时优先给路径、章节号与版本：Copilot CLI 文档为主来源，命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认… 作为核对字段与反例来源。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-029） 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 GitHub Copilot CLI 的hooks 与自定义命令（工具调用前后门禁…」直接相关的片段。对于 D04-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-029）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…；限制：上下文包含当前仓库… 与命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；…；权限：默认对写文件与执行命令请求确认…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-new-029）。涉及 GitHub Copilot CLI（终端编码代理 · GitHub） 的运行环境与版本前提（2026-12 当前公开版；视角事实核验）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-029）。在 D04-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-029）。
4. **执行与步骤。** 落地「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」时先运行 `copilot --version` 记录当前状态，再按单变量原则修改；每次修改后用 `copilot --version` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」的结果。在 D04-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-029）。
5. **验证与证据。** 验收证据必须覆盖 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `copilot --version` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-new-029）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」的遗留清单中跟踪到关闭；证据存放位置统一。对于 D04-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-029）。
6. **风险与反例。** 在「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」中最容易踩的坑是默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D04-new-029）。在 D04-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-029）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「GitHub Copilot CLI hooks 与自定义命令实战：配置、权限与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。成本口径同步记录：预算口径：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-029）。对于 D04-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-029）。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-029） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。换芯片、模型或工具版本时，先重跑 `copilot --version` 与关键样例，对比 GitHub Copilot CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-029） 是否退化，再决定是否迁移并更新来源日期。在 D04-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-029）。

## 工具事实核验表（D04-new-029）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | GitHub Copilot CLI · 终端编码代理 · GitHub · 记录 D04-new-029 |
| 定价档位与计费单位 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（记录 D04-new-029） |
| 许可与分发 | 专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（记录 D04-new-029） |
| 数据留存/训练条款 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-new-029） |
| 上下文窗口与限制 | 上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（记录 D04-new-029） |
| 可用平台与模型 | macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（记录 D04-new-029） |
| CLI/配置命令实例 | `copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（记录 D04-new-029） |
| 权限/沙箱能力 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（记录 D04-new-029） |
| 补充事实与适用版本 | 支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。适用版本：2026-12 当前公开版（记录 D04-new-029） |
| 官方来源与核验日期 | [Copilot CLI 文档](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)；[Copilot 定价](https://github.com/features/copilot/plans)；核验日期：2026-12-16（记录 D04-new-029） |

## 实战示例与命令（D04-new-029）

```bash
#  D04 事实核验与门禁示例（记录 D04-new-029）
# 工具：GitHub Copilot CLI（终端编码代理 / GitHub）
# 适用版本：2026-12 当前公开版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
copilot --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool…
copilot --version | tee /tmp/r03_D04-new-029.log
# 4) 记录价格/许可/数据条款核对：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量…
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli
```

- 针对「GitHub Copilot CLI hooks 与自定义命令实战…」的落地顺序：先核对 Copilot CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-029）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-029）。

## 核验维度与判定表（D04-new-029）

| 维度 | 「GitHub Copilot CLI hooks…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 GitHub Copilot CLI 处理 GitHub Copilot CLI（终端编码代理 · GitHub） 的 hooks 与自定义命令 | 官方文档：Copilot CLI 文档 | 适用版本 2026-12 当前公开版 |
| 权限与沙箱 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过… | settings/规则文件/审批记录 | 记录 D04-new-029 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 | 记录 D04-new-029 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 GitHub Copilot CLI hooks…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 记录与判定表（D04-new-029）

| 检查维度 | 「GitHub Copilot CLI hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-029） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-029） |
| 执行复现 | `copilot --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-029） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-new-029 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-029 |

## 误区对照（D04-new-029）

1. **误区（D04-new-029）：** 在「GitHub Copilot CLI hooks 与自定义命令实战…」中把「围绕 GitHub Copilot CLI 的hooks 与自定义命令…」当成口号，没有写成可执行验收标准（D04-new-029）；**纠正：** 改写为运行 `copilot --version` 并通过 GitHub Copilot CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-029）：** 处理「GitHub Copilot CLI hooks 与自定义命令实战…」时忽略默认对写文件与执行命令请求确认；--allow-all-tools… 的触发条件，只按顺利路径测试（D04-new-029）；**纠正：** 为 D04-new-029 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-029）：** 撰写「GitHub Copilot CLI hooks 与自定义命令实战…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-new-029）；**纠正：** 回到 D04-new-029 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-029）：** 推进「GitHub Copilot CLI hooks 与自定义命令实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-029）；**纠正：** 对 D04-new-029 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-029）：** 交付「GitHub Copilot CLI hooks 与自定义命令实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-029）；**纠正：** 为 D04-new-029 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D04-new-029）

- [ ] 已写明「GitHub Copilot CLI hooks 与自定义命令实战：配置…」的范围、禁止项与完成定义（D04-new-029）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-029）
- [ ] 已确认关键参数价格口径：随 Copilot Pro/Pro+/Business/Enterprise… 与 GitHub Copilot CLI（终端编码代理 · GitHub… 实际版本一致（D04-new-029）
- [ ] 已运行 `copilot --version` 并保存输出、退出码或波形/日志证据（D04-new-029）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tools… 准备失败注入或反例检查（D04-new-029）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-029）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-029）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-029）

## 延伸阅读（D04-new-029）

- 配套深化页：[r03-deepen-029-tool-17-hooks-noninteractive-fail.md](r03-deepen-029-tool-17-hooks-noninteractive-fail.md)
- 同模块关联：[r03-049-tool-09-config.md](r03-049-tool-09-config.md)（记录 D04-new-029）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-029）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-029）

## 来源（D04-new-029）

以下来源用于「GitHub Copilot CLI hooks…」口径核对（记录 D04-new-029），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）

---

**上一篇**：[GitHub Copilot CLI 多文件编辑与冲突实战：配置、权限与验收](./r03-028-tool-05-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 团队落地与选型实战：配置、权限与验收](./r03-030-tool-05-rollout.md)
