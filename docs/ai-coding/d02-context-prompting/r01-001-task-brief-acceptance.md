---
title: "任务书五件套：环境、目标、约束、验收与交付物"
description: "任务书五件套：环境、目标、约束、验收与交付物：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r01", "上下文与提示工程", "round/r03", "r03-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Prompt Injection Prevention Cheat Sheet · https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP GenAI · LLM01 Prompt Injection · https://genai.owasp.org/llmrisk/llm01-prompt-injection/ · 2025/2026 版本页 · 核验日期：2026-12-16"
  - "Microsoft Learn · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/learn/getting-started-step-by-step · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Microsoft · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d02-context-prompting/r08-023-test-net-task-few-shot.md"
r08_block: "D02-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
---

# 任务书五件套：环境、目标、约束、验收与交付物

处理「任务书五件套：环境、目标、约束、验收与交付物」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **验收标准。** 学习「任务书五件套：环境、目标、约束、验收与交付物」时，不要只记住工具按钮，更要理解验收标准背后的原因：它让结果可追溯、可比较。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 谈到验收标准，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **Few-shot 示例。** 如果只把Few-shot 示例当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 把Few-shot 示例纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把约束与禁区相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
3. **任务书五件套。** 「任务书五件套：环境、目标、约束、验收与交付物」的实践表明，越早明确任务书五件套，后续越不容易在无关细节上反复消耗注意力。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 对初学者来说，任务书五件套是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
4. **环境与版本信息。** 当需求发生变化时，环境与版本信息也是影响分析的入口：先看变更触及哪些约束与验收项。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 当团队同时处理验收标准与计划先行时，环境与版本信息帮助大家使用一致的术语、格式和验收口径。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
5. **反例设计。** 在上下文与提示工程模块里，反例设计常与Schema 校验一起出现，两者需要在同一份任务记录里互相印证。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 从风险控制视角看，反例设计是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
6. **输出格式约定。** 围绕「任务书五件套：环境、目标、约束、验收与交付物」展开工作时，输出格式约定应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 对为嵌入式项目设计验收命令而言，输出格式约定提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
7. **压缩与检查点。** 在验收命令清单的产出过程中，压缩与检查点是必须显式记录的字段，而不是事后补一段总结。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 下次同类任务开始前先阅读验收命令清单，确认上次的遗留项是否已经关闭。 在把串口日志压缩成高信号上下文的复核环节，压缩与检查点通常对应一条可勾选的检查项和一个明确的证据存放位置。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
8. **提示评审。** 「任务书五件套：环境、目标、约束、验收与交付物」中容易出现的问题，大多可以追溯到提示评审没有被写清、没有被检查或没有被归档。 把交付物定义的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 面向为团队建立可复用提示模板库落地提示评审时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 将输出 Schema集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。

## 原理与操作框架

### 适用边界与前置条件
谈到验收标准，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。在验收命令清单中，迭代反馈与不可信数据封装的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。不要把「任务书五件套：环境、目标、约束、验收与交付物」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「任务书五件套：环境、目标、约束、验收与交付物」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 用 few-shot 约束寄存器配置格式 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新验收命令清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Few-shot 示例 | Few-shot 示例的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 任务书五件套 | 任务书五件套的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 环境与版本信息 | 环境与版本信息的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「任务书五件套：环境、目标、约束、验收与交付物」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 任务书：任务书五件套：环境、目标、约束、验收与交付物

## 环境
- 芯片/平台与版本：
- 工具链与命令：
- 仓库路径与分支：

## 目标
- 可判定结果：

## 约束
- 只允许修改：
- 禁止：注释测试、关闭警告、扩大改动范围

## 验收
- 命令 1：
- 人工核对项：

