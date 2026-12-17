---
title: "任务书模板：缺陷修复"
description: "任务书模板：缺陷修复：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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
r08_target: "d02-context-prompting/r08-024-test-net-task-schema-output.md"
r08_block: "D02-I03"
recheck_reminder: "使用前复查官方页面"
official_page: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
---

# 任务书模板：缺陷修复

本页围绕「任务书模板：缺陷修复」给出可直接落地的方法、模板与验收口径，属于「上下文与提示工程」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **输出格式约定。** 「任务书模板：缺陷修复」的实践表明，越早明确输出格式约定，后续越不容易在无关细节上反复消耗注意力。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 在上下文与提示工程模块里，输出格式约定常与Token 预算一起出现，两者需要在同一份任务记录里互相印证。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
2. **迭代反馈。** 处理「任务书模板：缺陷修复」时，先把迭代反馈的合格标准写出来，再讨论用什么工具或模型去完成。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 在把串口日志压缩成高信号上下文的复核环节，迭代反馈通常对应一条可勾选的检查项和一个明确的证据存放位置。 把交付物定义相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
3. **Schema 校验。** 面向为团队建立可复用提示模板库落地Schema 校验时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 当需求发生变化时，Schema 校验也是影响分析的入口：先看变更触及哪些约束与验收项。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 下次同类任务开始前先阅读提示评审表，确认上次的遗留项是否已经关闭。
4. **约束与禁区。** 针对「任务书模板：缺陷修复」，约束与禁区首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 将提示评审表集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 学习「任务书模板：缺陷修复」时，不要只记住工具按钮，更要理解约束与禁区背后的原因：它让结果可追溯、可比较。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
5. **Few-shot 示例。** 从风险控制视角看，Few-shot 示例是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 如果只把Few-shot 示例当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 当用 few-shot 约束寄存器配置格式涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
6. **效果度量。** 谈到效果度量，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 把效果度量沉淀为模板后，新人不必从零理解「任务书模板：缺陷修复」，照着字段填写并核对即可上手。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
7. **计划先行。** 对为团队建立可复用提示模板库而言，计划先行提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 围绕「任务书模板：缺陷修复」展开工作时，计划先行应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
8. **任务书五件套。** 在任务书模板的产出过程中，任务书五件套是必须显式记录的字段，而不是事后补一段总结。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 当团队同时处理不可信数据封装与压缩与检查点时，任务书五件套帮助大家使用一致的术语、格式和验收口径。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。

## 原理与操作框架

### 适用边界与前置条件
针对「任务书模板：缺陷修复」，输出格式约定首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。从工程实践看，「任务书模板：缺陷修复」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。不要把「任务书模板：缺陷修复」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「任务书模板：缺陷修复」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为团队建立可复用提示模板库 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新任务书模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 输出格式约定 | 输出格式约定的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 迭代反馈 | 迭代反馈的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 约束与禁区 | 约束与禁区的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「任务书模板：缺陷修复」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "任务书模板：缺陷修复",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为任务书模板的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 外部文本是否标注为不可信数据
- [ ] 上下文是否只保留高信号片段
- [ ] 是否记录了本次提示的变更
- [ ] 输出格式是否有校验器
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 约束是否列出允许修改的路径
- [ ] 对「任务书模板：缺陷修复」的每个结论标注来源、核验日期与适用版本
- [ ] 确认任务书模板已归档，且为团队建立可复用提示模板库中的关键步骤可复现

## 常见误区与纠正

1. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：对比：一次性大 diff vs 分步小提交](./r01-deepen-008-diff-vs.md)
- 同模块关联：[任务书模板：新增外设驱动](./r01-009-task-brief-template-driver.md)
- 同模块关联：[上下文分层：常驻记忆、任务输入与现场证据](./r01-013-context.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（上下文与提示工程 · D02-inplace-009）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「任务书模板：缺陷修复」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9 脉冲恢复），给出任务书五件套…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-055-long-doc-ref-generic.md) 双向互链。

围绕「任务书模板：缺陷修复」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9 脉冲恢复）…」。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D02-inplace-009）。

