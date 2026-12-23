---
title: "「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 核验插件生态与扩展点：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡

围绕「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」。本页锚点：价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担…；限制…；验收以 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 与「Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位/计费单位…」为准（核验日期 2026-12-16，记录 D01-new-024）。

## 对象、参数与验收锚点（D01-new-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源） · 记录 D01-new-024 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 核验插件生态与扩展点：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单 · 记录 D01-new-024 |
| 关键参数/锚点 | 价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担…；限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @…；记录… · 记录 D01-new-024 |
| 寄存器/事实/环境 | 命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；视角：插件生态与扩展点 · 记录 D01-new-024 |
| 主验证命令 | `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` · 记录 D01-new-024 |
| 验收指标 | Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核… · 记录 D01-new-024 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；视角插件生态与扩展点；核验日期：2026-12-16 · 记录 D01-new-024 |

## 场景拆解与适用边界（D01-new-024）

页面 tool-24-plugin（D01-new-024）讨论的主题是「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」。实际落地时，把围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 写成任务卡与检查项，并让所有结论都能回到 avante.nvim 的当前版本与日期。

团队复用时，把 tool-24-plugin 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认……、插件将请求发往用户配置的 provider；Neovim 本身不做云端存储… 与成本口径预算口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API……，避免同类问题在 Neovim AI 插件（avante.nvim / CodeCompanion）… 上重复出现。

记录 D01-new-024 的复核提示：把 avante.nvim 的章节号、本地命令输出与失败样本放在同一证据目录；涉及围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 tool-24-plugin。

## 方法要点（8 条）（D01-new-024）

1. **目标与边界。** 「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」的目标不是堆叠术语，而是把「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」变成可复跑的动作、参数与证据，默认只改允许目录。在 Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… 上执行前先固定版本与基线：价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担…；限制：上下文由当前…，并在任务卡写明退出条件、责任人、证据位置与回滚方式。围绕 D01-new-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-new-024）。
2. **输入与上下文。** 为「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」收集证据时优先给路径、章节号与版本：avante.nvim 为主来源，命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入… 作为核对字段与反例来源。长材料只保留与「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D01-new-024） 不进入主提示词。对于 D01-new-024，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担…；限制：上下文由当前… 与命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16。涉及 Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… 的运行环境与版本前提（2026-12 社区当前稳定提交；视角插件生态与扩展点）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D01-new-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-024）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」→ 运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` → 归档证据；`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-new-024）。本页记录 D01-new-024 要求把「「Neovim AI 插件（avante.nvim / CodeCompanion…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」的验收要把核对其官方来源并运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 或按工具说明干跑… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D01-new-024）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D01-new-024）。围绕 D01-new-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-new-024）。
6. **风险与反例。** 在「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」中最容易踩的坑是编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 avante.nvim 对照版本，再运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 或人工复核。在 D01-new-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-024）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D01-new-024）。在 D01-new-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-024）。
8. **复盘与迁移。** 交付后在记录中写清「「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与扩展点核验：工具事实卡」的适用边界、围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 与关键样例，对比 Neovim AI 插件（avante.nvim / CodeCompanion） 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16… 是否退化，再决定是否迁移并更新来源日期。在 D01-new-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-024）。

