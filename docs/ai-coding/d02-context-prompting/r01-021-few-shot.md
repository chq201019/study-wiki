---
title: "Few-shot 示例设计：什么算好示例"
description: "Few-shot 示例设计：什么算好示例：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

# Few-shot 示例设计：什么算好示例

本页围绕「Few-shot 示例设计：什么算好示例」给出可直接落地的方法、模板与验收口径，属于「上下文与提示工程」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **计划先行。** 对把一个模糊的驱动迁移需求改写成任务书而言，计划先行提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 如果只把计划先行当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
2. **反例设计。** 在在多轮排错中裁剪和重组上下文的复核环节，反例设计通常对应一条可勾选的检查项和一个明确的证据存放位置。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在上下文与提示工程模块里，反例设计常与提示评审一起出现，两者需要在同一份任务记录里互相印证。 把提示评审相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
3. **效果度量。** 「Few-shot 示例设计：什么算好示例」的实践表明，越早明确效果度量，后续越不容易在无关细节上反复消耗注意力。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 面向为嵌入式项目设计验收命令落地效果度量时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把上下文分层的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
4. **模板版本化。** 「Few-shot 示例设计：什么算好示例」中容易出现的问题，大多可以追溯到模板版本化没有被写清、没有被检查或没有被归档。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 对初学者来说，模板版本化是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
5. **Token 预算。** 围绕「Few-shot 示例设计：什么算好示例」展开工作时，Token 预算应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 从风险控制视角看，Token 预算是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
6. **交付物定义。** 处理「Few-shot 示例设计：什么算好示例」时，先把交付物定义的合格标准写出来，再讨论用什么工具或模型去完成。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 在Few-shot 样例集的产出过程中，交付物定义是必须显式记录的字段，而不是事后补一段总结。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
7. **输出格式约定。** 谈到输出格式约定，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 当团队同时处理可判定目标与交付物定义时，输出格式约定帮助大家使用一致的术语、格式和验收口径。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
8. **压缩与检查点。** 把压缩与检查点沉淀为模板后，新人不必从零理解「Few-shot 示例设计：什么算好示例」，照着字段填写并核对即可上手。 当为团队建立可复用提示模板库涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 当需求发生变化时，压缩与检查点也是影响分析的入口：先看变更触及哪些约束与验收项。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。

## 原理与操作框架

### 适用边界与前置条件
把计划先行纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「Few-shot 示例设计：什么算好示例」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 用 few-shot 约束寄存器配置格式 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新任务书模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 计划先行 | 计划先行的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 反例设计 | 反例设计的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 效果度量 | 效果度量的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模板版本化 | 模板版本化的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「Few-shot 示例设计：什么算好示例」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 任务书：Few-shot 示例设计：什么算好示例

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
- 把输出保存为任务书模板的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 目标是否能被一条命令判定
- [ ] 输出格式是否有校验器
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 是否记录了本次提示的变更
- [ ] 约束是否列出允许修改的路径
- [ ] 外部文本是否标注为不可信数据
- [ ] 对「Few-shot 示例设计：什么算好示例」的每个结论标注来源、核验日期与适用版本
- [ ] 确认任务书模板已归档，且用 few-shot 约束寄存器配置格式中的关键步骤可复现

## 常见误区与纠正

1. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：反例：计划不设验证命令](./r01-deepen-021-counterexample.md)
- 同模块关联：[Few-shot 示例数量与边际收益](./r01-022-few-shot.md)
- 同模块关联：[嵌入式场景 Few-shot：错误日志诊断模板](./r01-026-few-shot.md)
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

## 第 2 层 R04 深化说明（上下文与提示工程 · D02-inplace-011）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「Few-shot 示例设计：什么算好示例」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 /…」追加 10 条可核验事实、8 条新要点、D02 模块模板、反例与检查清单，并与 [R04 对应页](r04-011-token-budget-adc-sample.md) 双向互链。

「Few-shot 示例设计：什么算好示例」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D02-inplace-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

### 事实速查表：Few-shot 示例设计…（D02-inplace-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D02-inplace-011 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）为场景，给出任务书五件套、模板… · 记录 D02-inplace-011 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D02-inplace-011 · 记录 D02-inplace-011 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D02-inplace-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-inplace-011 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D02-inplace-011） · 记录 D02-inplace-011 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-inplace-011 |