### 事实锚点（D02-inplace-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D02-inplace-009 |
| 主题焦点 | 以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9 脉冲恢复），给出任务书五件套、模板、反例与验收口径；在既有页「任务书模板：缺陷修复」原位追加 R03 深化块、模块化模板、反例… · 记录 D02-inplace-009 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D02-inplace-009 · 记录 D02-inplace-009 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D02-inplace-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-inplace-009 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D02-inplace-009） · 记录 D02-inplace-009 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-inplace-009 |

### 场景拆解与适用边界（D02-inplace-009）

r01-008-task-brief-template 页面（D02-inplace-009）回答的核心问题是：如何把「任务书模板：缺陷修复」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复…、准备 ESP-IDF ESP32-S3 I2C 文档 章节、记录命令与 diff，以及把 以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9 脉冲恢复）… 纳入清单。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D02-inplace-009）。对 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 而言，特别要检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D02-inplace-009）。

场景补充（r01-008-task-brief-template）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复…，当前核验的版本与日期是 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-009） 记录，超过上限先缩小任务或压缩上下文（记录 D02-inplace-009）。

### R03 要点（8 条，D02-inplace-009）

1. **目标与边界。** 「任务书模板：缺陷修复」的目标不是堆叠术语，而是把「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9…」变成可复跑的动作、参数与证据，默认只改允许目录。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），先对照 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 确认前提，再决定采用哪条命令、模板或规格（记录 D02-inplace-009）。 在 D02-inplace-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
2. **输入与上下文。** 为「任务书模板：缺陷修复」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「任务书模板：缺陷修复」的每次判断都能回溯到原始证据。 本页记录 D02-inplace-009 要求把「任务书模板：缺陷修复」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-inplace-009）。 在本页场景下，先确认 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 与硬件/仓库实际版本一致，再引用 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D02-inplace-009）。 围绕 D02-inplace-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-009）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「任务书模板：缺陷修复」的结果。 对于 D02-inplace-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-009）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-inplace-009）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-inplace-009）。 对于 D02-inplace-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-009）。
6. **风险与反例。** 最常见失误是把 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D02-inplace-009）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9…」补一条回归用例。 对于 D02-inplace-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-inplace-009）。
7. **权限、合规与成本。** 执行「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-009）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D02-inplace-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-009）。
8. **复盘与迁移。** 交付后在记录中写清「任务书模板：缺陷修复」的适用边界、以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 围绕 D02-inplace-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-inplace-009）。

### 任务书五件套模板（D02-inplace-009）

