---
title: "深化：Aider 权限与沙箱——团队准入清单"
description: "团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-062-tool-11-permission.md"
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Aider 权限与沙箱——团队准入清单

「深化：Aider 权限与沙箱——团队准入清单」面向需要交付结果的读者：读完应能说清对象 Aider（终端结对编程 CLI · Aider）、关键参数与如何证明结果正确。本页锚点：价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以…；验收以 `pipx install aider-chat` 与「Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-062）。

## 事实锚点（D04-deepen-062）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（终端结对编程 CLI · Aider） · 记录 D04-deepen-062 |
| 主题焦点 | 团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-062 |
| 关键参数/锚点 | 价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add…；记录… · 记录 D04-deepen-062 |
| 寄存器/事实/环境 | 命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；视角：团队准入清单 · 记录 D04-deepen-062 |
| 主验证命令 | `pipx install aider-chat` · 记录 D04-deepen-062 |
| 验收指标 | Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-062） · 记录 D04-deepen-062 |
| 适用版本/核验日期 | 2026-12 当前版本；视角团队准入清单；核验日期：2026-12-16 · 记录 D04-deepen-062 |

## 场景拆解与适用边界（D04-deepen-062）

以 tool-11-permission-team-gate 为检索标识的这篇页面聚焦「深化：Aider 权限与沙箱——团队准入清单」。读者应先看对象 Aider（终端结对编程 CLI · Aider） 与验收命令 pipx install aider-chat，再按团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱，补实测记录… 组织上下文，把每一步输出与官方文档章节一起归档。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D04-deepen-062）。对 Aider（终端结对编程 CLI · Aider） 而言，特别要检查默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 与本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D04-deepen-062）。

对 tool-11-permission-team-gate 的后续维护：关注 Aider 文档的版本更新与条款变化，定期检查默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-062）。

## 实践要点速览（D04-deepen-062）

1. **目标与边界。** 围绕「深化：Aider 权限与沙箱——团队准入清单」，本页把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 Aider 的终端结对编程 CLI选型、配置、权限与验收·团队准入清单，不顺手改写无关模块。对象是 Aider（终端结对编程 CLI · Aider），所有结论都要落到价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以 git 仓库为上下文… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-deepen-062）。本页记录 D04-deepen-062 要求把「深化：Aider 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 Aider 文档的版本/章节/访问记录，以及命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-deepen-062）。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-062） 应裁剪或摘要成带路径的索引；长材料只保留与「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」直接相关的片段。本页记录 D04-deepen-062 要求把「深化：Aider 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以 git 仓库为上下文… 与命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-062）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-deepen-062。在 D04-deepen-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-062）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」→ 运行 `pipx install aider-chat` → 归档证据；`pipx install aider-chat` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-062）。在 D04-deepen-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-062）。
5. **验证与证据。** 对「深化：Aider 权限与沙箱——团队准入清单」的验收要把核对其官方来源并运行 `pipx install aider-chat` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-062）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-062）。在 D04-deepen-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-062）。
6. **风险与反例。** 最常见失误是把默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 当成小问题跳过，结果在 Aider（终端结对编程 CLI · Aider） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-deepen-062）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」补一条回归用例。对于 D04-deepen-062，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：预算口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-062）。本页记录 D04-deepen-062 要求把「深化：Aider 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider 的权限与沙箱…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。在 D04-deepen-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-062）。

