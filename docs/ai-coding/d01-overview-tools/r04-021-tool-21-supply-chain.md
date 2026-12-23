---
title: "写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表"
description: "围绕 JetBrains AI Assistant 核验供应链与依赖审计并映射到 ADC 采样与校准任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表

「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」面向需要交付结果的读者：读完应能说清对象 JetBrains AI Assistant（IDE 内置 AI 助手 ·…、关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI… 与如何证明结果正确。本页记录 D01-new-021：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景锚点与输入事实：写给固件团队的 JetBrains…（D01-new-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） · 记录 D01-new-021 |
| 主题焦点 | 围绕 JetBrains AI Assistant 核验供应链与依赖审计并映射到 ADC 采样与校准任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-021 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置…；计费口径：随 IDE 订阅提供 AI Free 档与… · 记录 D01-new-021 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；上下文：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。· 记录 D01-new-021 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-021 |
| 验收指标 | 逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-021） · 记录 D01-new-021 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-021 |

## 具体事实（10 项）（D01-new-021）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models…`（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 9：** 补充配置事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）

## 场景拆解与适用边界：写给固件团队的 JetBrains…（D01-new-021）

用「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 tool-21-supply-chain 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 JetBrains AI Assistant 核验供应链与依赖审计并映射到 ADC… 的寄存器、时序或电气参数必须回到 JetBrains AI 文档核对并标注验证方式（D01-new-021）。

场景补充（tool-21-supply-chain）：对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时… 记录（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。

## 关键要点（8 条）（D01-new-021）

1. **范围与完成定义。** 面向「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」，先签任务卡再动手：完成条件为逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，禁止修改与 JetBrains AI Assistant 的供应链与依赖审计与 ADC 采样与校准… 无关的文件、配置与依赖。记录 D01-new-021 的对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，范围为 JetBrains AI Assistant 的供应链与依赖审计与 ADC 采样与校准…。
2. **输入证据与上下文。** 把 JetBrains AI 文档的官方章节与本地命令输出放在同一证据目录，按 JetBrains AI Assistant（IDE 内置 AI 助手 ·… 的版本过滤；与围绕 JetBrains AI Assistant 核验供应链与依赖审计并映射到 ADC… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-21-supply-chain，来源锚点 JetBrains AI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」涉及的核心事实包括版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键… 与许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。核验口径 D01-new-021：参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`Alt+Enter 触发 AI Actions` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点。步骤记录 D01-new-021：基线命令 Alt+Enter 触发 AI Actions，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 JetBrains AI Assistant 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D01-new-021）：逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。
6. **失败模式与纠偏。** 最常见失误是把本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户… 当成小问题跳过，结果在 JetBrains AI Assistant（IDE 内置 AI 助手 ·… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。反例记录（D01-new-021）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D01-new-021）：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；成本口径计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时…（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。复查安排（D01-new-021）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）。

### 选型核验命令：JetBrains AI Assistant（D01-new-021）

```bash
# 记录 D01-new-021｜工具：JetBrains AI Assistant｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
Alt+Enter 触发 AI Actions
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明。
#    许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。
#    数据：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。
# 3) 在 ADC 采样与校准 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-021.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://www.jetbrains.com/help/ai-assistant/
```

### 选型判定矩阵（D01-new-021）

| 维度 | 「写给固件团队的 JetBrains AI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） | 适用版本 2026-12 当前版本；记录 D01-new-021 |
| 权限与审批 | 本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能… | 审批/配置/日志证据 |
| 成本与配额 | 随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（写给固件团队的 JetBrains AI…） | 迁移清单与回滚提交 |

## 核对矩阵：写给固件团队的 JetBrains…（D01-new-021）

| 检查维度 | 「写给固件团队的 JetBrains AI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-021） |
| 事实来源 | 是否标注 JetBrains AI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-021） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-021） |
| 风险样例 | 是否覆盖本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… | 反例、日志或测试用例 | 记录 D01-new-021 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-021 |

## 误区与纠正（D01-new-021）

1. **误区（D01-new-021）：** 在「写给固件团队的 JetBrains AI Assistant…」中把「围绕 JetBrains AI Assistant…」当口号，没有写成可执行验收标准（D01-new-021）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D01-new-021）：** 处理「写给固件团队的 JetBrains AI Assistant…」时忽略本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 的触发条件，只按顺利路径测试（D01-new-021）；**纠正：** 为 D01-new-021 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-021）：** 撰写「写给固件团队的 JetBrains AI Assistant…」时引用未标版本的二手资料或模型自造参数，替代 JetBrains AI 文档（D01-new-021）；**纠正：** 回到 D01-new-021 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-021）：** 推进「写给固件团队的 JetBrains AI Assistant…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-021）；**纠正：** 对 D01-new-021 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-021）：** 交付「写给固件团队的 JetBrains AI Assistant…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-021）；**纠正：** 为 D01-new-021 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D01-new-021）

- [ ] 已写明「写给固件团队的 JetBrains AI Assistant…」的范围、禁止项与完成定义（D01-new-021）
- [ ] 已核对 JetBrains AI 文档的版本/章节并记录核验日期 2026-12-16（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions… 与 JetBrains AI Assistant（IDE 内置… 实际版本一致（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已为本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 准备失败注入或反例检查（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）

## 延伸阅读（D01-new-021）

- 配套深化页：[r04-deepen-021-tool-21-supply-chain-eval-expand.md](r04-deepen-021-tool-21-supply-chain-eval-expand.md)
- 同模块关联：[r04-029-tool-39-community-support.md](r04-029-tool-39-community-support.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）

## 来源与核验日期（D01-new-021）

以下来源用于「写给固件团队的 JetBrains AI Assistant…」口径核对（记录 D01-new-021），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）（补充：见「写给固件团队的 JetBrains AI Assistant 供应链与依赖审计对照表」）

---

**上一篇**：[Replit Agent 许可证兼容与再分发速查：从官方来源到项目验收](./r04-020-tool-20-license-compat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验](./r04-022-tool-22-secret-isolation.md)
