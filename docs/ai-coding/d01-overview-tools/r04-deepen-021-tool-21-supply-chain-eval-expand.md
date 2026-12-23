---
title: "深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容"
description: "评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-021-tool-21-supply-chain.md"
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容

「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」的讨论对象是 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D01-deepen-021：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景事实卡：深化：写给固件团队的 JetBrai…（D01-deepen-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） · 记录 D01-deepen-021 |
| 主题焦点 | 评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-021 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置…；计费口径：随 IDE 订阅提供 AI Free 档与… · 记录 D01-deepen-021 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；上下文：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。· 记录 D01-deepen-021 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-021 |
| 验收指标 | 逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-021） · 记录 D01-deepen-021 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-021 |

## 10 条具体事实（D01-deepen-021）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models…`（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 9：** 补充配置事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）

## 场景拆解与适用边界：深化：写给固件团队的 JetBrai…（D01-deepen-021）

本页处理「深化：写给固件团队的 JetBrains AI Assistant…」中的具体环节——「评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准…。若出现本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-21-supply-chain-eval-expand）。

记录 D01-deepen-021 的复核提示：把 JetBrains AI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-21-supply-chain-eval-expand。

## 落地步骤要点（D01-deepen-021）

1. **范围与完成定义。** 面向「深化：写给固件团队的 JetBrains AI Assistant…」，先签任务卡再动手：完成条件为逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，禁止修改与 JetBrains AI Assistant 的评测集扩容与 ADC 采样与校准项目落地无关的文件、配置与依赖。记录 D01-deepen-021 的对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，范围为 JetBrains AI Assistant 的评测集扩容与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 上下文从 JetBrains AI 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与评测集扩容：围绕 JetBrains AI Assistant 在 ADC 采样与校准… 直接相关的行号窗口。本页输入标识 tool-21-supply-chain-eval-expand，来源锚点 JetBrains AI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：写给固件团队的 JetBrains AI Assistant…」涉及的核心事实包括版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键… 与许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。核验口径 D01-deepen-021：参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `Alt+Enter 触发 AI Actions` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D01-deepen-021：基线命令 Alt+Enter 触发 AI Actions，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：写给固件团队的 JetBrains AI Assistant…」的通过标准不是“能跑”，而是逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D01-deepen-021）：逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。
6. **失败模式与纠偏。** 反例排查从默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 JetBrains AI 文档核对版本（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。反例记录（D01-deepen-021）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。边界记录（D01-deepen-021）：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；成本口径计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 JetBrains AI Assistant 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径。复查安排（D01-deepen-021）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）。

### 选型核验命令：JetBrains AI Assistant（D01-deepen-021）

```bash
# 记录 D01-deepen-021｜工具：JetBrains AI Assistant｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
Alt+Enter 触发 AI Actions
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明。
#    许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。
#    数据：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。
# 3) 在 ADC 采样与校准 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-021.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://www.jetbrains.com/help/ai-assistant/
```

### 选型判定矩阵（D01-deepen-021）

| 维度 | 「深化：写给固件团队的 JetBrains AI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） | 适用版本 2026-12 当前版本；记录 D01-deepen-021 |
| 权限与审批 | 本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能… | 审批/配置/日志证据 |
| 成本与配额 | 随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：写给固件团队的 JetBrains…） | 迁移清单与回滚提交 |

## 验收判定表：深化：写给固件团队的 JetBrai…（D01-deepen-021）

| 检查维度 | 「深化：写给固件团队的 JetBrains AI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-021） |
| 事实来源 | 是否标注 JetBrains AI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-021） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-021） |
| 风险样例 | 是否覆盖本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… | 反例、日志或测试用例 | 记录 D01-deepen-021 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-021 |

## 误区与纠正（D01-deepen-021）

1. **误区（D01-deepen-021）：** 在「深化：写给固件团队的 JetBrains AI…」中把「评测集扩容：围绕 JetBrains AI Assistant 在 ADC…」当口号，没有写成可执行验收标准（D01-deepen-021）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D01-deepen-021）：** 处理「深化：写给固件团队的 JetBrains AI…」时忽略本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 的触发条件，只按顺利路径测试（D01-deepen-021）；**纠正：** 为 D01-deepen-021 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-021）：** 撰写「深化：写给固件团队的 JetBrains AI…」时引用未标版本的二手资料或模型自造参数，替代 JetBrains AI 文档（D01-deepen-021）；**纠正：** 回到 D01-deepen-021 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-021）：** 推进「深化：写给固件团队的 JetBrains AI…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-021）；**纠正：** 对 D01-deepen-021 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-021）：** 交付「深化：写给固件团队的 JetBrains AI…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-021）；**纠正：** 为 D01-deepen-021 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D01-deepen-021）

- [ ] 已写明「深化：写给固件团队的 JetBrains AI Assistant…」的范围、禁止项与完成定义（D01-deepen-021）
- [ ] 已核对 JetBrains AI 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions… 与 JetBrains AI Assistant（IDE 内置… 实际版本一致（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已为本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 准备失败注入或反例检查（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）

## 延伸页面（D01-deepen-021）

- 基础页：[r04-021-tool-21-supply-chain.md](r04-021-tool-21-supply-chain.md)
- 同模块关联：[r04-deepen-011-tool-11-multifile-patch-context-stress.md](r04-deepen-011-tool-11-multifile-patch-context-stress.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）

## 来源与核验日期（D01-deepen-021）

以下来源用于「深化：写给固件团队的 JetBrains AI…」口径核对（记录 D01-deepen-021），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-021）（补充：见「深化：写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表——评测集扩容」）

---

**上一篇**：[Replit Agent 许可证兼容与再分发速查：从官方来源到项目验收——中文术语一致性](./r04-deepen-020-tool-20-license-compat-cn-terminology.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验——故障复盘](./r04-deepen-022-tool-22-secret-isolation-postmortem-template.md)
