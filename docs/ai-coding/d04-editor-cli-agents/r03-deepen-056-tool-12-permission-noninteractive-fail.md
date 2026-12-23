---
title: "深化：Kilo Code 权限与沙箱——非交互失败回退"
description: "非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code 的权限与沙箱，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-056-tool-10-permission.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 权限与沙箱——非交互失败回退

面对「深化：Kilo Code 权限与沙箱——非交互失败回退」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code 的权限与沙箱…」展开。本页锚点：价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-056）。；限制：支持…；验收以 `VS Code 侧栏打开 Kilo Code` 与「Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-056）。

## 本页锚点与事实参数（D04-deepen-056）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-deepen-056 |
| 主题焦点 | 非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code 的权限与沙箱，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-056 |
| 关键参数/锚点 | 价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。；限制：支持 Orchestrator/Architect/Code/Debug…；记录 D04-deepen-056 · 记录 D04-deepen-056 |
| 寄存器/事实/环境 | 命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key…；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；视角：非交互失败回退 · 记录 D04-deepen-056 |
| 主验证命令 | `VS Code 侧栏打开 Kilo Code` · 记录 D04-deepen-056 |
| 验收指标 | Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-056） · 记录 D04-deepen-056 |
| 适用版本/核验日期 | 2026-12 当前版本；视角非交互失败回退；核验日期：2026-12-16 · 记录 D04-deepen-056 |

## 场景拆解与适用边界（D04-deepen-056）

这条页面的唯一标识是 tool-10-permission-noninteractive-fail，主题为「深化：Kilo Code 权限与沙箱——非交互失败回退」。它强调先写清范围与禁止项，再用非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code 的权限与沙箱… 驱动实现，避免把 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 的未验证假设写成既成事实。

团队复用时，把 tool-10-permission-noninteractive-fail 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……、扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置… 与成本口径预算口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度……，避免同类问题在 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 上重复出现。

记录 D04-deepen-056 的复核提示：把 Kilo Code 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code 的权限与沙箱… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 tool-10-permission-noninteractive-fail。

## 核心要点（D04-deepen-056）

1. **目标与边界。** 处理「深化：Kilo Code 权限与沙箱——非交互失败回退」时先把「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code…」的完成定义写清：Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。在 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… 上执行前先固定版本与基线：价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-056）。；限制：支持…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-deepen-056）。围绕 D04-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-056）。
2. **输入与上下文。** 上下文从 Kilo Code 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-deepen-056）。长材料只保留与「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-056） 不进入主提示词。围绕 D04-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-056）。
3. **事实与参数。** 关键事实以价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-056）。；限制：支持… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-deepen-056）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-deepen-056。对于 D04-deepen-056，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-056）。
4. **执行与步骤。** 执行按小步推进：先用 `VS Code 侧栏打开 Kilo Code` 建立基线，再完成「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code…」的最小改动，每一步运行 `VS Code 侧栏打开 Kilo Code` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Kilo Code 的VS Code / JetBrains 编码代理扩展选型、配置、权限与验收·非交互失败回退」的原始目标重新拆分。在 D04-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-056）。
5. **验证与证据。** 验证侧以 `VS Code 侧栏打开 Kilo Code` 为主命令，记录 Kilo Code 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-056），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-056）。在 D04-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-056）。
6. **风险与反例。** 最常见失误是把按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 当成小问题跳过，结果在 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-deepen-056）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Kilo Code 文档对照版本，再运行 `VS Code 侧栏打开 Kilo Code` 或人工复核（记录 D04-deepen-056）。围绕 D04-deepen-056 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-056）。
7. **权限、合规与成本。** 执行「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：预算口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-056）。在 D04-deepen-056 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-056）。
8. **复盘与迁移。** 复盘「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo Code…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 2026-12 当前版本；视角非交互失败回退；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-deepen-056）。对于 D04-deepen-056，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-056）。