### 本页事实清单（D02-inplace-011）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3114/4095、Vref 3300 mV 换算约 2509 mV；PWM 周期 4114 tick、占空比 811‰ 对应比较值 3336（D02-inplace-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）

### 场景拆解与适用边界（D02-inplace-011）

本页从工程落地角度拆解「Few-shot 示例设计：什么算好示例」，把「按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。

记录 D02-inplace-011 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-011）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D02-inplace-011 的复核提示：把 ESP-IDF ESP32-S3 ADC oneshot 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 r01-021-few-shot。

### R04 要点（8 条，D02-inplace-011）

1. **范围与完成定义。** 面向「Few-shot 示例设计：什么算好示例」，先签任务卡再动手：完成条件为 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准 的规格、实现、测试与验收证据（D02-inplace-011） 无关的文件、配置与依赖。 记录 D02-inplace-011 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D02-inplace-011）。
2. **输入证据与上下文。** 为「Few-shot 示例设计：什么算好示例」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节/日期与本地仓库路径，再把 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 r01-021-few-shot，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「Few-shot 示例设计：什么算好示例」）。 核验口径 D02-inplace-011：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Few-shot 示例设计：什么算好示例」）。 步骤记录 D02-inplace-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「Few-shot 示例设计：什么算好示例」的通过标准不是“能跑”，而是 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D02-inplace-011）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「Few-shot 示例设计：什么算好示例」）。
6. **失败模式与纠偏。** 「Few-shot 示例设计：什么算好示例」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D02-inplace-011）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Few-shot 示例设计：什么算好示例」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Few-shot 示例设计：什么算好示例」）。 边界记录（D02-inplace-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Few-shot 示例设计：什么算好示例」）。 复查安排（D02-inplace-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「Few-shot 示例设计：什么算好示例」）。

### 任务书五件套与预算测算：ADC 采样校准（D02-inplace-011）

```markdown
# R04 任务书模板（D02-inplace-011）：Few-shot 示例设计：什么算好示例
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…
- 对象：ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC / ADC 采样与校准；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+…
- 寄存器/外设：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS…
- 手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-inplace-011）

| 预算项 | 估算方式 | D02-inplace-011 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 374 token |
| 任务书 | 五件套 + 验收命令 | 354 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 898 token |
| 输出预算 | diff + 测试摘要 | 570 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 Few-shot 示例设计：什么算好示例 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-inplace-011 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 ESP-IDF ESP32-S3 ADC oneshot 文档 章节/版本：STM32G4 ADC_CR/CFGR/SQR1/DR 与… | D02-inplace-011 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA… | 失败日志原样保留 |

### 证据与判定表：Few-shot 示例设计…（D02-inplace-011）

| 检查维度 | 「Few-shot 示例设计：什么算好示例」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-inplace-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-inplace-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-inplace-011） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D02-inplace-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-inplace-011 |

### 反模式提醒（D02-inplace-011）

1. **误区（D02-inplace-011）：** 在「Few-shot 示例设计：什么算好示例」中把「按输入输出与工具返回估算 token 并预留重试余量；以 ADC 采样与校准…」当口号，没有写成可执行验收标准（D02-inplace-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D02-inplace-011）：** 处理「Few-shot 示例设计：什么算好示例」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D02-inplace-011）；**纠正：** 为 D02-inplace-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-inplace-011）：** 撰写「Few-shot 示例设计：什么算好示例」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D02-inplace-011）；**纠正：** 回到 D02-inplace-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-inplace-011）：** 推进「Few-shot 示例设计：什么算好示例」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-inplace-011）；**纠正：** 对 D02-inplace-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-inplace-011）：** 交付「Few-shot 示例设计：什么算好示例」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-inplace-011）；**纠正：** 为 D02-inplace-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 签字清单（D02-inplace-011）

- [ ] 已写明「Few-shot 示例设计：什么算好示例」的范围、禁止项与完成定义（D02-inplace-011）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）

### 相关页面（D02-inplace-011）

- R04 对应新页：[r04-011-token-budget-adc-sample.md](r04-011-token-budget-adc-sample.md)
- 同模块关联：[r01-017-context.md](r01-017-context.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「Few-shot 示例设计：什么算好示例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Few-shot 示例设计：什么算好示例」）

### 来源与核验日期（D02-inplace-011）

以下来源用于「Few-shot 示例设计：什么算好示例」R04 原位补充的口径核对（记录 D02-inplace-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-011）（补充：见「Few-shot 示例设计：什么算好示例」）