## 工具事实核验表（D04-deepen-062）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Aider · 终端结对编程 CLI · Aider · 记录 D04-deepen-062 |
| 定价档位与计费单位 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider 每百万 token 计费。（记录 D04-deepen-062） |
| 许可与分发 | Apache-2.0 开源（Aider-AI/aider 仓库为准）。（记录 D04-deepen-062） |
| 数据留存/训练条款 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D04-deepen-062） |
| 上下文窗口与限制 | 以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制。（记录 D04-deepen-062） |
| 可用平台与模型 | macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交。（记录 D04-deepen-062） |
| CLI/配置命令实例 | `pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件；--read-only 只读模式。`（记录 D04-deepen-062） |
| 权限/沙箱能力 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。（记录 D04-deepen-062） |
| 补充事实与适用版本 | --read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与 .aiderignore。适用版本：2026-12 当前版本（记录 D04-deepen-062） |
| 官方来源与核验日期 | [Aider 文档](https://aider.chat/docs/)；[Aider 仓库](https://github.com/Aider-AI/aider)；核验日期：2026-12-16（记录 D04-deepen-062） |

## 实战示例与命令（D04-deepen-062）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-062）
# 工具：Aider（终端结对编程 CLI / Aider）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
pipx install aider-chat
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。
pipx install aider-chat | tee /tmp/r03_D04-deepen-062.log
# 4) 记录价格/许可/数据条款核对：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic…
# 官方来源：https://aider.chat/docs/
```

- 针对「深化：Aider 权限与沙箱——团队准入清单」的落地顺序：先核对 Aider 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-062）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-062）。

## 核验维度与判定表（D04-deepen-062）

| 维度 | 「深化：Aider 权限与沙箱——团队准入清单」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Aider 处理 Aider（终端结对编程 CLI · Aider） 的权限与沙箱 | 官方文档：Aider 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持… | settings/规则文件/审批记录 | 记录 D04-deepen-062 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-062 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Aider 权限与沙箱——团队准入清单） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 核验对照表（D04-deepen-062）

| 检查维度 | 「深化：Aider 权限与沙箱——团队准入清单」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-062） |
| 事实来源 | 是否标注 Aider 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-062） |
| 执行复现 | `pipx install aider-chat` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-062） |
| 风险样例 | 是否覆盖默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… | 反例、日志或测试用例 | 记录 D04-deepen-062 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-062 |

## 典型失败与纠正（D04-deepen-062）

1. **误区（D04-deepen-062）：** 在「深化：Aider 权限与沙箱——团队准入清单」中把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Aider…」当成口号，没有写成可执行验收标准（D04-deepen-062）；**纠正：** 改写为运行 `pipx install aider-chat` 并通过 Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…，留档输出与未覆盖边界。
2. **误区（D04-deepen-062）：** 处理「深化：Aider 权限与沙箱——团队准入清单」时忽略默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 的触发条件，只按顺利路径测试（D04-deepen-062）；**纠正：** 为 D04-deepen-062 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-062）：** 撰写「深化：Aider 权限与沙箱——团队准入清单」时引用未标版本的二手资料或模型自造参数，替代 Aider 文档（D04-deepen-062）；**纠正：** 回到 D04-deepen-062 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-062）：** 推进「深化：Aider 权限与沙箱——团队准入清单」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-062）；**纠正：** 对 D04-deepen-062 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-062）：** 交付「深化：Aider 权限与沙箱——团队准入清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-062）；**纠正：** 为 D04-deepen-062 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D04-deepen-062）

- [ ] 已写明「深化：Aider 权限与沙箱——团队准入清单」的范围、禁止项与完成定义（D04-deepen-062）
- [ ] 已核对 Aider 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-062）
- [ ] 已确认关键参数价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担… 与 Aider（终端结对编程 CLI · Aider） 实际版本一致（D04-deepen-062）
- [ ] 已运行 `pipx install aider-chat` 并保存输出、退出码或波形/日志证据（D04-deepen-062）
- [ ] 已为默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 准备失败注入或反例检查（D04-deepen-062）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-062）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-062）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-062）

## 延伸与互链（D04-deepen-062）

- 基础页：[r03-062-tool-11-permission.md](r03-062-tool-11-permission.md)
- 同模块关联：[r03-deepen-076-tool-01-multifile-hooks-inject.md](r03-deepen-076-tool-01-multifile-hooks-inject.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-062）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-062）

## 参考来源（D04-deepen-062）

以下来源用于「深化：Aider 权限与沙箱——团队准入清单」口径核对（记录 D04-deepen-062），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）

---

**上一篇**：[Aider 配置文件与规则——沙箱逃逸检查](./r03-deepen-061-tool-01-config-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 非交互批量模式——替代工具迁移](./r03-deepen-063-tool-04-noninteractive-migrate.md)
