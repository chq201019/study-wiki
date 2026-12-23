---
title: "深化：Aider hooks 与自定义命令——非交互失败回退"
description: "非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks 与自定义命令，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-065-tool-11-hooks.md"
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Aider hooks 与自定义命令——非交互失败回退

本页从工程落地角度处理「深化：Aider hooks 与自定义命令——非交互失败回退」，重点是把「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks 与自定义命令…」变成可验证的动作、参数与证据，覆盖 Aider（终端结对编程 CLI · Aider）。本页锚点：价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以…；验收以 `pipx install aider-chat` 与「Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-065）。

## 输入与约束锚点（D04-deepen-065）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（终端结对编程 CLI · Aider） · 记录 D04-deepen-065 |
| 主题焦点 | 非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks 与自定义命令，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-065 |
| 关键参数/锚点 | 价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add…；记录… · 记录 D04-deepen-065 |
| 寄存器/事实/环境 | 命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always…；视角：非交互失败回退 · 记录 D04-deepen-065 |
| 主验证命令 | `pipx install aider-chat` · 记录 D04-deepen-065 |
| 验收指标 | Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-065） · 记录 D04-deepen-065 |
| 适用版本/核验日期 | 2026-12 当前版本；视角非交互失败回退；核验日期：2026-12-16 · 记录 D04-deepen-065 |

## 场景拆解与适用边界（D04-deepen-065）

以 tool-11-hooks-noninteractive-fail 为检索标识的这篇页面聚焦「深化：Aider hooks 与自定义命令——非交互失败回退」。读者应先看对象 Aider（终端结对编程 CLI · Aider） 与验收命令 pipx install aider-chat，再按非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks 与自定义命令… 组织上下文，把每一步输出与官方文档章节一起归档。

本页 tool-11-hooks-noninteractive-fail 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks 与自定义命令… 的寄存器、时序或电气参数必须回到 Aider 文档核对并标注验证方式（记录 D04-deepen-065）。

场景补充（tool-11-hooks-noninteractive-fail）：对象为 Aider（终端结对编程 CLI · Aider），当前核验的版本与日期是 2026-12 当前版本；视角非交互失败回退。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-065）。

## 核心结论（D04-deepen-065）

1. **目标与边界。** 围绕「深化：Aider hooks 与自定义命令——非交互失败回退」，本页把「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 Aider 的终端结对编程 CLI选型、配置、权限与验收·非交互失败回退，不顺手改写无关模块。本页的适用对象为 Aider（终端结对编程 CLI · Aider），先对照 2026-12 当前版本；视角非交互失败回退确认前提，再决定采用哪条命令、模板或规格。围绕 D04-deepen-065 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
2. **输入与上下文。** 为「深化：Aider hooks 与自定义命令——非交互失败回退」收集证据时优先给路径、章节号与版本：Aider 文档为主来源，命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add… 作为核对字段与反例来源。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-065） 应裁剪或摘要成带路径的索引；长材料只保留与「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks…」直接相关的片段。在 D04-deepen-065 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-065）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI…；限制：以 git 仓库为上下文… 与命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add…；权限：默认只修改已完成 git 跟踪且被 /add…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-065）。涉及 Aider（终端结对编程 CLI · Aider） 的运行环境与版本前提（2026-12 当前版本；视角非交互失败回退）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D04-deepen-065 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-065）。
4. **执行与步骤。** 落地「深化：Aider hooks 与自定义命令——非交互失败回退」时先运行 `pipx install aider-chat` 记录当前状态，再按单变量原则修改；每次修改后用 `pipx install aider-chat` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-065）。本页记录 D04-deepen-065 要求把「深化：Aider hooks 与自定义命令——非交互失败回退」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `pipx install aider-chat` 为主命令，记录 Aider 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-065），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-065）。在 D04-deepen-065 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-065）。
6. **风险与反例。** 最常见失误是把默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 当成小问题跳过，结果在 Aider（终端结对编程 CLI · Aider） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-deepen-065）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks…」补一条回归用例。对于 D04-deepen-065，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-065）。
7. **权限、合规与成本。** 执行「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-065）。对于 D04-deepen-065，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-065）。
8. **复盘与迁移。** 交付后在记录中写清「深化：Aider hooks 与自定义命令——非交互失败回退」的适用边界、非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider 的hooks… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `pipx install aider-chat` 与关键样例，对比 Aider 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-065） 是否退化，再决定是否迁移并更新来源日期。对于 D04-deepen-065，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-065）。