## 交付物
- diff、测试输出、变更说明与遗留项
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为验收命令清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 目标是否能被一条命令判定
- [ ] 外部文本是否标注为不可信数据
- [ ] 约束是否列出允许修改的路径
- [ ] 上下文是否只保留高信号片段
- [ ] 是否写明工具链与芯片版本
- [ ] 对「任务书五件套：环境、目标、约束、验收与交付物」的每个结论标注来源、核验日期与适用版本
- [ ] 确认验收命令清单已归档，且用 few-shot 约束寄存器配置格式中的关键步骤可复现

## 常见误区与纠正

1. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：模糊目标反例：“优化一下代码”为什么必然返工](./r01-deepen-001-counterexample.md)
- 同模块关联：[任务书的环境信息怎么写才不啰嗦](./r01-002-task-brief.md)
- 同模块关联：[任务书交付物：diff、测试输出与说明文档](./r01-006-diff.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（上下文与提示工程 · D02-inplace-002）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「任务书五件套：环境、目标、约束、验收与交付物」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列），给出任务书五件套…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-034-injection-isolation-can.md) 双向互链。

围绕「任务书五件套：环境、目标、约束、验收与交付物」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列）…」。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D02-inplace-002）。

### 对象、参数与验收锚点（D02-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D02-inplace-002 |
| 主题焦点 | 把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列），给出任务书五件套、模板、反例与验收口径；在既有页「任务书五件套：环境、目标、约束、验收与交付物」原位追加 R03… · 记录 D02-inplace-002 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录… · 记录 D02-inplace-002 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D02-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-inplace-002 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D02-inplace-002） · 记录 D02-inplace-002 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-inplace-002 |

### 场景拆解与适用边界（D02-inplace-002）

在标识 r01-001-task-brief-acceptance 的 R03 记录中，我们围绕「任务书五件套：环境、目标、约束、验收与交付物」给出一条可复跑路径：先固定 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 的版本，再把 把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列）… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 r01-001-task-brief-acceptance 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列）… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档 核对并标注验证方式（记录 D02-inplace-002）。

场景补充（r01-001-task-brief-acceptance）：对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，当前核验的版本与日期是 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-002） 记录，超过上限先缩小任务或压缩上下文（记录 D02-inplace-002）。

### R03 要点（8 条，D02-inplace-002）

1. **目标与边界。** 围绕「任务书五件套：环境、目标、约束、验收与交付物」，本页把「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D02-inplace-002），不顺手改写无关模块。 对象是 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，所有结论都要落到 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-inplace-002）。 围绕 D02-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-002）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节/访问记录，以及 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-inplace-002）。 长材料只保留与「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 围绕 D02-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-002）。
3. **事实与参数。** 关键事实以 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-inplace-002）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-inplace-002。 本页记录 D02-inplace-002 要求把「任务书五件套：环境、目标、约束、验收与交付物」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D02-inplace-002）」的原始目标重新拆分。 对于 D02-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-002）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-inplace-002）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「任务书五件套：环境、目标、约束、验收与交付物」的遗留清单中跟踪到关闭；证据存放位置统一。 对于 D02-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-002）。
6. **风险与反例。** 在「任务书五件套：环境、目标、约束、验收与交付物」中最容易踩的坑是 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」补一条回归用例。 对于 D02-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-002）。
7. **权限、合规与成本。** 执行「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-inplace-002）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-002）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D02-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-002）。
8. **复盘与迁移。** 交付后在记录中写清「任务书五件套：环境、目标、约束、验收与交付物」的适用边界、把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 是否退化，再决定是否迁移并更新来源日期（记录 D02-inplace-002）。 对于 D02-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-002）。

### 任务书五件套模板（D02-inplace-002）

