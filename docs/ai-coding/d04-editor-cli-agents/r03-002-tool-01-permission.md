---
title: "Claude Code 权限与沙箱实战：R03 配置、权限与验收"
description: "围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 多路复用器通道切换 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code 权限与沙箱实战：R03 配置、权限与验收

把「Claude Code 权限与沙箱实战：R03 配置、权限与验收」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制…；验收以 `claude --version` 与「Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-new-002）。

## 本页事实速查（D04-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-new-002 |
| 主题焦点 | 围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 I2C 多路复用器通道切换 任务 · 记录 D04-new-002 |
| 关键参数/锚点 | 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context…；记录 D04-new-002 · 记录 D04-new-002 |
| 寄存器/事实/环境 | 命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；视角：R03 事实核验 · 记录 D04-new-002 |
| 主验证命令 | `claude --version` · 记录 D04-new-002 |
| 验收指标 | Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-002） · 记录 D04-new-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-002 |

## 场景拆解与适用边界（D04-new-002）

在标识 tool-01-permission 的 R03 记录中，我们围绕「Claude Code 权限与沙箱实战：R03 配置、权限与验收」给出一条可复跑路径：先固定 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 的版本，再把 围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱… 拆成最小步骤，最后用证据表判断通过还是驳回。

团队复用时，把 tool-01-permission 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 默认逐次询问工具调用；--permission-mode plan 只读规划…、订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 与成本口径 预算口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200…；按任务记录调用量…，避免同类问题在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上重复出现。

对 tool-01-permission 的后续维护：关注 Claude Code 文档 的版本更新与条款变化，定期检查 默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-new-002）。

## 关键要点与操作口径（D04-new-002）

1. **目标与边界。** 「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的目标不是堆叠术语，而是把「围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上执行前先固定版本与基线：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-new-002）。 对于 D04-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-002）。
2. **输入与上下文。** 输入先准备 Claude Code 文档 的版本/章节/访问记录，以及 命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；权限：默认逐次询问工具调用… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-new-002）。 与本页无关的内容如 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-002） 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置…」直接相关的片段。 围绕 D04-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选… 与 命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；权限：默认逐次询问工具调用…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-new-002）。 涉及 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 的运行环境与版本前提（2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-002）。 本页记录 D04-new-002 要求把「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「Claude Code 权限与沙箱实战：R03 配置、权限与验收」时先运行 `claude --version` 记录当前状态，再按单变量原则修改；每次修改后用 `claude --version` 验证，失败则回到上一个可复现点。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Claude Code 的终端编码代理 / IDE 插件选型、配置、权限与验收」的原始目标重新拆分（记录 D04-new-002）。 对于 D04-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-002）。
5. **验证与证据。** 对「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的验收要把 核对其官方来源并运行 `claude --version` 或按工具说明干跑，记录输出版本与权限行为 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-002）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-new-002）。 在 D04-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-002）。
6. **风险与反例。** 在「Claude Code 权限与沙箱实战：R03 配置、权限与验收」中最容易踩的坑是 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json……；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置…」补一条回归用例。 对于 D04-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-002）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 数据侧注意：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms……；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-002）。 本页记录 D04-new-002 要求把「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的适用边界、围绕 Claude Code 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-new-002）。 在 D04-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-002）。

## 工具事实核验表（D04-new-002）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Claude Code · 终端编码代理 / IDE 插件 · Anthropic · 记录 D04-new-002 |
| 定价档位与计费单位 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费，缓存读写另计价。（记录 D04-new-002） |
| 许可与分发 | 专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（记录 D04-new-002） |
| 数据留存/训练条款 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（记录 D04-new-002） |
| 上下文窗口与限制 | 上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（记录 D04-new-002） |
| 可用平台与模型 | macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code/JetBrains 有插件。（记录 D04-new-002） |
| CLI/配置命令实例 | `claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（记录 D04-new-002） |
| 权限/沙箱能力 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用；系统级沙箱需容器或 OS 权限配合。（记录 D04-new-002） |
| 补充事实与适用版本 | 规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse/PostToolUse/Stop。 适用版本：2026-12 当前稳定 CLI 与模型系列（记录 D04-new-002） |
| 官方来源与核验日期 | [Claude Code 文档](https://docs.anthropic.com/en/docs/claude-code/overview)；[Anthropic 定价](https://www.anthropic.com/pricing)；核验日期：2026-12-16（记录 D04-new-002） |

## 实战示例与命令（D04-new-002）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-002）
# 工具：Claude Code（终端编码代理 / IDE 插件 / Anthropic）
# 适用版本：2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
claude --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…
claude --version | tee /tmp/r03_D04-new-002.log
# 4) 记录价格/许可/数据条款核对：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise…
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview
```

- 针对「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的落地顺序：先核对 Claude Code 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-002）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-002）。

## 核验维度与判定表（D04-new-002）

| 维度 | 「Claude Code 权限与沙箱实战：R03 配置…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Claude Code 处理 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 的 权限与沙箱 | 官方文档：Claude Code 文档 | 适用版本 2026-12 当前稳定 CLI 与模型系列 |
| 权限与沙箱 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单… | settings/规则文件/审批记录 | 记录 D04-new-002 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签… | 隐私条款/DPA/脱敏清单 | 记录 D04-new-002 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 Claude Code 权限与沙箱实战：R03 配置…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 检查维度对照表（D04-new-002）

| 检查维度 | 「Claude Code 权限与沙箱实战：R03 配置…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-002） |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-002） |
| 执行复现 | `claude --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-002） |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-002 |

## 反模式与修正（D04-new-002）

1. **误区（D04-new-002）：** 在「Claude Code 权限与沙箱实战：R03 配置、权限与验收」中把「围绕 Claude Code 的权限与沙箱（审批档位、命令白名单…」当成口号，没有写成可执行验收标准（D04-new-002）；**纠正：** 改写为运行 `claude --version` 并通过 Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-002）：** 处理「Claude Code 权限与沙箱实战：R03 配置、权限与验收」时忽略 默认逐次询问工具调用；--permission-mode plan… 的触发条件，只按顺利路径测试（D04-new-002）；**纠正：** 为 D04-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-002）：** 撰写「Claude Code 权限与沙箱实战：R03 配置、权限与验收」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-new-002）；**纠正：** 回到 D04-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-002）：** 推进「Claude Code 权限与沙箱实战：R03 配置、权限与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-002）；**纠正：** 对 D04-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-002）：** 交付「Claude Code 权限与沙箱实战：R03 配置、权限与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-002）；**纠正：** 为 D04-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D04-new-002）

- [ ] 已写明「Claude Code 权限与沙箱实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-002）
- [ ] 已核对 Claude Code 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-002）
- [ ] 已确认关键参数 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-new-002）
- [ ] 已运行 `claude --version` 并保存输出、退出码或波形/日志证据（D04-new-002）
- [ ] 已为 默认逐次询问工具调用；--permission-mode plan… 准备失败注入或反例检查（D04-new-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-002）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-002）

## 相关页面与深化（D04-new-002）

- R03 配套深化页：[r03-deepen-002-tool-02-permission-noninteractive-fail.md](r03-deepen-002-tool-02-permission-noninteractive-fail.md)
- 同模块关联：[r03-057-tool-10-noninteractive.md](r03-057-tool-10-noninteractive.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-002）

## 来源核验（D04-new-002）

以下来源用于「Claude Code 权限与沙箱实战：R03 配置、权限与验收」口径核对（记录 D04-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
