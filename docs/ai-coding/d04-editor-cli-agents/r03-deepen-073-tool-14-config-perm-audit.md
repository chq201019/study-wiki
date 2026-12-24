---
title: "深化：opencode 配置文件与规则——权限边界实测"
description: "权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode 的配置文件与规则，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-073-tool-13-config.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 配置文件与规则——权限边界实测

围绕「深化：opencode 配置文件与规则——权限边界实测」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode 的配置文件与规则…」。本页锚点：价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持…；验收以 `opencode` 与「opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-073）。

## 场景锚点与输入事实（D04-deepen-073）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-073 |
| 主题焦点 | 权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode 的配置文件与规则，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-073 |
| 关键参数/锚点 | 价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置…；记录… · 记录 D04-deepen-073 |
| 寄存器/事实/环境 | 命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；视角：权限边界实测 · 记录 D04-deepen-073 |
| 主验证命令 | `opencode` · 记录 D04-deepen-073 |
| 验收指标 | opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-073） · 记录 D04-deepen-073 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角权限边界实测；核验日期：2026-12-16 · 记录 D04-deepen-073 |

## 场景拆解与适用边界（D04-deepen-073）

以 tool-13-config-perm-audit 为检索标识的这篇页面聚焦「深化：opencode 配置文件与规则——权限边界实测」。读者应先看对象 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 与验收命令 opencode，再按权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode 的配置文件与规则… 组织上下文，把每一步输出与官方文档章节一起归档。

团队复用时，把 tool-13-config-perm-audit 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 permission 可按 edit/bash/webfetch 设 ask/allow…、会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于… 与成本口径预算口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担…；按任务记录调用量…，避免同类问题在 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 上重复出现。

场景补充（tool-13-config-perm-audit）：对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)），当前核验的版本与日期是 2026-12 当前稳定版；视角权限边界实测。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-073）。

## 关键结论（8 条）（D04-deepen-073）

1. **目标与边界。** 「深化：opencode 配置文件与规则——权限边界实测」的目标不是堆叠术语，而是把「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode…」变成可复跑的动作、参数与证据，默认只改允许目录。本页的适用对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)），先对照 2026-12 当前稳定版；视角权限边界实测确认前提，再决定采用哪条命令、模板或规格。本页记录 D04-deepen-073 要求把「深化：opencode 配置文件与规则——权限边界实测」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 opencode 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-deepen-073）。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-073） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：opencode 配置文件与规则——权限边界实测」的每次判断都能回溯到原始证据。围绕 D04-deepen-073 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-073）。
3. **事实与参数。** 关键事实以价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-deepen-073）。在本页场景下，先确认 2026-12 当前稳定版；视角权限边界实测与硬件/仓库实际版本一致，再引用价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。在 D04-deepen-073 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-073）。
4. **执行与步骤。** 执行按小步推进：先用 `opencode` 建立基线，再完成「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode…」的最小改动，每一步运行 `opencode` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「opencode 的终端编码代理 / 桌面端选型、配置、权限与验收·权限边界实测」的原始目标重新拆分。对于 D04-deepen-073，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-073）。
5. **验证与证据。** 验收证据必须覆盖 opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `opencode` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-deepen-073）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-073）。围绕 D04-deepen-073 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-073）。
6. **风险与反例。** 风险侧重点检查 permission 可按 edit/bash/webfetch 设 ask/allow/deny…… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-deepen-073）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 opencode 文档对照版本，再运行 `opencode` 或人工复核（记录 D04-deepen-073）。围绕 D04-deepen-073 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-073）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：预算口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-073）。在 D04-deepen-073 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-073）。
8. **复盘与迁移。** 复盘「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象 opencode…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 2026-12 当前稳定版；视角权限边界实测；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-deepen-073）。对于 D04-deepen-073，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-073）。