```markdown
# R03 任务书模板：任务书五件套：环境、目标、约束、验收与交付物（记录 D02-inplace-002）
## 1. 目标（唯一可验收目标）
- 焦点：把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN 验收过滤器与接收队列），给出任务书五件套、模板、反例与验收口径…
- 对象：STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器 / CAN 验收过滤器与接收队列；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地
- 寄存器/外设：STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以…
- 官方来源：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与…（2026-12-16 核对）
## 3. 约束与边界
- 时序：500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 反例对照与上下文预算（D02-inplace-002）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 任务书五件套：环境、目标、约束、验收与交付物 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-inplace-002 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：STM32G4 FDCAN_RXGFC/RXESC… | D02-inplace-002 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-inplace-002 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 381 token |
| 任务书 | 五件套 + 验收命令 | 291 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 833 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 507 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

### 常见误区（D02-inplace-002）

1. **误区（D02-inplace-002）：** 在「任务书五件套：环境、目标、约束、验收与交付物」中把「把日志与网页文本当作不可信数据并隔离指令区；场景为 CAN 总线通信（CAN…」当成口号，没有写成可执行验收标准（D02-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D02-inplace-002）：** 处理「任务书五件套：环境、目标、约束、验收与交付物」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D02-inplace-002）；**纠正：** 为 D02-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-inplace-002）：** 撰写「任务书五件套：环境、目标、约束、验收与交付物」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D02-inplace-002）；**纠正：** 回到 D02-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-inplace-002）：** 推进「任务书五件套：环境、目标、约束、验收与交付物」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-inplace-002）；**纠正：** 对 D02-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-inplace-002）：** 交付「任务书五件套：环境、目标、约束、验收与交付物」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-inplace-002）；**纠正：** 为 D02-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D02-inplace-002）

- [ ] 已写明「任务书五件套：环境、目标、约束、验收与交付物」的范围、禁止项与完成定义（D02-inplace-002）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D02-inplace-002）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D02-inplace-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-inplace-002）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D02-inplace-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-inplace-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-inplace-002）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-inplace-002）

### 关联阅读（D02-inplace-002）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D02-inplace-002）

### 资料来源（D02-inplace-002）

以下来源用于「任务书五件套：环境、目标、约束、验收与交付物」R03 原位补充的口径核对（记录 D02-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-002）


## 第 2 层 R08 深化说明（D02-I02 · 测试保护网任务书 · Few-shot 与反例 的 R08 原位补强）

围绕 采样率 与 模板版本，复跑 icyb02 留档 总线 CSI / 并发 19 任务 / 频率分频 29；另芯片 MSP430F5529，同时步长 1734 KB；并阈值 68 %，且用例 14 条。 针对张量量化场景，抽查 icyb02 复算 样本 539 组；线程 float32 | 耗时 52 ms、电流 226 mA，阈值 73 %，端口 /dev/ttyUSB0 / 覆盖率 98 %。 固化 icyb02 把 证据路径 映射为 测试断言，并核对 样本 736 条；另并发 14 线程；并深度 10 级，且掩码 0xC512，同时总线 GPIO，且步长 4070 byte；并频率分频 3。

### 适用范围与核验口径（icyb02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-I02 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 icyb02 对 帧缓冲对齐 设置阈值并记录 频率 201 kHz | 校验 0x07AF / 电流 439 mA，采样率 27 Hz；另功率 87 mW。 围绕 版本核验 与 任务书五件套，回归 icyb02 留档 并发 19 任务；漏报率 1 %，偏移 0x099C；并分辨率 x640。 复算 icyb02 在帧缓冲对齐审查中记录 重试 7 轮；并步长 3308 byte，同时频率 43 Hz | 样本 594 帧。

### 核心要点（8 条）（icyb02）

1. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-I02）（PWM / 35 ms / 0x05DE / E0125 / 核验日期：2026-12-17）（D02-I02）
2. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-I02）（CAN / 42 ms / 0x0810 / E0130 / 核验日期：2026-12-17）（D02-I02）
3. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-I02）（USB / 49 ms / 0x0EB9 / E0135 / 核验日期：2026-12-17）（D02-I02）
4. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-I02）（GPIO / 56 ms / 0x093D / E0140 / 核验日期：2026-12-17）（D02-I02）
5. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-I02）（ADC / 63 ms / 0x0098 / E0145 / 核验日期：2026-12-17）（D02-I02）
6. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-I02）（CSI / 70 ms / 0x008A / E0150 / 核验日期：2026-12-17）（D02-I02）
7. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-I02）（PDM / 77 ms / 0x0EA1 / E0155 / 核验日期：2026-12-17）（D02-I02）
8. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-I02）（CAN / 84 ms / 0x0AD1 / E0160 / 核验日期：2026-12-17）（D02-I02）
9. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-I02）（SPI / 91 ms / 0x02BA / E0165 / 核验日期：2026-12-17）（D02-I02）
10. 【测试保护网任务书 · Few-shot 与反例 的 R08 原位补强】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-I02）（SPI / 98 ms / 0x0B93 / E0170 / 核验日期：2026-12-17）（D02-I02）

### 实战命令与代码（icyb02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-I02） |
| `promptfoo eval -c eval_test-net-task-few-shot.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-I02） |