## 工具事实核验表（D04-deepen-056）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Kilo Code · VS Code / JetBrains 编码代理扩展 · Kilo Code · 记录 D04-deepen-056 |
| 定价档位与计费单位 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。（记录 D04-deepen-056） |
| 许可与分发 | Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。（记录 D04-deepen-056） |
| 数据留存/训练条款 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。（记录 D04-deepen-056） |
| 上下文窗口与限制 | 支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。（记录 D04-deepen-056） |
| 可用平台与模型 | VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）。（记录 D04-deepen-056） |
| CLI/配置命令实例 | `VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。`（记录 D04-deepen-056） |
| 权限/沙箱能力 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（记录 D04-deepen-056） |
| 补充事实与适用版本 | 兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。适用版本：2026-12 当前版本（记录 D04-deepen-056） |
| 官方来源与核验日期 | [Kilo Code 文档](https://kilocode.ai/docs/)；[Kilo Code 仓库](https://github.com/Kilo-Org/kilocode)；核验日期：2026-12-16（记录 D04-deepen-056） |

## 实战示例与命令（D04-deepen-056）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-056）
# 工具：Kilo Code（VS Code / JetBrains 编码代理扩展 / Kilo Code）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
VS Code 侧栏打开 Kilo Code
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。
VS Code 侧栏打开 Kilo Code | tee /tmp/r03_D04-deepen-056.log
# 4) 记录价格/许可/数据条款核对：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。
# 官方来源：https://kilocode.ai/docs/
```

- 针对「深化：Kilo Code 权限与沙箱——非交互失败回退」的落地顺序：先核对 Kilo Code 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-056）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-056）。

## 核验维度与判定表（D04-deepen-056）

| 维度 | 「深化：Kilo Code 权限与沙箱——非交互失败回…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Kilo Code 处理 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） 的权限与沙箱 | 官方文档：Kilo Code 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| settings/规则文件/审批记录 | 记录 D04-deepen-056 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-056 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Kilo Code 权限与沙箱——非交互失败回…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-deepen-056）

| 检查维度 | 「深化：Kilo Code 权限与沙箱——非交互失败回退」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-056） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-056） |
| 执行复现 | `VS Code 侧栏打开 Kilo Code` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-056） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-deepen-056 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-056 |

## 常见误区与纠正（D04-deepen-056）

1. **误区（D04-deepen-056）：** 在「深化：Kilo Code 权限与沙箱——非交互失败回退」中把「非交互失败回退：验证超时、非零退出码、预算耗尽与半成品回滚；对象 Kilo…」当成口号，没有写成可执行验收标准（D04-deepen-056）；**纠正：** 改写为运行 `VS Code 侧栏打开 Kilo Code` 并通过 Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-056）：** 处理「深化：Kilo Code 权限与沙箱——非交互失败回退」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-deepen-056）；**纠正：** 为 D04-deepen-056 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-056）：** 撰写「深化：Kilo Code 权限与沙箱——非交互失败回退」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-deepen-056）；**纠正：** 回到 D04-deepen-056 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-056）：** 推进「深化：Kilo Code 权限与沙箱——非交互失败回退」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-056）；**纠正：** 对 D04-deepen-056 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-056）：** 交付「深化：Kilo Code 权限与沙箱——非交互失败回退」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-056）；**纠正：** 为 D04-deepen-056 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-deepen-056）

- [ ] 已写明「深化：Kilo Code 权限与沙箱——非交互失败回退」的范围、禁止项与完成定义（D04-deepen-056）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-056）
- [ ] 已确认关键参数价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-deepen-056）
- [ ] 已运行 `VS Code 侧栏打开 Kilo Code` 并保存输出、退出码或波形/日志证据（D04-deepen-056）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-deepen-056）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-056）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-056）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-056）

## 延伸阅读（D04-deepen-056）

- 基础页：[r03-056-tool-10-permission.md](r03-056-tool-10-permission.md)
- 同模块关联：[r03-deepen-058-tool-14-multifile-hooks-inject.md](r03-deepen-058-tool-14-multifile-hooks-inject.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-056）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-056）

## 资料来源与核验（D04-deepen-056）

以下来源用于「深化：Kilo Code 权限与沙箱——非交互失败回退」口径核对（记录 D04-deepen-056），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-056）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-056）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-056）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-056）

---

**上一篇**：[Kilo Code 配置文件与规则——权限边界实测](./r03-deepen-055-tool-11-config-perm-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 非交互批量模式——配置优先级排查](./r03-deepen-057-tool-13-noninteractive-config-precedence.md)
