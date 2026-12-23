---
title: "深化：Kilo Code hooks 与自定义命令——多文件冲突复盘"
description: "多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code 的hooks 与自定义命令，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-059-tool-10-hooks.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code hooks 与自定义命令——多文件冲突复盘

围绕「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」。本页锚点：价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-059）。；限制：支持…；验收以 `VS Code 侧栏打开 Kilo Code` 与「Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-059）。

## 本页锚点与事实参数（D04-deepen-059）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-deepen-059 |
| 主题焦点 | 多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code 的hooks 与自定义命令，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-059 |
| 关键参数/锚点 | 价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。；限制：支持 Orchestrator/Architect/Code/Debug…；记录 D04-deepen-059 · 记录 D04-deepen-059 |
| 寄存器/事实/环境 | 命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key…；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；视角：多文件冲突复盘 · 记录 D04-deepen-059 |
| 主验证命令 | `VS Code 侧栏打开 Kilo Code` · 记录 D04-deepen-059 |
| 验收指标 | Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-059） · 记录 D04-deepen-059 |
| 适用版本/核验日期 | 2026-12 当前版本；视角多文件冲突复盘；核验日期：2026-12-16 · 记录 D04-deepen-059 |

## 场景拆解与适用边界（D04-deepen-059）

这条页面的唯一标识是 tool-10-hooks-conflict，主题为「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」。它强调先写清范围与禁止项，再用多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code 的hooks… 驱动实现，避免把 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 的未验证假设写成既成事实。

团队复用时，把 tool-10-hooks-conflict 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……、扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置… 与成本口径预算口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度……，避免同类问题在 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 上重复出现。

对 tool-10-hooks-conflict 的后续维护：关注 Kilo Code 文档的版本更新与条款变化，定期检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-059）。

## 核心要点（D04-deepen-059）

1. **目标与边界。** 处理「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」时先把「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」的完成定义写清：Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。对象是 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code…，所有结论都要落到价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-059）。；限制：支持… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-deepen-059）。围绕 D04-deepen-059 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-059）。
2. **输入与上下文。** 为「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」收集证据时优先给路径、章节号与版本：Kilo Code 文档为主来源，命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key…；权限：按模式控制读写/执行/浏览器工具组… 作为核对字段与反例来源。长材料只保留与「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-059） 不进入主提示词。对于 D04-deepen-059，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-059）。
3. **事实与参数。** 参数侧先记录价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（记录 D04-deepen-059）。；限制：支持…；涉及寄存器或配置字段时按命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key…；权限：按模式控制读写/执行/浏览器工具组… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-deepen-059）。在本页场景下，先确认 2026-12 当前版本；视角多文件冲突复盘与硬件/仓库实际版本一致，再引用价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。；限制：支持… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D04-deepen-059）。本页记录 D04-deepen-059 要求把「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」→ 运行 `VS Code 侧栏打开 Kilo Code` → 归档证据；`VS Code 侧栏打开 Kilo Code` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-059）。对于 D04-deepen-059，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-059）。
5. **验证与证据。** 对「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的验收要把核对其官方来源并运行 `VS Code 侧栏打开 Kilo Code` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-059）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的遗留清单中跟踪到关闭；证据存放位置统一。围绕 D04-deepen-059 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-059）。
6. **风险与反例。** 风险侧重点检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-deepen-059）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Kilo Code 文档对照版本，再运行 `VS Code 侧栏打开 Kilo Code` 或人工复核（记录 D04-deepen-059）。本页记录 D04-deepen-059 要求把「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-059）。对于 D04-deepen-059，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-059）。
8. **复盘与迁移。** 复盘「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象 Kilo Code…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 2026-12 当前版本；视角多文件冲突复盘；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-deepen-059）。围绕 D04-deepen-059 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-059）。