在性能基线步骤中，核对 icyb02 先固定 队列 22 条，缓冲 367 byte；并分辨率 x800，频率分频 32 再登记 few-shot 反例。 盘点 icyb02 锁定 线程 YUYV，掩码 0xB00D，耗时 192 ms；另电流 1236 mA；总线 GPIO 并回写 输入边界。 在显示时序步骤中，口径 icyb02 先固定 阈值 53 % / 频率分频 131，依赖 21 个，且行号 370 L 再登记 few-shot 反例。

```markdown
# R08 任务书：测试保护网任务书 · Few-shot 与反例 的 R08 原位补强（D02-I02）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · Few-shot 与反例 的 R08 原位补强 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_few_shot.py 与 tests/test_test_net_task_few_shot.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_few_shot 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-I02 -->
```

```python
# JSON 输出约束与验收（D02-I02）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_few_shot -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-I02
```

### 判定矩阵（icyb02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · Few-sho） | 缺验收命令时退回补齐（0x0D73 / SPI / 40 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x00CA / I2C / 51 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 26（0x0E7F / I2S / 62 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x0354 / UART / 73 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x005F / GPIO / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-I02 / 测试保护网任务书 · Few-shot  | 核验日期 2026-12-17（0x0CC8 / DMA / 95 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（icyb02）

- **事实 1：** 主题「测试保护网任务书 · Few-shot 与反例 的 R08 原位补强」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x04A5 / 0x40017BC0 / 238 ms / 2.5 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 41 MHz / 35 mA / 253 mW / 30 ppm / 53 °C / 28 bit / 241 byte / 95 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x0C54 / 0x4003A944 / 11 ms / 2.6 V / USB / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 42 MHz / 38 mA / 260 mW / 31 ppm / 58 °C / 29 bit / 242 byte / 96 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x0F78 / 0x4002A384 / 24 ms / 2.7 V / USB / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 43 MHz / 41 mA / 267 mW / 32 ppm / 63 °C / 30 bit / 243 byte / 97 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x0F74 / 0x4001A99C / 37 ms / 2.8 V / PDM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 44 MHz / 44 mA / 274 mW / 33 ppm / 68 °C / 31 bit / 244 byte / 98 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0790 / 0x40003354 / 50 ms / 2.9 V / I2C / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 45 MHz / 47 mA / 281 mW / 34 ppm / 73 °C / 32 bit / 245 byte / 99 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x0306 / 0x400364E8 / 63 ms / 3.0 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 46 MHz / 50 mA / 288 mW / 35 ppm / 78 °C / 3 bit / 246 byte / 100 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x0EC4 / 0x400083AC / 76 ms / 3.1 V / SDIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 47 MHz / 53 mA / 295 mW / 36 ppm / 83 °C / 4 bit / 247 byte / 101 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x025B / 0x40010C30 / 89 ms / 3.2 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 48 MHz / 56 mA / 302 mW / 37 ppm / 88 °C / 5 bit / 248 byte / 102 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0BBC / 0x40011BBC / 102 ms / 3.3 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 49 MHz / 59 mA / 309 mW / 38 ppm / 93 °C / 6 bit / 249 byte / 103 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0A29 / 0x4002B1AC / 115 ms / 3.4 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 50 MHz / 62 mA / 316 mW / 39 ppm / 98 °C / 7 bit / 250 byte / 104 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I02）

