---
title: "R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验"
description: "围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到 PWM 死区与互补输出 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r04", "总览与工具选型", "新写", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验

用「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D01-new-022：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：R04 工具事实卡：JetBrain…（D01-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains Junie（IDE 内编码代理 · JetBrains） · 记录 D01-new-022 |
| 主题焦点 | 围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到 PWM 死区与互补输出 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-022 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。；计费口径：包含在 JetBrains AI Pro… · 记录 D01-new-022 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 条款）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用…；上下文：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。 · 记录 D01-new-022 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-022 |
| 验收指标 | 逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-022） · 记录 D01-new-022 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-022 |

## 本页事实清单（D01-new-022）

- **事实 1：** 工具身份：JetBrains Junie 属于IDE 内编码代理，厂商 JetBrains，适用版本 2026-12 当前版本（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 2：** 计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 条款）（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 4：** 数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 5：** 上下文限制：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 6：** 平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 7：** 命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为`（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 8：** 权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 9：** 补充配置事实：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- **事实 10：** 官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）

## 场景拆解与适用边界：R04 工具事实卡：JetBrain…（D01-new-022）

这是一页可以照着执行的「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到 PWM…。若出现 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-22-secret-isolation）。

对 tool-22-secret-isolation 的后续维护：关注 Junie 文档 的版本更新与条款变化，定期检查 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D01-new-022）。

## 实践要点速览（D01-new-022）

1. **范围与完成定义。** 在「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」开始前固定范围：对象是 JetBrains Junie（IDE 内编码代理 · JetBrains），验收以「逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为唯一完成定义，超出部分记录到后续清单。 记录 D01-new-022 的对象为 JetBrains Junie（IDE 内编码代理 · JetBrains），范围为 JetBrains Junie 的密钥管理与敏感代码隔离与 PWM 死区与互补输出 项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Junie 文档，并附 许可：专有商业软件（JetBrains 条款）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。 本页输入标识 tool-22-secret-isolation，来源锚点 Junie 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file…；寄存器/配置项按 许可：专有商业软件（JetBrains 条款）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。 核验口径 D01-new-022：参数 版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」时先把 围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到 PWM… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D01-new-022：基线命令 工具窗打开 Junie，输入任务并选择 Plan/Execute，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」的通过标准不是“能跑”，而是 逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D01-new-022）：逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。 反例记录（D01-new-022）：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave…；次级风险 代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过……（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。
7. **权限数据与成本边界。** 数据侧注意：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains……；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像。 边界记录（D01-new-022）：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains……；成本口径 计费口径：包含在 JetBrains AI Pro/Ultimate 与部分…；按任务记录调用量、返工与人工复核工时…（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。
8. **归档复查与迁移。** 交付后写清「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」的适用边界、围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到 PWM… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D01-new-022）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）。

### 选型核验命令：JetBrains Junie（D01-new-022）

```bash
# 记录 D01-new-022｜工具：JetBrains Junie｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
工具窗打开 Junie，输入任务并选择 Plan/Execute
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准。
#    许可：专有商业软件（JetBrains 条款）。
#    数据：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。
# 3) 在 PWM 死区与互补输出 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-022.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://www.jetbrains.com/help/junie/
```

### 选型判定矩阵（D01-new-022）

| 维度 | 「R04 工具事实卡：JetBrains…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains Junie（IDE 内编码代理 · JetBrains） | 适用版本 2026-12 当前版本；记录 D01-new-022 |
| 权限与审批 | 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用… | 审批/配置/日志证据 |
| 成本与配额 | 包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（R04 工具事实卡：JetBrains…） | 迁移清单与回滚提交 |

## 证据与判定表：R04 工具事实卡：JetBrain…（D01-new-022）

| 检查维度 | 「R04 工具事实卡：JetBrains Junie…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-022） |
| 事实来源 | 是否标注 Junie 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-022） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-022） |
| 风险样例 | 是否覆盖 默认对文件修改与命令执行请求确认；可配置允许的 shell… | 反例、日志或测试用例 | 记录 D01-new-022 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-022 |

## 失败样例（D01-new-022）

1. **误区（D01-new-022）：** 在「R04 工具事实卡：JetBrains Junie…」中把「围绕 JetBrains Junie 核验密钥管理与敏感代码隔离并映射到…」当口号，没有写成可执行验收标准（D01-new-022）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-new-022）：** 处理「R04 工具事实卡：JetBrains Junie…」时忽略 默认对文件修改与命令执行请求确认；可配置允许的 shell… 的触发条件，只按顺利路径测试（D01-new-022）；**纠正：** 为 D01-new-022 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-022）：** 撰写「R04 工具事实卡：JetBrains Junie…」时引用未标版本的二手资料或模型自造参数，替代 Junie 文档（D01-new-022）；**纠正：** 回到 D01-new-022 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-022）：** 推进「R04 工具事实卡：JetBrains Junie…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-022）；**纠正：** 对 D01-new-022 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-022）：** 交付「R04 工具事实卡：JetBrains Junie…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-022）；**纠正：** 为 D01-new-022 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-new-022）

- [ ] 已写明「R04 工具事实卡：JetBrains Junie…」的范围、禁止项与完成定义（D01-new-022）
- [ ] 已核对 Junie 文档 的版本/章节并记录核验日期 2026-12-16（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已确认关键参数 版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择… 与 JetBrains Junie（IDE 内编码代理 ·… 实际版本一致（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已为 默认对文件修改与命令执行请求确认；可配置允许的 shell… 准备失败注入或反例检查（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）

## 相关页面（D01-new-022）

- R04 配套深化页：[r04-deepen-022-tool-22-secret-isolation-postmortem-template.md](r04-deepen-022-tool-22-secret-isolation-postmortem-template.md)
- 同模块关联：[r04-032-tool-47-review-human.md](r04-032-tool-47-review-human.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）

## 来源与核验日期（D01-new-022）

以下来源用于「R04 工具事实卡：JetBrains Junie…」口径核对（记录 D01-new-022），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-022）（补充：见「R04 工具事实卡：JetBrains Junie 密钥管理与敏感代码隔离核验」）