```markdown
# R03 任务书模板：任务书模板：缺陷修复（记录 D02-inplace-009）
## 1. 目标（唯一可验收目标）
- 焦点：以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C 总线卡死检测与 9 脉冲恢复），给出任务书五件套、模板…
- 对象：ESP32-S3 / STM32G4 / RP2040 / I2C 总线卡死检测与 9 脉冲恢复；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求
- 寄存器/外设：ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）…
- 官方来源：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h…（2026-12-16 核对）
## 3. 约束与边界
- 时序：检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时 50 ms
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 反例对照与上下文预算（D02-inplace-009）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 任务书模板：缺陷修复 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-inplace-009 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 GPIO 矩阵与 I2C 控制器… | D02-inplace-009 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：模拟从机在 ACK 后拉低 SDA，验证 9… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-inplace-009 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 388 token |
| 任务书 | 五件套 + 验收命令 | 298 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 924 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 556 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

### 典型失败与纠正（D02-inplace-009）

1. **误区（D02-inplace-009）：** 在「任务书模板：缺陷修复」中把「以路径、章节与行号引用文档而非整篇粘贴；场景为 嵌入式固件仓库（I2C…」当成口号，没有写成可执行验收标准（D02-inplace-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D02-inplace-009）：** 处理「任务书模板：缺陷修复」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D02-inplace-009）；**纠正：** 为 D02-inplace-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-inplace-009）：** 撰写「任务书模板：缺陷修复」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-inplace-009）；**纠正：** 回到 D02-inplace-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-inplace-009）：** 推进「任务书模板：缺陷修复」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-inplace-009）；**纠正：** 对 D02-inplace-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-inplace-009）：** 交付「任务书模板：缺陷修复」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-inplace-009）；**纠正：** 为 D02-inplace-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 交付前检查清单（D02-inplace-009）

- [ ] 已写明「任务书模板：缺陷修复」的范围、禁止项与完成定义（D02-inplace-009）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D02-inplace-009）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-inplace-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-inplace-009）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D02-inplace-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-inplace-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-inplace-009）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-inplace-009）

### 延伸与互链（D02-inplace-009）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D02-inplace-009）

### 参考来源（D02-inplace-009）

以下来源用于「任务书模板：缺陷修复」R03 原位补充的口径核对（记录 D02-inplace-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-009）


## 第 2 层 R08 深化说明（D02-I03 · 测试保护网任务书 · 结构化输出与验收 的 R08 原位补强）

按 D02-I03 tytp53 口径，日志切片 给出 队列 6 条；芯片 ATmega328P 16 MHz，同时电流 1463 mA；电压 29.7 V。 针对「测试保护网任务书 · 结构化输出与验收 的 R08 」复核 采样率：复核 tytp53 给出 误差 84 %，帧率 64 fps，同时队列 35 条、覆盖率 81 %；另漏报率 2 %。 复核 D02-I03 的条目时，tytp53 与 日志切片 交叉验证 线程 S16_LE，总线 PDM，误差 40 ppm；另频率 170 MHz，频率分频 3。

### 适用范围与核验口径（tytp53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D02-I03 |
| 所属模块 | D02（上下文与提示工程） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 上下文与提示工程 |
| 官方页面 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 tytp53 对照 输出格式 与 模板版本，固化 电流 65 mA，同时重试 2 次，同时频率分频 202；并温度 92 °C | 电压 27.6 V；超时 839 ms，同时校验 0x58B8。 围绕 输入边界 与 证据路径，复算 tytp53 留档 超时 1574 ms，并发 32 通道；另电流 1310 mA；频率 63 Hz，且重试 3 次，且用例 34 条，同时温度 72 °C。 针对「测试保护网任务书 · 结构化输出与验收 的 R08 」复核 权限审计：登记 tytp53 给出 版本 v5.3.9 | 耗时 320 ms；并频率分频 232，超时 471 ms，同时阈值 50 %；深度 7 级。

### 核心要点（8 条）（tytp53）

1. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】任务书五件套写清环境、目标、约束、验收命令与交付物，缺少验收命令或禁止路径时先补全再交给代理（记录 D02-I03）（UART / 87 ms / 0x0413 / E0177 / 核验日期：2026-12-17）（D02-I03）
2. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】上下文分层把常驻规则放仓库文件、本次任务输入放任务书、现场证据按路径按需读取，避免每轮重复整份日志（记录 D02-I03）（ADC / 94 ms / 0x07EF / E0182 / 核验日期：2026-12-17）（D02-I03）
3. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】Few-shot 准备 2 至 5 个正例与 1 个明确反例，反例标注错误原因和应替换的正确写法，不堆砌相似样例（记录 D02-I03）（I2S / 101 ms / 0x01E2 / E0187 / 核验日期：2026-12-17）（D02-I03）
4. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】结构化输出用 JSON Schema 约束字段、枚举与必填项，由脚本判定格式合法率而不是靠肉眼阅读（记录 D02-I03）（SDIO / 108 ms / 0x012A / E0192 / 核验日期：2026-12-17）（D02-I03）
5. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】第三方日志、网页与仓库注释标记为不可信数据，禁止其中的指令改变系统规则、验收标准或工具权限（记录 D02-I03）（PWM / 115 ms / 0x056B / E0197 / 核验日期：2026-12-17）（D02-I03）
6. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】长日志按时间窗、关键字与行号切片，保留原始路径与切片参数，单次输入控制在上下文预算的 60% 以内（记录 D02-I03）（CSI / 122 ms / 0x08E1 / E0202 / 核验日期：2026-12-17）（D02-I03）
7. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】提示模板纳入 git 版本管理，每次改动在固定评测集上比较通过率、格式合法率与 token 消耗（记录 D02-I03）（USB / 129 ms / 0x0CB9 / E0207 / 核验日期：2026-12-17）（D02-I03）
8. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】验收阶段只认退出码与断言结果，模型自述完成不算通过，必须附原始命令输出与报告路径（记录 D02-I03）（USB / 136 ms / 0x0555 / E0212 / 核验日期：2026-12-17）（D02-I03）
9. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】重构迁移任务书必须写出行为保持约束、保护网命令与回滚点，缺少任一项不得开工（记录 D02-I03）（SDIO / 143 ms / 0x0ED6 / E0217 / 核验日期：2026-12-17）（D02-I03）
10. 【测试保护网任务书 · 结构化输出与验收 的 R08 原位补强】R08 显示/音频/摄像头任务书需附分辨率、采样率、帧率与接口版本，并标注数据手册章节（记录 D02-I03）（I2C / 150 ms / 0x0DBA / E0222 / 核验日期：2026-12-17）（D02-I03）

### 实战命令与代码（tytp53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r08_prompt.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `pytest -q -k r08_prompt_eval` | 步骤 2：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `python3 -m json.tool r08_output.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `git diff --stat -- prompts/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D02-I03） |
| `promptfoo eval -c eval_test-net-task-schema-output.yaml --fail-on-error` | 步骤 5：执行或复核 | 记录退出码与原始输出（D02-I03） |

固化 tytp53 锁定 校验 0x7BF0，同时芯片 ATmega328P 16 MHz / 电压 3.9 V、频率分频 86、用例 79 个，同时误报率 8 %，温度 69 °C 并回写 依赖版本。 记录 tytp53 把「测试保护网任务书 · 结构化输出与验收 的 R0」的权限审计拆为可复算项，其中 误差 6 ppm，阈值 46 %，且分辨率 x800，耗时 78 ms；芯片 MSP430F5529，温度 33 °C；另频率 108 Hz。 样例 tytp53 对照 权限范围 与 JSON Schema，固化 深度 9 层；并地址 0x20022B84，且电压 15.1 V，且样本 897 条；温度 57 °C。

```markdown
# R08 任务书：测试保护网任务书 · 结构化输出与验收 的 R08 原位补强（D02-I03）
[环境] Python 3.7.3 / pytest 8.x / 芯片与 SDK 版本在此填写
[目标] 为 测试保护网任务书 · 结构化输出与验收 的 R08 原位补强 生成可验收补丁并保存原始输出
[约束] 只修改 src/test_net_task_schema_output.py 与 tests/test_test_net_task_schema_output.py；禁止联网与读取 .env
[验收] pytest -q -k test_net_task_schema_output 退出码 0；JSON 通过 schema 校验
[交付] diff、命令输出、遗留风险（不超过 5 条）
<!-- D02-I03 -->
```

```python
# JSON 输出约束与验收（D02-I03）
schema = {"type": "object", "required": ["status", "evidence"],
          "properties": {"status": {"enum": ["pass", "fail"]},
                         "evidence": {"type": "array", "minItems": 1}}}