## 工具事实核验表（D04-deepen-065）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Aider · 终端结对编程 CLI · Aider · 记录 D04-deepen-065 |
| 定价档位与计费单位 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider 每百万 token 计费。（记录 D04-deepen-065） |
| 许可与分发 | Apache-2.0 开源（Aider-AI/aider 仓库为准）。（记录 D04-deepen-065） |
| 数据留存/训练条款 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。（记录 D04-deepen-065） |
| 上下文窗口与限制 | 以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制。（记录 D04-deepen-065） |
| 可用平台与模型 | macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交。（记录 D04-deepen-065） |
| CLI/配置命令实例 | `pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件；--read-only 只读模式。`（记录 D04-deepen-065） |
| 权限/沙箱能力 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。（记录 D04-deepen-065） |
| 补充事实与适用版本 | --read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与 .aiderignore。适用版本：2026-12 当前版本（记录 D04-deepen-065） |
| 官方来源与核验日期 | [Aider 文档](https://aider.chat/docs/)；[Aider 仓库](https://github.com/Aider-AI/aider)；核验日期：2026-12-16（记录 D04-deepen-065） |

## 实战示例与命令（D04-deepen-065）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-065）
# 工具：Aider（终端结对编程 CLI / Aider）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
pipx install aider-chat
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。
pipx install aider-chat | tee /tmp/r03_D04-deepen-065.log
# 4) 记录价格/许可/数据条款核对：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic…
# 官方来源：https://aider.chat/docs/
```

- 针对「深化：Aider hooks 与自定义命令——非交互失败回退」的落地顺序：先核对 Aider 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-065）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-065）。

## 核验维度与判定表（D04-deepen-065）

| 维度 | 「深化：Aider hooks 与自定义命令——非交互…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Aider 处理 Aider（终端结对编程 CLI · Aider） 的 hooks 与自定义命令 | 官方文档：Aider 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持… | settings/规则文件/审批记录 | 记录 D04-deepen-065 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-065 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Aider hooks 与自定义命令——非交互…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 记录与判定表（D04-deepen-065）

| 检查维度 | 「深化：Aider hooks 与自定义命令——非交互失败回退」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-065） |
| 事实来源 | 是否标注 Aider 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-065） |
| 执行复现 | `pipx install aider-chat` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-065） |
| 风险样例 | 是否覆盖默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… | 反例、日志或测试用例 | 记录 D04-deepen-065 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-065 |

## 误区对照（D04-deepen-065）

1. **误区（D04-deepen-065）：** 在「深化：Aider hooks 与自定义命令——非交互失败回退」中把「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Aider…」当成口号，没有写成可执行验收标准（D04-deepen-065）；**纠正：** 改写为运行 `pipx install aider-chat` 并通过 Aider 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…，留档输出与未覆盖边界。
2. **误区（D04-deepen-065）：** 处理「深化：Aider hooks 与自定义命令——非交互失败回退」时忽略默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 的触发条件，只按顺利路径测试（D04-deepen-065）；**纠正：** 为 D04-deepen-065 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-065）：** 撰写「深化：Aider hooks 与自定义命令——非交互失败回退」时引用未标版本的二手资料或模型自造参数，替代 Aider 文档（D04-deepen-065）；**纠正：** 回到 D04-deepen-065 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-065）：** 推进「深化：Aider hooks 与自定义命令——非交互失败回退」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-065）；**纠正：** 对 D04-deepen-065 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-065）：** 交付「深化：Aider hooks 与自定义命令——非交互失败回退」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-065）；**纠正：** 为 D04-deepen-065 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D04-deepen-065）

- [ ] 已写明「深化：Aider hooks 与自定义命令——非交互失败回退」的范围、禁止项与完成定义（D04-deepen-065）
- [ ] 已核对 Aider 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-065）
- [ ] 已确认关键参数价格口径：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担… 与 Aider（终端结对编程 CLI · Aider） 实际版本一致（D04-deepen-065）
- [ ] 已运行 `pipx install aider-chat` 并保存输出、退出码或波形/日志证据（D04-deepen-065）
- [ ] 已为默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 准备失败注入或反例检查（D04-deepen-065）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-065）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-065）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-065）

## 延伸阅读（D04-deepen-065）

- 基础页：[r03-065-tool-11-hooks.md](r03-065-tool-11-hooks.md)
- 同模块关联：[r03-deepen-007-tool-08-config-sandbox-escape.md](r03-deepen-007-tool-08-config-sandbox-escape.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-065）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-065）

## 来源（D04-deepen-065）

以下来源用于「深化：Aider hooks 与自定义命令——非交互失败回退」口径核对（记录 D04-deepen-065），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）

---

**上一篇**：[Aider 多文件编辑与冲突——权限边界实测](./r03-deepen-064-tool-05-multifile-perm-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 团队落地与选型——配置优先级排查](./r03-deepen-066-tool-07-rollout-config-precedence.md)
