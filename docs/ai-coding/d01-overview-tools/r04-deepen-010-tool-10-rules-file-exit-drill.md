---
title: "深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练"
description: "退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-010-tool-10-rules-file.md"
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练

面对「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒任务的选型补失败案例、跨工具对比…」展开。本页记录 D01-deepen-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：深化：面向嵌入式硬件团队的 Roo…（D01-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D01-deepen-010 |
| 主题焦点 | 退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-010 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D01-deepen-010 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D01-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-010 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-010） · 记录 D01-deepen-010 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-010 |

## 可核验事实清单（D01-deepen-010）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）

## 场景拆解与适用边界：深化：面向嵌入式硬件团队的 Roo…（D01-deepen-010）

「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」的讨论对象是 Roo Code（VS Code 编码代理扩展 · Roo Code），验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

团队复用时，把 tool-10-rules-file-exit-drill 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…、请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 与成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…，避免同类问题在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上重复出现。

对 tool-10-rules-file-exit-drill 的后续维护：关注 Roo Code 文档的版本更新与条款变化，定期检查默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D01-deepen-010）。

## 核心操作要点（D01-deepen-010）

1. **范围与完成定义。** 面向「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」，先签任务卡再动手：完成条件为逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Roo Code 的退出迁移演练与上电时序与低功耗唤醒项目落地无关的文件、配置与依赖。记录 D01-deepen-010 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的退出迁移演练与上电时序与低功耗唤醒项目落地。
2. **输入证据与上下文。** 把 Roo Code 文档的官方章节与本地命令输出放在同一证据目录，按 Roo Code（VS Code 编码代理扩展 · Roo Code） 的版本过滤；与退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒任务的选型补失败案例… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-10-rules-file-exit-drill，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；寄存器/配置项按许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。核验口径 D01-deepen-010：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 记录基线，再实施与退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒任务的选型补失败案例… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D01-deepen-010：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-010），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。通过标准（D01-deepen-010）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。
6. **失败模式与纠偏。** 反例排查从请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Roo Code 文档核对版本（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。反例记录（D01-deepen-010）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。
7. **权限数据与成本边界。** 数据侧注意：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。边界记录（D01-deepen-010）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-010） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。复查安排（D01-deepen-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）。

### 选型核验命令：Roo Code（D01-deepen-010）

```bash
# 记录 D01-deepen-010｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。
#    许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。
#    数据：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。
# 3) 在 上电时序与低功耗唤醒 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-010.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.roocode.com/
```

### 选型判定矩阵（D01-deepen-010）

| 维度 | 「深化：面向嵌入式硬件团队的 Roo Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D01-deepen-010 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：面向嵌入式硬件团队的 Roo Code…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：面向嵌入式硬件团队的 Roo…（D01-deepen-010）

| 检查维度 | 「深化：面向嵌入式硬件团队的 Roo Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-010） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-010） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D01-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-010 |

## 易错点对照（D01-deepen-010）

1. **误区（D01-deepen-010）：** 在「深化：面向嵌入式硬件团队的 Roo Code…」中把「退出迁移演练：围绕 Roo Code 在上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D01-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-deepen-010）：** 处理「深化：面向嵌入式硬件团队的 Roo Code…」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D01-deepen-010）；**纠正：** 为 D01-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-010）：** 撰写「深化：面向嵌入式硬件团队的 Roo Code…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D01-deepen-010）；**纠正：** 回到 D01-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-010）：** 推进「深化：面向嵌入式硬件团队的 Roo Code…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-010）；**纠正：** 对 D01-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-010）：** 交付「深化：面向嵌入式硬件团队的 Roo Code…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-010）；**纠正：** 为 D01-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D01-deepen-010）

- [ ] 已写明「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出…」的范围、禁止项与完成定义（D01-deepen-010）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）

## 关联页面（D01-deepen-010）

- 基础页：[r04-010-tool-10-rules-file.md](r04-010-tool-10-rules-file.md)
- 同模块关联：[r04-deepen-004-tool-04-data-terms-terms-change.md](r04-deepen-004-tool-04-data-terms-terms-change.md)（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）

## 来源与核验日期（D01-deepen-010）

以下来源用于「深化：面向嵌入式硬件团队的 Roo Code…」口径核对（记录 D01-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-010）（补充：见「深化：面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练」）

---

**上一篇**：[Cline CLI 非交互模式评估：模拟与电源项目选型——许可证审计补证](./r04-deepen-009-tool-09-noninteractive-cli-license-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测](./r04-deepen-011-tool-11-multifile-patch-context-stress.md)