## 工具事实核验表（D01-new-024）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Neovim AI 插件（avante.nvim / CodeCompanion） · Neovim 编辑器的 AI 插件生态 · 社区开源 · 记录 D01-new-024 |
| 定价档位与计费单位 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。（记录 D01-new-024） |
| 许可与分发 | 开源插件生态，许可证随插件仓库；无统一商业订阅。（记录 D01-new-024） |
| 数据留存/训练条款 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。（记录 D01-new-024） |
| 上下文窗口与限制 | 上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒。（记录 D01-new-024） |
| 可用平台与模型 | Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider。（记录 D01-new-024） |
| CLI/配置命令实例 | `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat、:CodeCompanionActions；配置用 init.lua。`（记录 D01-new-024） |
| 权限/沙箱能力 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。（记录 D01-new-024） |
| 补充事实与适用版本 | 适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理。适用版本：2026-12 社区当前稳定提交（记录 D01-new-024） |
| 官方来源与核验日期 | [avante.nvim](https://github.com/yetone/avante.nvim)；[CodeCompanion.nvim](https://github.com/olimorris/codecompanion.nvim)；核验日期：2026-12-16（记录 D01-new-024） |

## 实战示例与命令（D01-new-024）

```bash
#  D01 事实核验与门禁示例（记录 D01-new-024）
# 工具：Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 / 社区开源）
# 适用版本：2026-12 社区当前稳定提交；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit | tee /tmp/r03_D01-new-024.log
# 4) 记录价格/许可/数据条款核对：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。
# 官方来源：https://github.com/yetone/avante.nvim
```

- 针对「「Neovim AI 插件（avante.nvim /…」的落地顺序：先核对 avante.nvim 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D01-new-024）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D01-new-024）。

## 核验维度与判定表（D01-new-024）

| 维度 | 「「Neovim AI 插件（avante.nvim…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Neovim AI 插件（avante.nvim / CodeCompanion） 处理 Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源） 的插件生态与扩展点 | 官方文档：avante.nvim | 适用版本 2026-12 社区当前稳定提交 |
| 权限与沙箱 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| settings/规则文件/审批记录 | 记录 D01-new-024 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 | 记录 D01-new-024 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 「Neovim AI 插件（avante.nvim…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 风险与证据矩阵（D01-new-024）

| 检查维度 | 「「Neovim AI 插件（avante.nvim /…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-024） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-024） |
| 执行复现 | `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-024） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D01-new-024 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-024 |

## 常见误区（D01-new-024）

1. **误区（D01-new-024）：** 在「「Neovim AI 插件（avante.nvim /…」中把「围绕 Neovim AI 插件（avante.nvim /…」当成口号，没有写成可执行验收标准（D01-new-024）；**纠正：** 改写为运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 并通过 Neovim AI 插件（avante.nvim / CodeCompanion）…，留档输出与未覆盖边界。
2. **误区（D01-new-024）：** 处理「「Neovim AI 插件（avante.nvim /…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D01-new-024）；**纠正：** 为 D01-new-024 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-024）：** 撰写「「Neovim AI 插件（avante.nvim /…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D01-new-024）；**纠正：** 回到 D01-new-024 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D01-new-024）：** 推进「「Neovim AI 插件（avante.nvim /…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-024）；**纠正：** 对 D01-new-024 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-024）：** 交付「「Neovim AI 插件（avante.nvim /…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-024）；**纠正：** 为 D01-new-024 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D01-new-024）

- [ ] 已写明「「Neovim AI 插件（avante.nvim /…」的范围、禁止项与完成定义（D01-new-024）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D01-new-024）
- [ ] 已确认关键参数价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D01-new-024）
- [ ] 已运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 并保存输出、退出码或波形/日志证据（D01-new-024）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D01-new-024）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-024）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-024）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-024）

## 关联阅读（D01-new-024）

- 配套深化页：[r03-deepen-024-tool-24-team.md](r03-deepen-024-tool-24-team.md)
- 同模块关联：[r03-003-tool-03-permission.md](r03-003-tool-03-permission.md)（记录 D01-new-024）
- 跨模块阅读 D04：[r03-001-tool-01-config.md](../d04-editor-cli-agents/r03-001-tool-01-config.md)（记录 D01-new-024）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-024）

## 资料来源（D01-new-024）

以下来源用于「「Neovim AI 插件（avante.nvim /…」口径核对（记录 D01-new-024），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-024）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-024）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-024）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-024）

---

**上一篇**：[「Zed」版本升级与行为变化核验：工具事实卡](./r03-023-tool-23-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验](./r03-025-tool-25-platform.md)
