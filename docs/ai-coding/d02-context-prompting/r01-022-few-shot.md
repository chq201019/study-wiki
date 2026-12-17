---
title: "Few-shot 示例数量与边际收益"
description: "Few-shot 示例数量与边际收益：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r01", "上下文与提示工程", "round/r04", "r04-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Prompt Injection Prevention Cheat Sheet · https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP GenAI · LLM01 Prompt Injection · https://genai.owasp.org/llmrisk/llm01-prompt-injection/ · 2025/2026 版本页 · 核验日期：2026-12-16"
  - "Microsoft Learn · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/learn/getting-started-step-by-step · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r04: 第2层R04
r04_inplace: true
---

# Few-shot 示例数量与边际收益

「Few-shot 示例数量与边际收益」要解决的问题不是多知道几个技巧，而是把任务书五件套、上下文分层与预算、few-shot、输出格式、验收约束、提示注入隔离与模板库变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **反例设计。** 谈到反例设计，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 把不可信数据封装的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 当需求发生变化时，反例设计也是影响分析的入口：先看变更触及哪些约束与验收项。 将验收命令清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
2. **可判定目标。** 「Few-shot 示例数量与边际收益」的实践表明，越早明确可判定目标，后续越不容易在无关细节上反复消耗注意力。 把输出格式约定相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 如果只把可判定目标当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 下次同类任务开始前先阅读Few-shot 样例集，确认上次的遗留项是否已经关闭。
3. **Schema 校验。** 当团队同时处理约束与禁区与Token 预算时，Schema 校验帮助大家使用一致的术语、格式和验收口径。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 对初学者来说，Schema 校验是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **计划先行。** 针对「Few-shot 示例数量与边际收益」，计划先行首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在为嵌入式项目设计验收命令里处理计划先行时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **不可信数据封装。** 面向为嵌入式项目设计验收命令落地不可信数据封装时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 把不可信数据封装纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
6. **交付物定义。** 在用 few-shot 约束寄存器配置格式的复核环节，交付物定义通常对应一条可勾选的检查项和一个明确的证据存放位置。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 处理「Few-shot 示例数量与边际收益」时，先把交付物定义的合格标准写出来，再讨论用什么工具或模型去完成。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
7. **环境与版本信息。** 从风险控制视角看，环境与版本信息是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 围绕「Few-shot 示例数量与边际收益」展开工作时，环境与版本信息应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 当为 JSON 输出设计 Schema 与重试涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
8. **提示注入隔离。** 「Few-shot 示例数量与边际收益」中容易出现的问题，大多可以追溯到提示注入隔离没有被写清、没有被检查或没有被归档。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 把提示注入隔离沉淀为模板后，新人不必从零理解「Few-shot 示例数量与边际收益」，照着字段填写并核对即可上手。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。

## 原理与操作框架

### 适用边界与前置条件
面向为团队建立可复用提示模板库落地反例设计时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。记录「Few-shot 示例数量与边际收益」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「Few-shot 示例数量与边际收益」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为团队建立可复用提示模板库 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新输出 Schema，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 反例设计 | 反例设计的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 可判定目标 | 可判定目标的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 计划先行 | 计划先行的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「Few-shot 示例数量与边际收益」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "Few-shot 示例数量与边际收益",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为输出 Schema的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 约束是否列出允许修改的路径
- [ ] 目标是否能被一条命令判定
- [ ] 上下文是否只保留高信号片段
- [ ] 输出格式是否有校验器
- [ ] 是否写明工具链与芯片版本
- [ ] 对「Few-shot 示例数量与边际收益」的每个结论标注来源、核验日期与适用版本
- [ ] 确认输出 Schema已归档，且为团队建立可复用提示模板库中的关键步骤可复现

## 常见误区与纠正

1. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：对比：三轮不收敛喊停 vs 无限补丁](./r01-deepen-022-comparison.md)
- 同模块关联：[反例在提示中的正确用法](./r01-023-counterexample.md)
- 同模块关联：[输出格式：Markdown 结构约定](./r01-027-markdown.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（上下文与提示工程 · D02-inplace-012）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「Few-shot 示例数量与边际收益」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」追加 10 条可核验事实、8 条新要点、D02 模块模板、反例与检查清单，并与 [R04 对应页](r04-012-token-budget-pwm-deadtime.md) 双向互链。

面对「Few-shot 示例数量与边际收益」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4…」展开。 本页记录 D02-inplace-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

### 本页信息卡：Few-shot 示例数量与边际收益（D02-inplace-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D02-inplace-012 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）为场景，给出任务书五件套、模板… · 记录 D02-inplace-012 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D02-inplace-012 · 记录 D02-inplace-012 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D02-inplace-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-inplace-012 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D02-inplace-012） · 记录 D02-inplace-012 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-inplace-012 |

### 可核验事实清单（10 项）（D02-inplace-012）

- **事实 1：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 2：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 3：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 4：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 5：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 6：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 7：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3211/4095、Vref 3300 mV 换算约 2587 mV；PWM 周期 4211 tick、占空比 107‰ 对应比较值 451（D02-inplace-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）

### 场景拆解与适用边界（D02-inplace-012）

本页处理「Few-shot 示例数量与边际收益」中的具体环节——「按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出…」，所有建议都落到命令、表格、代码块或检查项上。

本页 r01-022-few-shot 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D02-inplace-012）。

页面 D02-inplace-012 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3211/4095、Vref 3300 mV → 2587 mV；周期 4211 tick、占空比 107‰ → 比较值 451；3411 mA 经 21 mΩ 检流 → 716 mV；输入 1511 token、输出 711 token 按 0.30/1.20 美元每百万 token 估算 $0.001306。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「Few-shot 示例数量与边际收益」）。

### R04 要点（8 条，D02-inplace-012）

1. **范围与完成定义。** 在「Few-shot 示例数量与边际收益」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。 记录 D02-inplace-012 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D02-inplace-012）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Few-shot 示例数量与边际收益」）。 本页输入标识 r01-022-few-shot，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…），再引用 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「Few-shot 示例数量与边际收益」）。 核验口径 D02-inplace-012：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Few-shot 示例数量与边际收益」）。 步骤记录 D02-inplace-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「Few-shot 示例数量与边际收益」的验收把 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。 通过标准（D02-inplace-012）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「Few-shot 示例数量与边际收益」）。
6. **失败模式与纠偏。** 最常见失误是把 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 当成小问题跳过，结果在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「Few-shot 示例数量与边际收益」）。 反例记录（D02-inplace-012）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Few-shot 示例数量与边际收益」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Few-shot 示例数量与边际收益」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D02-inplace-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Few-shot 示例数量与边际收益」）。 复查安排（D02-inplace-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「Few-shot 示例数量与边际收益」）。

### 任务书五件套与预算测算：PWM 死区（D02-inplace-012）

```markdown
# R04 任务书模板（D02-inplace-012）：Few-shot 示例数量与边际收益
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 /…
- 对象：STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM / PWM 死区与互补输出；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉
- 寄存器/外设：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…
- 手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-inplace-012）

| 预算项 | 估算方式 | D02-inplace-012 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 351 token |
| 任务书 | 五件套 + 验收命令 | 361 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1097 token |
| 输出预算 | diff + 测试摘要 | 575 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 Few-shot 示例数量与边际收益 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-inplace-012 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 TIM1_CCMR/CCER/CCR… | D02-inplace-012 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存… | 失败日志原样保留 |

### 检查维度对照：Few-shot 示例数量与边际收益（D02-inplace-012）

| 检查维度 | 「Few-shot 示例数量与边际收益」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-inplace-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-inplace-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-inplace-012） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D02-inplace-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-inplace-012 |

### 反例与修正（D02-inplace-012）

1. **误区（D02-inplace-012）：** 在「Few-shot 示例数量与边际收益」中把「按输入输出与工具返回估算 token 并预留重试余量；以 PWM…」当口号，没有写成可执行验收标准（D02-inplace-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D02-inplace-012）：** 处理「Few-shot 示例数量与边际收益」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D02-inplace-012）；**纠正：** 为 D02-inplace-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-inplace-012）：** 撰写「Few-shot 示例数量与边际收益」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-inplace-012）；**纠正：** 回到 D02-inplace-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-inplace-012）：** 推进「Few-shot 示例数量与边际收益」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-inplace-012）；**纠正：** 对 D02-inplace-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-inplace-012）：** 交付「Few-shot 示例数量与边际收益」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-inplace-012）；**纠正：** 为 D02-inplace-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D02-inplace-012）

- [ ] 已写明「Few-shot 示例数量与边际收益」的范围、禁止项与完成定义（D02-inplace-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）

### 深化与延伸（D02-inplace-012）

- R04 对应新页：[r04-012-token-budget-pwm-deadtime.md](r04-012-token-budget-pwm-deadtime.md)
- 同模块关联：[r01-020-context-handoff.md](r01-020-context-handoff.md)（补充：见「Few-shot 示例数量与边际收益」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「Few-shot 示例数量与边际收益」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Few-shot 示例数量与边际收益」）

### 来源与核验日期（D02-inplace-012）

以下来源用于「Few-shot 示例数量与边际收益」R04 原位补充的口径核对（记录 D02-inplace-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-012）（补充：见「Few-shot 示例数量与边际收益」）