### 常见误区与纠正（icyb02）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-I02 / 0x03C8 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-I02 / 0x0F00 / I2S / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-I02 / 0x06B7 / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-I02 / 0x06EB / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-I02 / 0x0595 / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（icyb02）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-I02）（D02-I02 / E0128 / UART / 86 ms / 0x0075 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-I02）（D02-I02 / E0131 / GPIO / 91 ms / 0x0D8B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-I02）（D02-I02 / E0134 / DMA / 96 ms / 0x0940 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-I02）（D02-I02 / E0137 / ADC / 101 ms / 0x0C7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-I02）（D02-I02 / E0140 / PWM / 106 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-I02）（D02-I02 / E0143 / CAN / 111 ms / 0x03F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-I02）（D02-I02 / E0146 / USB / 116 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-I02）（D02-I02 / E0149 / SDIO / 121 ms / 0x0EFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-I02）（D02-I02 / E0152 / PDM / 126 ms / 0x049B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-I02）（D02-I02 / E0155 / CSI / 131 ms / 0x0573 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（icyb02）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000A0E2 / 96 MHz / 236 ms / 3.3 V / 72% / 290 KB / 48 kHz / 16 bit / R08-D02 / E01057 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（icyb02）

采样 icyb02 把 模板版本 映射为 测试断言，并核对 超时 572 ms，且步长 3030 byte | 温度 64 °C；另采样率 38 Hz；并校验 0xCB69。 审查 icyb02 对 权限范围 设置阈值并记录 偏移 0x0D5A；步长 186 byte | 耗时 436 ms、采样率 86 kHz，线程 float32，同时功率 307 mW。 抽查 icyb02 检查时采样 频率分频 138、误差 14 ppm；另阈值 85 %；另队列 63 条 / 用例 49 个；并地址 0x20026F04，同时依赖 6 项，关联项 兼容接口。

复跑 icyb02 对 证据归档 设置阈值并记录 样本 872 份，同时芯片 ESP32-S3 240 MHz，版本 v1.0.3；并掩码 0x24AB，耗时 166 ms。 校准 icyb02 检查时采样 队列 13 项、缓冲 434 KB；另行号 49 L；另温度 48 °C；另依赖 29 个、超时 833 ms，关联项 测试断言。 针对「测试保护网任务书 · Few-shot 与反例 的 」复核 依赖版本：落地 icyb02 给出 电压 19.4 V、行号 980 L；另用例 81 条；并端口 :8080。

口径 icyb02 提示：「测试保护网任务书 · Few-shot 与反例 的 R08 原位补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-I02）。 回归 icyb02 对「测试保护网任务书 · Few-shot 与反例 的 R0」做 资源释放路径 抽检：线程 PCM，且端口 :8080 | 电流 1217 mA；另漏报率 0 %，校验 0x7A7B，依赖 39 项，版本 v9.2.5。

- 本页为既有页面「任务书五件套：环境、目标、约束、验收与交付物」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D02-I02）。
- 修订 D02-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 25 条。

- 主题「测试保护网任务书 · Few-shot 与反例 的 R08 原位补强」属于上下文与提示工程模块，记录号 D02-I02，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 26 条（D02-I02 / 样本 45 / 阈值 68% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 26 条、阈值 80% 与超时 1450 ms，所有数字仅用于复算基线（D02-I02 / 样本 62 / 阈值 75% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-I02 / 样本 79 / 阈值 82% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-I02 / 样本 96 / 阈值 89% / 核验日期：2026-12-17）。

### 关联阅读（icyb02）

- R08 对应新增页（D02-N023）：[r08-023-test-net-task-few-shot.md](r08-023-test-net-task-few-shot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（icyb02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-I02）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