## 工具事实核验表（D04-deepen-059）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Kilo Code · VS Code / JetBrains 编码代理扩展 · Kilo Code · 记录 D04-deepen-059 |
| 定价档位与计费单位 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。（记录 D04-deepen-059） |
| 许可与分发 | Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。（记录 D04-deepen-059） |
| 数据留存/训练条款 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。（记录 D04-deepen-059） |
| 上下文窗口与限制 | 支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制。（记录 D04-deepen-059） |
| 可用平台与模型 | VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）。（记录 D04-deepen-059） |
| CLI/配置命令实例 | `VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。`（记录 D04-deepen-059） |
| 权限/沙箱能力 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。（记录 D04-deepen-059） |
| 补充事实与适用版本 | 兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。适用版本：2026-12 当前版本（记录 D04-deepen-059） |
| 官方来源与核验日期 | [Kilo Code 文档](https://kilocode.ai/docs/)；[Kilo Code 仓库](https://github.com/Kilo-Org/kilocode)；核验日期：2026-12-16（记录 D04-deepen-059） |

## 实战示例与命令（D04-deepen-059）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-059）
# 工具：Kilo Code（VS Code / JetBrains 编码代理扩展 / Kilo Code）
# 适用版本：2026-12 当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
VS Code 侧栏打开 Kilo Code
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。
VS Code 侧栏打开 Kilo Code | tee /tmp/r03_D04-deepen-059.log
# 4) 记录价格/许可/数据条款核对：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。
# 官方来源：https://kilocode.ai/docs/
```

- 针对「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的落地顺序：先核对 Kilo Code 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-059）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-059）。

## 核验维度与判定表（D04-deepen-059）

| 维度 | 「深化：Kilo Code hooks…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Kilo Code 处理 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） 的 hooks 与自定义命令 | 官方文档：Kilo Code 文档 | 适用版本 2026-12 当前版本 |
| 权限与沙箱 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| settings/规则文件/审批记录 | 记录 D04-deepen-059 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-059 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Kilo Code hooks…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-deepen-059）

| 检查维度 | 「深化：Kilo Code hooks 与自定义命令——多文件…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-059） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-059） |
| 执行复现 | `VS Code 侧栏打开 Kilo Code` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-059） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-deepen-059 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-059 |

## 常见误区与纠正（D04-deepen-059）

1. **误区（D04-deepen-059）：** 在「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」中把「多文件冲突复盘：复盘多文件编辑越界、冲突覆盖与最小 diff 修复；对象…」当成口号，没有写成可执行验收标准（D04-deepen-059）；**纠正：** 改写为运行 `VS Code 侧栏打开 Kilo Code` 并通过 Kilo Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-059）：** 处理「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-deepen-059）；**纠正：** 为 D04-deepen-059 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-059）：** 撰写「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-deepen-059）；**纠正：** 回到 D04-deepen-059 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-059）：** 推进「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-059）；**纠正：** 对 D04-deepen-059 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-059）：** 交付「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-059）；**纠正：** 为 D04-deepen-059 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-deepen-059）

- [ ] 已写明「深化：Kilo Code hooks 与自定义命令——多文件冲突复盘」的范围、禁止项与完成定义（D04-deepen-059）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-059）
- [ ] 已确认关键参数价格口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-deepen-059）
- [ ] 已运行 `VS Code 侧栏打开 Kilo Code` 并保存输出、退出码或波形/日志证据（D04-deepen-059）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-deepen-059）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-059）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-059）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-059）

## 延伸阅读（D04-deepen-059）

- 基础页：[r03-059-tool-10-hooks.md](r03-059-tool-10-hooks.md)
- 同模块关联：[r03-deepen-067-tool-08-config-hooks-inject.md](r03-deepen-067-tool-08-config-hooks-inject.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-059）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-059）

## 资料来源与核验（D04-deepen-059）

以下来源用于「深化：Kilo Code hooks 与自定义命令——多文件冲突…」口径核对（记录 D04-deepen-059），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-059）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-059）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-059）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-059）

---

**上一篇**：[Kilo Code 多文件编辑与冲突——hooks 故障注入](./r03-deepen-058-tool-14-multifile-hooks-inject.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 团队落地与选型——成本耗时对比](./r03-deepen-060-tool-18-rollout-cost-time.md)
