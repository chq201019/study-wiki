---
title: "深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡"
description: "团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-065-tool-13-team-cost.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡

本页从工程落地角度拆解「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」，把「团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)）。本页记录 D04-deepen-065：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景事实卡：深化：opencode 团队策略成本…（D04-deepen-065）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-065 |
| 主题焦点 | 团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-065 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-deepen-065 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-deepen-065 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-065 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-065） · 记录 D04-deepen-065 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-065 |

## 10 条具体事实（D04-deepen-065）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）

## 场景拆解与适用边界：深化：opencode 团队策略成本…（D04-deepen-065）

把「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

若要把本页 tool-13-team-cost-team-admission 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认 permission 可按 edit/bash/webfetch 设 ask/allow… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-065）。

页面 D04-deepen-065 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 381/4095、Vref 3300 mV → 307 mV；周期 1381 tick、占空比 481‰ → 比较值 664；581 mA 经 41 mΩ 检流 → 238 mV；输入 1281 token、输出 581 token 按 0.30/1.20 美元每百万 token 估算 \$0.001081。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。

## 落地步骤要点（D04-deepen-065）

1. **范围与完成定义。** 「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」的第一项约束是写清目标与禁止项：只围绕团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-065 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的团队策略成本与退出实战与 DAC 波形与滤波输出项目落地。
2. **输入证据与上下文。** 把 opencode 文档的官方章节与本地命令输出放在同一证据目录，按 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目… 的版本过滤；与团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-13-team-cost-team-admission，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定版；核验日期：2026-12-16），再引用许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。；权限：permission 可按 edit/bash/webfetch… 与版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。核验口径 D04-deepen-065：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」时先把团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测、失败回退… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-deepen-065：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-065），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。通过标准（D04-deepen-065）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。
6. **失败模式与纠偏。** 最常见失误是把 permission 可按 edit/bash/webfetch 设 ask/allow… 当成小问题跳过，结果在 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。反例记录（D04-deepen-065）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。边界记录（D04-deepen-065）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定版；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。复查安排（D04-deepen-065）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）。

### 团队策略成本与退出实战实操示例：opencode（D04-deepen-065）

```bash
# 记录 D04-deepen-065｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 版本与官方来源核对
opencode
# 2) 试用评分卡（每项 1–5 分）：团队策略成本与退出实战
#    数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。
#    价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token…
#    权限边界：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan…
# 3) 在 DAC 波形与滤波输出 样例仓库跑一次固定任务，记录耗时与 token 预算
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-065.log
# 4) 退出迁移：导出规则文件、命令别名与审批策略，并在替代工具复跑同一测试
# 官方来源：https://opencode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-065）

| 维度 | 「深化：opencode 团队策略成本与退出实战拆…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-065 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：opencode 团队策略成本与退出实…） | 迁移清单与回滚提交 |

## 验收判定表：深化：opencode 团队策略成本…（D04-deepen-065）

| 检查维度 | 「深化：opencode 团队策略成本与退出实战拆分与验收…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-065） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-065） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-065） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-065 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-065 |

## 误区与纠正（D04-deepen-065）

1. **误区（D04-deepen-065）：** 在「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」中把「团队准入评分卡：对象 opencode 的团队策略成本与退出实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-065）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-065）：** 处理「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-deepen-065）；**纠正：** 为 D04-deepen-065 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-065）：** 撰写「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-065）；**纠正：** 回到 D04-deepen-065 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-065）：** 推进「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-065）；**纠正：** 对 D04-deepen-065 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-065）：** 交付「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-065）；**纠正：** 为 D04-deepen-065 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-deepen-065）

- [ ] 已写明「深化：opencode 团队策略成本与退出实战拆分与验收：DAC…」的范围、禁止项与完成定义（D04-deepen-065）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）

## 延伸页面（D04-deepen-065）

- 基础页：[r04-065-tool-13-team-cost.md](r04-065-tool-13-team-cost.md)
- 同模块关联：[r04-deepen-011-tool-03-config-rule-upgrade-behavior.md](r04-deepen-011-tool-03-config-rule-upgrade-behavior.md)（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）

## 来源与核验日期（D04-deepen-065）

以下来源用于「深化：opencode 团队策略成本与退出实战拆分与验收…」口径核对（记录 D04-deepen-065），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-065）（补充：见「深化：opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡」）

---

**上一篇**：[在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战—](./r04-deepen-064-tool-13-hooks-gates-same-task-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地——配置](./r04-deepen-066-tool-14-config-rule-config-conflict.md)
