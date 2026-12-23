---
title: "深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘"
description: "权限边界实测复盘：对象 JetBrains AI Assistant 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-097-tool-20-permission-sandbox.md"
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘

「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」面向需要交付结果的读者：读完应能说清对象 JetBrains AI Assistant（IDE 内置 AI 助手 ·…、关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI… 与如何证明结果正确。本页记录 D04-deepen-097：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：权限审批与沙箱实战手册…（D04-deepen-097）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） · 记录 D04-deepen-097 |
| 主题焦点 | 权限边界实测复盘：对象 JetBrains AI Assistant 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-097 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置…；计费口径：随 IDE 订阅提供 AI Free 档与… · 记录 D04-deepen-097 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；上下文：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。· 记录 D04-deepen-097 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-097 |
| 验收指标 | 逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-097） · 记录 D04-deepen-097 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-097 |

## 数据与来源事实（D04-deepen-097）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models…`（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 9：** 补充配置事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-097）

「深化：权限审批与沙箱实战手册：JetBrains AI Assistant ×…」不假设读者已记住手册细节，因此把对象 JetBrains AI Assistant（IDE 内置 AI 助手 ·… 的关键寄存器/命令、来源版本与失败样例都写在本页。

若要把本页 tool-20-permission-sandbox-perm-audit 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户… 与默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-097）。

场景补充（tool-20-permission-sandbox-perm-audit）：对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时… 记录（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。

## 方法要点（8 条）（D04-deepen-097）

1. **范围与完成定义。** 把「深化：权限审批与沙箱实战手册：JetBrains AI Assistant ×…」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-deepen-097 的对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，范围为 JetBrains AI Assistant 的权限审批与沙箱实战与上电时序与低功耗唤醒…。
2. **输入证据与上下文。** 把 JetBrains AI 文档的官方章节与本地命令输出放在同一证据目录，按 JetBrains AI Assistant（IDE 内置 AI 助手 ·… 的版本过滤；与权限边界实测复盘：对象 JetBrains AI Assistant 的权限审批与沙箱实战… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-20-permission-sandbox-perm-audit，来源锚点 JetBrains AI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains… 核对复位值与写后读回（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。核验口径 D04-deepen-097：参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `Alt+Enter 触发 AI Actions` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。步骤记录 D04-deepen-097：基线命令 Alt+Enter 触发 AI Actions，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 JetBrains AI Assistant 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。通过标准（D04-deepen-097）：逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。
6. **失败模式与纠偏。** 「深化：权限审批与沙箱实战手册：JetBrains AI Assistant ×…」的风险清单至少包含本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-deepen-097）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。边界记录（D04-deepen-097）：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；成本口径计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 JetBrains AI Assistant 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径。复查安排（D04-deepen-097）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）。

### 权限审批与沙箱实战实操示例：JetBrains AI Assistant（D04-deepen-097）

```bash
# 记录 D04-deepen-097｜工具：JetBrains AI Assistant｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
Alt+Enter 触发 AI Actions
# 2) 记录权限/沙箱事实：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-097-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-097.log
# 官方来源：https://www.jetbrains.com/help/ai-assistant/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-097）

| 维度 | 「深化：权限审批与沙箱实战手册：JetBrains…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） | 适用版本 2026-12 当前版本；记录 D04-deepen-097 |
| 权限与审批 | 本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能… | 审批/配置/日志证据 |
| 成本与配额 | 随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：深化：权限审批与沙箱实战手册…（D04-deepen-097）

| 检查维度 | 「深化：权限审批与沙箱实战手册：JetBrains AI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-097） |
| 事实来源 | 是否标注 JetBrains AI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-097） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-097） |
| 风险样例 | 是否覆盖本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… | 反例、日志或测试用例 | 记录 D04-deepen-097 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-097 |

## 反模式提醒（D04-deepen-097）

1. **误区（D04-deepen-097）：** 在「深化：权限审批与沙箱实战手册：JetBrains AI…」中把「权限边界实测复盘：对象 JetBrains AI Assistant…」当口号，没有写成可执行验收标准（D04-deepen-097）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-097）：** 处理「深化：权限审批与沙箱实战手册：JetBrains AI…」时忽略本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 的触发条件，只按顺利路径测试（D04-deepen-097）；**纠正：** 为 D04-deepen-097 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-097）：** 撰写「深化：权限审批与沙箱实战手册：JetBrains AI…」时引用未标版本的二手资料或模型自造参数，替代 JetBrains AI 文档（D04-deepen-097）；**纠正：** 回到 D04-deepen-097 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-097）：** 推进「深化：权限审批与沙箱实战手册：JetBrains AI…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-097）；**纠正：** 对 D04-deepen-097 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-097）：** 交付「深化：权限审批与沙箱实战手册：JetBrains AI…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-097）；**纠正：** 为 D04-deepen-097 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-097）

- [ ] 已写明「深化：权限审批与沙箱实战手册：JetBrains AI Assistant…」的范围、禁止项与完成定义（D04-deepen-097）
- [ ] 已核对 JetBrains AI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions… 与 JetBrains AI Assistant（IDE 内置… 实际版本一致（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已为本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 准备失败注入或反例检查（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）

## 关联阅读（D04-deepen-097）

- 基础页：[r04-097-tool-20-permission-sandbox.md](r04-097-tool-20-permission-sandbox.md)
- 同模块关联：[r04-deepen-005-tool-01-team-cost-team-admission.md](r04-deepen-005-tool-01-team-cost-team-admission.md)（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）

## 来源与核验日期（D04-deepen-097）

以下来源用于「深化：权限审批与沙箱实战手册：JetBrains AI…」口径核对（记录 D04-deepen-097），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-097）（补充：见「深化：权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒——权限边界实测复盘」）

---

**上一篇**：[JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地—](./r04-deepen-096-tool-20-config-rule-data-terms-recheck.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 配置实录：非交互批量与多文件补丁实战（ADC](./r04-deepen-098-tool-20-noninteractive-multifile-fail-rollback.md)
