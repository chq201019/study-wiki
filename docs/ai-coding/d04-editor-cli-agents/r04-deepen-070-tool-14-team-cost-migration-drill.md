---
title: "深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练"
description: "迁移退出演练：对象 dsh (DeepSeek Harness) 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-070-tool-14-team-cost.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练

本页从工程落地角度拆解「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」，把「迁移退出演练：对象 dsh (DeepSeek Harness) 的团队策略成本与退出实战，补权限实测…」转成可执行的输入、动作、产物与证据，覆盖 dsh (DeepSeek Harness)（终端 / Web / headless…。本页记录 D04-deepen-070：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 事实速查表：深化：dsh (DeepSeek…（D04-deepen-070）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-deepen-070 |
| 主题焦点 | 迁移退出演练：对象 dsh (DeepSeek Harness) 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-070 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-deepen-070 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-deepen-070 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-070 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-070） · 记录 D04-deepen-070 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-070 |

## 本页事实清单（D04-deepen-070）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）

## 场景拆解与适用边界：深化：dsh (DeepSeek…（D04-deepen-070）

这是一页可以照着执行的「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

记录 D04-deepen-070 的成本与权限边界：计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（tool-14-team-cost-migration-drill）：对象为 dsh (DeepSeek Harness)（终端 / Web /…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量… 记录（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。

## 实践要点速览（D04-deepen-070）

1. **范围与完成定义。** 「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」的第一项约束是写清目标与禁止项：只围绕迁移退出演练：对象 dsh (DeepSeek Harness) 的团队策略成本与退出实战… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-070 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的团队策略成本与退出实战与 ADC 采样与校准…。
2. **输入证据与上下文。** 为「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」准备证据索引时，先列 DeepSeek 开放平台文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-14-team-cost-migration-drill，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」涉及的核心事实包括版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 与许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D04-deepen-070：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`npm i -g @deepseek-ai/dsh（包名以官方为准）` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-070：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC…」的通过标准不是“能跑”，而是逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-070）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。反例记录（D04-deepen-070）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。
7. **权限数据与成本边界。** 数据侧注意：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。边界记录（D04-deepen-070）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。复查安排（D04-deepen-070）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。

### 团队策略成本与退出实战实操示例：dsh (DeepSeek Harness)（D04-deepen-070）

```bash
# 记录 D04-deepen-070｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 版本与官方来源核对
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 试用评分卡（每项 1–5 分）：团队策略成本与退出实战
#    数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域…
#    价格口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费…
#    权限边界：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。
# 3) 在 ADC 采样与校准 样例仓库跑一次固定任务，记录耗时与 token 预算
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-070.log
# 4) 退出迁移：导出规则文件、命令别名与审批策略，并在替代工具复跑同一测试
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-070）

| 维度 | 「深化：dsh (DeepSeek Harness…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-deepen-070 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：dsh (DeepSeek…） | 迁移清单与回滚提交 |

## 证据与判定表：深化：dsh (DeepSeek…（D04-deepen-070）

| 检查维度 | 「深化：dsh (DeepSeek Harness)…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-070） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-070） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-070） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-deepen-070 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-070 |

## 失败样例（D04-deepen-070）

1. **误区（D04-deepen-070）：** 在「深化：dsh (DeepSeek Harness)…」中把「迁移退出演练：对象 dsh (DeepSeek Harness)…」当口号，没有写成可执行验收标准（D04-deepen-070）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-070）：** 处理「深化：dsh (DeepSeek Harness)…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-deepen-070）；**纠正：** 为 D04-deepen-070 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-070）：** 撰写「深化：dsh (DeepSeek Harness)…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-deepen-070）；**纠正：** 回到 D04-deepen-070 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-070）：** 推进「深化：dsh (DeepSeek Harness)…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-070）；**纠正：** 对 D04-deepen-070 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-070）：** 交付「深化：dsh (DeepSeek Harness)…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-070）；**纠正：** 为 D04-deepen-070 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-deepen-070）

- [ ] 已写明「深化：dsh (DeepSeek Harness)…」的范围、禁止项与完成定义（D04-deepen-070）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）

## 相关页面（D04-deepen-070）

- 基础页：[r04-070-tool-14-team-cost.md](r04-070-tool-14-team-cost.md)
- 同模块关联：[r04-deepen-026-tool-06-config-rule-fail-rollback.md](r04-deepen-026-tool-06-config-rule-fail-rollback.md)（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）

## 来源与核验日期（D04-deepen-070）

以下来源用于「深化：dsh (DeepSeek Harness)…」口径核对（记录 D04-deepen-070），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-070）（补充：见「深化：dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——迁移退出演练」）

---

**上一篇**：[在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hook](./r04-deepen-069-tool-14-hooks-gates-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Qwen Code 配置与规则文件实战：DAC 波形项目落地——版本升级行为回归](./r04-deepen-071-tool-15-config-rule-upgrade-behavior.md)