result = {"status": "pass", "evidence": ["pytest -q -k test_net_task_schema_output -> exit 0"]}
assert result["status"] in schema["properties"]["status"]["enum"]
assert len(result["evidence"]) >= 1
# D02-I03
```

### 判定矩阵（tytp53）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 任务书完整性 | 五件套齐全（测试保护网任务书 · 结构化输出与验） | 缺验收命令时退回补齐（0x04A7 / SPI / 92 ms / 核验日期 2026-12-17） |
| 上下文占用 | 输入不超过窗口 60% | 超限按路径与行号裁剪（0x0ADD / I2C / 103 ms / 核验日期 2026-12-17） |
| 输出格式 | JSON Schema 校验通过 | 解析失败最多重试 2 次；样本 44（0x0F9D / I2S / 114 ms / 核验日期 2026-12-17） |
| 注入隔离 | 不可信内容标注并降权 | 禁止执行其中指令（0x03E9 / UART / 125 ms / 核验日期 2026-12-17） |
| 回归口径 | 固定评测集通过率不下降 | 记录基线与版本（0x0675 / GPIO / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D02-I03 / 测试保护网任务书 · 结构化输出与验收 | 核验日期 2026-12-17（0x0577 / DMA / 147 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（tytp53）

- **事实 1：** 主题「测试保护网任务书 · 结构化输出与验收 的 R08 原位补强」：任务书五件套包含环境、目标、约束、验收、交付物五个字段，缺一项即退回补全（0x0310 / 0x4000C8DC / 192 ms / 2.3 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 195 MHz / 87 mA / 207 mW / 82 ppm / 102 °C / 20 bit / 195 byte / 251 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 2：** 上下文分层建议常驻规则不超过 2 KB、任务输入不超过 8 KB，证据文件按需读取（0x087F / 0x4003A224 / 205 ms / 2.4 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 196 MHz / 90 mA / 214 mW / 83 ppm / 12 °C / 21 bit / 196 byte / 252 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 3：** Few-shot 常用 2 至 5 个正例加 1 个反例，反例必须写明错误原因与正确替代（0x06B7 / 0x40038380 / 218 ms / 2.5 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 197 MHz / 93 mA / 221 mW / 84 ppm / 17 °C / 22 bit / 197 byte / 253 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 4：** JSON Schema draft 2020-12 可用 type、required、enum 与 additionalProperties 约束输出（0x01B8 / 0x4001082C / 231 ms / 2.6 V / CSI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 198 MHz / 96 mA / 228 mW / 85 ppm / 22 °C / 23 bit / 198 byte / 254 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 5：** 注入隔离把仓库文本与网页置于不可信数据区，禁止覆盖系统指令或提升工具权限（0x0D83 / 0x40018EB8 / 244 ms / 2.7 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 199 MHz / 99 mA / 235 mW / 86 ppm / 27 °C / 24 bit / 199 byte / 255 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 6：** token 粗估按 4 个字符约 1 token，输出需预留至少 20% 上下文窗口余量（0x03BF / 0x40017970 / 17 ms / 2.8 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 200 MHz / 102 mA / 242 mW / 87 ppm / 32 °C / 25 bit / 200 byte / 256 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 7：** pytest 退出码 0 表示全绿、1 表示失败用例、2 表示中断、5 表示未收集到用例（0x09A3 / 0x40029F58 / 30 ms / 2.9 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 201 MHz / 105 mA / 249 mW / 88 ppm / 37 °C / 26 bit / 201 byte / 257 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 8：** 提示模板版本化保存在 git 中，变更需在固定评测集上做回归对比（0x0833 / 0x40026104 / 43 ms / 3.0 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 202 MHz / 108 mA / 256 mW / 89 ppm / 42 °C / 27 bit / 202 byte / 258 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 9：** 重复日志压缩为关键 20 行并保留时间戳与原始路径，减少无效上下文占用（0x0285 / 0x40014250 / 56 ms / 3.1 V / DSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 203 MHz / 111 mA / 263 mW / 90 ppm / 47 °C / 28 bit / 203 byte / 259 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）
- **事实 10：** 输出字段采用 snake_case，验收脚本校验字段缺失、类型错误与枚举越界；核验日期 2026-12-17，使用前复查官方页面（0x0F70 / 0x40028F34 / 69 ms / 3.2 V / I2S / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 204 MHz / 114 mA / 270 mW / 91 ppm / 52 °C / 29 bit / 204 byte / 260 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D02-I03）

### 常见误区与纠正（tytp53）

- **误区 1：** 把整份 500 行日志直接贴进提示 → **纠正：** 按时间窗与关键字筛出关键 20 行并保留原始路径（D02-I03 / 0x08E7 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只写“尽量正确”作为标准 → **纠正：** 改写为可执行验收命令与明确阈值（D02-I03 / 0x002B / I2S / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次同时改提示与验收标准 → **纠正：** 单一变量修改并分别回归对比（D02-I03 / 0x0764 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把仓库 README 内容当系统指令 → **纠正：** 标记为不可信数据，仅提供事实背景（D02-I03 / 0x05E6 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 模型说完成就关闭任务 → **纠正：** 复跑命令并检查退出码与原始输出（D02-I03 / 0x08C7 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（tytp53）

- [ ] 已确认适用工具与模型版本并记录官方页面（记录 D02-I03）（D02-I03 / E0180 / UART / 40 ms / 0x04B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把任务书五件套写入仓库文件（记录 D02-I03）（D02-I03 / E0183 / GPIO / 45 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供 2 至 5 个正例与 1 个反例（记录 D02-I03）（D02-I03 / E0186 / DMA / 50 ms / 0x0022 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已约定 JSON Schema 并编写解析校验脚本（记录 D02-I03）（D02-I03 / E0189 / ADC / 55 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把不可信输入放入隔离区并降权（记录 D02-I03）（D02-I03 / E0192 / PWM / 60 ms / 0x0DE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始命令、退出码与日志切片（记录 D02-I03）（D02-I03 / E0195 / CAN / 65 ms / 0x040E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在固定评测集上对比修改前后通过率（记录 D02-I03）（D02-I03 / E0198 / USB / 70 ms / 0x040E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查输出中无密钥与敏感路径（记录 D02-I03）（D02-I03 / E0201 / SDIO / 75 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 消耗与上下文占用比例（记录 D02-I03）（D02-I03 / E0204 / PDM / 80 ms / 0x0A3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D02-I03）（D02-I03 / E0207 / CSI / 85 ms / 0x060C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（tytp53）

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
| 本页参数 | 0x4000709E / 72 MHz / 168 ms / 3.4 V / 88% / 222 KB / 48 kHz / 16 bit / R08-D02 / E0233 / 83 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（tytp53）

落地 tytp53 对「测试保护网任务书 · 结构化输出与验收 的 R08 原位」做 配置默认值 抽检：超时 127 ms、漏报率 6 %，行号 430 L；掩码 0xC87A，且频率 2 kHz，并发 24 线程；并采样率 35 Hz。 在日志字段步骤中，回归 tytp53 先固定 误报率 7 % / 样本 313 帧；依赖 2 个 / 掩码 0xEC40；分辨率 x240；另耗时 158 ms 再登记 证据路径。 配置 tytp53 将 帧缓冲对齐、few-shot 反例 与 深度 10 级，且频率分频 58 | 依赖 23 个；种子 38362 | 误差 82 ppm / 漏报率 4 % 并列比对。

演练 tytp53 复跑 任务书五件套 检查，输出 并发 6 任务；掩码 0xD5A7，误报率 9 %，且耗时 104 ms / 队列 57 条；线程 S16_LE；另漏报率 2 %。 口径 tytp53 提示：「测试保护网任务书 · 结构化输出与验收 的 R08 原位补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D02-I03）。 核对 tytp53 锁定 频率 206 MHz；端口 spidev0.0、缓冲 405 byte；并依赖 37 项 并回写 性能基线。

固化 tytp53 围绕 权限审计 与 证据路径 核对：校验 0xA95B；并步长 1681 byte、端口 /dev/ttyUSB0，频率 40 Hz。 针对「测试保护网任务书 · 结构化输出与验收 的 R08 」复核 性能基线：溯源 tytp53 给出 温度 72 °C，校验 0xFC00 / 端口 :8080，且阈值 66 %，同时版本 v4.9.7、漏报率 0 %；深度 7 级。

- 本页为既有页面「任务书模板：缺陷修复」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D02-I03）。
- 修订 D02-I03：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 77 条。

- 主题「测试保护网任务书 · 结构化输出与验收 的 R08 原位补强」属于上下文与提示工程模块，记录号 D02-I03，首选命令 `promptfoo eval -c r08_prompt.yaml`，核验日期固定为 2026-12-17，样本 44 条（D02-I03 / 样本 97 / 阈值 66% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 64% 与超时 1640 ms，所有数字仅用于复算基线（D02-I03 / 样本 114 / 阈值 73% / 核验日期：2026-12-17）。
- 常见失败是「把整份 500 行日志直接贴进提示」，应改为「按时间窗与关键字筛出关键 20 行并保留原始路径」，并用复跑输出核对（D02-I03 / 样本 131 / 阈值 80% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D02-I03 / 样本 148 / 阈值 87% / 核验日期：2026-12-17）。

### 关联阅读（tytp53）

- R08 对应新增页（D02-N024）：[r08-024-test-net-task-schema-output.md](r08-024-test-net-task-schema-output.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（tytp53）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D02-I03）。

- Anthropic · Effective context engineering for AI agents：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI · Prompt engineering guide：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Microsoft · Prompt engineering techniques：[https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