## 工具事实核验表（D04-deepen-073）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | opencode · 终端编码代理 / 桌面端 · opencode (SST 社区项目) · 记录 D04-deepen-073 |
| 定价档位与计费单位 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。（记录 D04-deepen-073） |
| 许可与分发 | 开源项目（许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状））。（记录 D04-deepen-073） |
| 数据留存/训练条款 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D04-deepen-073） |
| 上下文窗口与限制 | 支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（记录 D04-deepen-073） |
| 可用平台与模型 | macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型。（记录 D04-deepen-073） |
| CLI/配置命令实例 | `opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider、permission 与 agent。`（记录 D04-deepen-073） |
| 权限/沙箱能力 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（记录 D04-deepen-073） |
| 补充事实与适用版本 | opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。适用版本：2026-12 当前稳定版（记录 D04-deepen-073） |
| 官方来源与核验日期 | [opencode 文档](https://opencode.ai/docs/)；[opencode 仓库](https://github.com/sst/opencode)；核验日期：2026-12-16（记录 D04-deepen-073） |

## 实战示例与命令（D04-deepen-073）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-073）
# 工具：opencode（终端编码代理 / 桌面端 / opencode (SST 社区项目)）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
opencode
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。
opencode | tee /tmp/r03_D04-deepen-073.log
# 4) 记录价格/许可/数据条款核对：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按…
# 官方来源：https://opencode.ai/docs/
```

- 针对「深化：opencode 配置文件与规则——权限边界实测」的落地顺序：先核对 opencode 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-073）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-073）。

## 核验维度与判定表（D04-deepen-073）

| 维度 | 「深化：opencode 配置文件与规则——权限边界实…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 opencode 处理 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的配置文件与规则 | 官方文档：opencode 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切… | settings/规则文件/审批记录 | 记录 D04-deepen-073 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-073 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：opencode 配置文件与规则——权限边界实…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 判定矩阵（D04-deepen-073）

| 检查维度 | 「深化：opencode 配置文件与规则——权限边界实测」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-073） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-073） |
| 执行复现 | `opencode` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-073） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-073 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-073 |

## 反例与纠偏（D04-deepen-073）

1. **误区（D04-deepen-073）：** 在「深化：opencode 配置文件与规则——权限边界实测」中把「权限边界实测：逐项核对默认审批、白名单、危险命令拦截与越界写入；对象…」当成口号，没有写成可执行验收标准（D04-deepen-073）；**纠正：** 改写为运行 `opencode` 并通过 opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-073）：** 处理「深化：opencode 配置文件与规则——权限边界实测」时忽略 permission 可按 edit/bash/webfetch 设… 的触发条件，只按顺利路径测试（D04-deepen-073）；**纠正：** 为 D04-deepen-073 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-073）：** 撰写「深化：opencode 配置文件与规则——权限边界实测」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-073）；**纠正：** 回到 D04-deepen-073 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-073）：** 推进「深化：opencode 配置文件与规则——权限边界实测」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-073）；**纠正：** 对 D04-deepen-073 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-073）：** 交付「深化：opencode 配置文件与规则——权限边界实测」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-073）；**纠正：** 为 D04-deepen-073 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D04-deepen-073）

- [ ] 已写明「深化：opencode 配置文件与规则——权限边界实测」的范围、禁止项与完成定义（D04-deepen-073）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-073）
- [ ] 已确认关键参数价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选… 与 opencode（终端编码代理 / 桌面端 · opencode… 实际版本一致（D04-deepen-073）
- [ ] 已运行 `opencode` 并保存输出、退出码或波形/日志证据（D04-deepen-073）
- [ ] 已为 permission 可按 edit/bash/webfetch 设… 准备失败注入或反例检查（D04-deepen-073）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-073）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-073）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-073）

## 相关页面（D04-deepen-073）

- 基础页：[r03-073-tool-13-config.md](r03-073-tool-13-config.md)
- 同模块关联：[r03-deepen-031-tool-01-config-hooks-inject.md](r03-deepen-031-tool-01-config-hooks-inject.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-073）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-073）

## 来源与核验日期（D04-deepen-073）

以下来源用于「深化：opencode 配置文件与规则——权限边界实测」口径核对（记录 D04-deepen-073），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-073）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-073）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-073）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-073）

> **易变信息复查修订（2026-12-16）**：复核页面 `d04-editor-cli-agents/r03-deepen-073-tool-14-config-perm-audit.md` 时发现原表述（旧仓库 MIT 许可声明与旧 provider 数量口径）与当前官方来源/版本口径不一致，已改为「许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状）; 开源项目（许可证以官方仓库为准」。修订依据：官方仓库 LICENSE、opencode 文档与工具事实卡（核验日期 2026-12-16）；本页 URL、标题与其余正文保持不变。

---

**上一篇**：[Continue 团队落地与选型——替代工具迁移](./r03-deepen-072-tool-13-rollout-migrate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 权限与沙箱——非交互失败回退](./r03-deepen-074-tool-17-permission-noninteractive-fail.md)
