---
title: "Claude Code hooks 与自定义命令实战：R03 配置、权限与验收"
description: "围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI 显示屏初始化与时序 任务（第2层 R03，核验日期 2026-12-16）。"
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

# Claude Code hooks 与自定义命令实战：R03 配置、权限与验收

把「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制…；验收以 `claude --version` 与「Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-new-005）。

## 本页锚点与事实参数（D04-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-new-005 |
| 主题焦点 | 围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI 显示屏初始化与时序 任务 · 记录 D04-new-005 |
| 关键参数/锚点 | 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context…；记录 D04-new-005 · 记录 D04-new-005 |
| 寄存器/事实/环境 | 命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；视角：R03 事实核验 · 记录 D04-new-005 |
| 主验证命令 | `claude --version` · 记录 D04-new-005 |
| 验收指标 | Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-005） · 记录 D04-new-005 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-005 |

## 场景拆解与适用边界（D04-new-005）

页面 tool-01-hooks（D04-new-005）讨论的主题是「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」。实际落地时，把 围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置… 写成任务卡与检查项，并让所有结论都能回到 Claude Code 文档 的当前版本与日期。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D04-new-005）。对 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 而言，特别要检查 默认逐次询问工具调用；--permission-mode plan 只读规划… 与 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D04-new-005）。

对 tool-01-hooks 的后续维护：关注 Claude Code 文档 的版本更新与条款变化，定期检查 默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-new-005）。

## 核心要点（D04-new-005）

1. **目标与边界。** 处理「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」时先把「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」的完成定义写清：Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。 在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上执行前先固定版本与基线：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-new-005）。 本页记录 D04-new-005 要求把「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」收集证据时优先给路径、章节号与版本：Claude Code 文档 为主来源，命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；权限：默认逐次询问工具调用… 作为核对字段与反例来源。 把 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-005） 排除在主上下文之外，用文件路径和行号按需引用，保证「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的每次判断都能回溯到原始证据。 在 D04-new-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-005）。
3. **事实与参数。** 关键事实以 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误。 在本页场景下，先确认 2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验 与硬件/仓库实际版本一致，再引用 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D04-new-005）。 对于 D04-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-005）。
4. **执行与步骤。** 执行按小步推进：先用 `claude --version` 建立基线，再完成「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」的最小改动，每一步运行 `claude --version` 并保存退出码、输出摘要与耗时。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的结果。 本页记录 D04-new-005 要求把「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的验收要把 核对其官方来源并运行 `claude --version` 或按工具说明干跑，记录输出版本与权限行为 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-new-005）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D04-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
6. **风险与反例。** 最常见失误是把 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…… 当成小问题跳过，结果在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-new-005）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」补一条回归用例。 对于 D04-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-005）。
7. **权限、合规与成本。** 执行「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：预算口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-005）。 本页记录 D04-new-005 要求把「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 2026-12 当前稳定 CLI 与模型系列；视角 R03 事实核验；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-new-005）。 在 D04-new-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-new-005）。

## 工具事实核验表（D04-new-005）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Claude Code · 终端编码代理 / IDE 插件 · Anthropic · 记录 D04-new-005 |
| 定价档位与计费单位 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费，缓存读写另计价。（记录 D04-new-005） |
| 许可与分发 | 专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（记录 D04-new-005） |
| 数据留存/训练条款 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（记录 D04-new-005） |
| 上下文窗口与限制 | 上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（记录 D04-new-005） |
| 可用平台与模型 | macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code/JetBrains 有插件。（记录 D04-new-005） |
| CLI/配置命令实例 | `claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（记录 D04-new-005） |
| 权限/沙箱能力 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用；系统级沙箱需容器或 OS 权限配合。（记录 D04-new-005） |
| 补充事实与适用版本 | 规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse/PostToolUse/Stop。 适用版本：2026-12 当前稳定 CLI 与模型系列（记录 D04-new-005） |
| 官方来源与核验日期 | [Claude Code 文档](https://docs.anthropic.com/en/docs/claude-code/overview)；[Anthropic 定价](https://www.anthropic.com/pricing)；核验日期：2026-12-16（记录 D04-new-005） |

## 实战示例与命令（D04-new-005）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-005）
# 工具：Claude Code（终端编码代理 / IDE 插件 / Anthropic）
# 适用版本：2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
claude --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…
claude --version | tee /tmp/r03_D04-new-005.log
# 4) 记录价格/许可/数据条款核对：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise…
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview
```

- 针对「Claude Code hooks 与自定义命令实战：R03 配置…」的落地顺序：先核对 Claude Code 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-005）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-005）。

## 核验维度与判定表（D04-new-005）

| 维度 | 「Claude Code hooks 与自定义命令实战…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Claude Code 处理 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 的 hooks 与自定义命令 | 官方文档：Claude Code 文档 | 适用版本 2026-12 当前稳定 CLI 与模型系列 |
| 权限与沙箱 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单… | settings/规则文件/审批记录 | 记录 D04-new-005 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签… | 隐私条款/DPA/脱敏清单 | 记录 D04-new-005 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 Claude Code hooks 与自定义命令实战…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-new-005）

| 检查维度 | 「Claude Code hooks 与自定义命令实战：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-005） |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-005） |
| 执行复现 | `claude --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-005） |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-005 |

## 常见误区与纠正（D04-new-005）

1. **误区（D04-new-005）：** 在「Claude Code hooks 与自定义命令实战：R03 配置…」中把「围绕 Claude Code 的hooks 与自定义命令（工具调用前后门禁…」当成口号，没有写成可执行验收标准（D04-new-005）；**纠正：** 改写为运行 `claude --version` 并通过 Claude Code 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-005）：** 处理「Claude Code hooks 与自定义命令实战：R03 配置…」时忽略 默认逐次询问工具调用；--permission-mode plan… 的触发条件，只按顺利路径测试（D04-new-005）；**纠正：** 为 D04-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-005）：** 撰写「Claude Code hooks 与自定义命令实战：R03 配置…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-new-005）；**纠正：** 回到 D04-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-005）：** 推进「Claude Code hooks 与自定义命令实战：R03 配置…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-005）；**纠正：** 对 D04-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-005）：** 交付「Claude Code hooks 与自定义命令实战：R03 配置…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-005）；**纠正：** 为 D04-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-new-005）

- [ ] 已写明「Claude Code hooks 与自定义命令实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-005）
- [ ] 已核对 Claude Code 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-005）
- [ ] 已确认关键参数 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-new-005）
- [ ] 已运行 `claude --version` 并保存输出、退出码或波形/日志证据（D04-new-005）
- [ ] 已为 默认逐次询问工具调用；--permission-mode plan… 准备失败注入或反例检查（D04-new-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-005）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-005）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-005）

## 延伸阅读（D04-new-005）

- R03 配套深化页：[r03-deepen-005-tool-06-hooks-conflict.md](r03-deepen-005-tool-06-hooks-conflict.md)
- 同模块关联：[r03-066-tool-11-rollout.md](r03-066-tool-11-rollout.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-005）

## 资料来源与核验（D04-new-005）

以下来源用于「Claude Code hooks 与自定义命令实战：R03…」口径核对（记录 D04-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-005）
