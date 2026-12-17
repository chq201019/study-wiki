---
title: "深化：对比：命令式提示 vs 验收式提示"
description: "深化：对比：命令式提示 vs 验收式提示：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r01", "上下文与提示工程", "深化", "round/r02", "r02-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R01
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Prompt Injection Prevention Cheat Sheet · https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP GenAI · LLM01 Prompt Injection · https://genai.owasp.org/llmrisk/llm01-prompt-injection/ · 2025/2026 版本页 · 核验日期：2026-12-16"
  - "Microsoft Learn · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/learn/getting-started-step-by-step · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r02: 第2层R02
---

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「任务书约束：文件范围、接口与禁区」的独立深化页，新增主题「对比：命令式提示 vs 验收式提示」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[任务书约束：文件范围、接口与禁区](./r01-004-task-brief-file-api.md)。

# 深化：对比：命令式提示 vs 验收式提示

「对比：命令式提示 vs 验收式提示」要解决的问题不是多知道几个技巧，而是把任务书五件套、上下文分层与预算、few-shot、输出格式、验收约束、提示注入隔离与模板库变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **计划先行。** 在为嵌入式项目设计验收命令里处理计划先行时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 针对「对比：命令式提示 vs 验收式提示」，计划先行首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **Schema 校验。** 学习「对比：命令式提示 vs 验收式提示」时，不要只记住工具按钮，更要理解Schema 校验背后的原因：它让结果可追溯、可比较。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 谈到Schema 校验，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
3. **任务书五件套。** 当团队同时处理输出格式约定与提示注入隔离时，任务书五件套帮助大家使用一致的术语、格式和验收口径。 将任务书模板集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 把任务书五件套纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 下次同类任务开始前先阅读任务书模板，确认上次的遗留项是否已经关闭。
4. **验收标准。** 面向为 JSON 输出设计 Schema 与重试落地验收标准时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 在为 JSON 输出设计 Schema 与重试的复核环节，验收标准通常对应一条可勾选的检查项和一个明确的证据存放位置。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **提示评审。** 「对比：命令式提示 vs 验收式提示」中容易出现的问题，大多可以追溯到提示评审没有被写清、没有被检查或没有被归档。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 「对比：命令式提示 vs 验收式提示」的实践表明，越早明确提示评审，后续越不容易在无关细节上反复消耗注意力。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
6. **输出格式约定。** 如果只把输出格式约定当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 对初学者来说，输出格式约定是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 当用 few-shot 约束寄存器配置格式涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
7. **约束与禁区。** 在上下文与提示工程模块里，约束与禁区常与交付物定义一起出现，两者需要在同一份任务记录里互相印证。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在注入隔离标注块的产出过程中，约束与禁区是必须显式记录的字段，而不是事后补一段总结。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
8. **可判定目标。** 对把串口日志压缩成高信号上下文而言，可判定目标提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把提示注入隔离的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 从风险控制视角看，可判定目标是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。

## 原理与操作框架

### 适用边界与前置条件
学习「对比：命令式提示 vs 验收式提示」时，不要只记住工具按钮，更要理解计划先行背后的原因：它让结果可追溯、可比较。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

### 执行步骤
1. 界定范围：说明「对比：命令式提示 vs 验收式提示」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 给外部 issue 内容加隔离边界 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新任务书模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 计划先行 | 计划先行的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 任务书五件套 | 任务书五件套的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「对比：命令式提示 vs 验收式提示」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 任务书：对比：命令式提示 vs 验收式提示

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

- [ ] 外部文本是否标注为不可信数据
- [ ] 上下文是否只保留高信号片段
- [ ] 是否写明工具链与芯片版本
- [ ] 约束是否列出允许修改的路径
- [ ] 是否记录了本次提示的变更
- [ ] 输出格式是否有校验器
- [ ] 对「对比：命令式提示 vs 验收式提示」的每个结论标注来源、核验日期与适用版本
- [ ] 确认任务书模板已归档，且给外部 issue 内容加隔离边界中的关键步骤可复现

## 常见误区与纠正

1. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[任务书约束：文件范围、接口与禁区](./r01-004-task-brief-file-api.md)
- 同模块关联：[反例：没有验收命令的“完成”](./r01-deepen-005-acceptance-counterexample.md)
- 同模块关联：[反例：把模型自评当作验收证据](./r01-deepen-009-acceptance-counterexample.md)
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

> **第 2 层 R02 原位深化说明（核验日期：2026-12-16）**：本区块为「深化：对比：命令式提示 vs 验收式提示」的 R02 原位补充，保留上方 R01 全部正文与原 URL 不变；围绕「OpenAI Playground / Prompts」追加 8 条新要点、工具事实核验表、命令模板、反例与检查清单，并与 [R02 对应页](r02-009-task-brief-can.md) 双向互链。「第 2 层 R02 工具事实核验补充」以本区块为准（记录 D02-inplace-003）。

## 第 2 层 R02 工具事实核验补充

### R02 新增核心要点（8 条）

1. **目标与边界。** 「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的目标不是堆更多技巧，而是让「在既有 R01 提示页原位追加 OpenAI Playground /…」变成可检查、可复现、可交付的流程，范围限定在 OpenAI Playground / Prompts 的 API…（记录 D02-inplace-003）。 本页的适用对象为 OpenAI Playground / Prompts（API…，先对照 2026-12 当前平台版本（基础事实核验） 确认前提，再决定采用哪条命令或模板（记录 D02-inplace-003）。 若过程涉及 Playground 只有 API 调用权限… 或 Playground 调用走 API…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-inplace-003）。
2. **输入与上下文。** 为「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」收集证据时优先给路径、章节号与版本：OpenAI Playground 文档 为主来源，命令：platform.openai.com… 作为核对字段（记录 D02-inplace-003）。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有 R01 提示页原位追加 OpenAI…」直接相关的片段（记录 D02-inplace-003）。 这些输入共同服务于 OpenAI Playground /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-inplace-003）。
3. **事实与参数。** 关键事实以 价格口径：Playground 本身免费使用，运行按所选模型的 API token 价计费（从… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-inplace-003）。 在本页场景下，先确认 2026-12 当前平台版本（基础事实核验） 与硬件/仓库实际版本一致，再引用 价格口径：Playground 本身免费使用，运行按所选模型的… 的数字或条款（记录 D02-inplace-003）。 把「在既有 R01 提示页原位追加 OpenAI…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-inplace-003）。
4. **执行与步骤。** 落地「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」时先运行 `platform.openai.com/playground 选择模型并输入消息` 记录当前状态，再按单变量原则修改；每次修改后用 `platform.openai.com/playground 选择模型并输入消息` 验证，失败则回到上一个可复现点（记录 D02-inplace-003）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的结果（记录 D02-inplace-003）。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「OpenAI Playground /…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-inplace-003）。
5. **验证与证据。** 验收证据必须覆盖 OpenAI Playground / Prompts 价格档位/计费单位、许可…：按官方来源核对 OpenAI Playground / Prompts 的定价/许可…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D02-inplace-003）。 复验时对照 OpenAI Playground / Prompts 事实卡九项字段齐全、来源可访问…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-inplace-003）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的遗留清单中跟踪到关闭（记录 D02-inplace-003）。
6. **风险与反例。** 在「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」中最容易踩的坑是 Playground 只有 API 调用权限…；把它写成页内反例与检查项，比事后追加口头提醒更有效（记录 D02-inplace-003）。 反例：把 Playground 调用走 API… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-inplace-003）。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的检查清单（记录 D02-inplace-003）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外（记录 D02-inplace-003）。 数据侧注意：Playground 调用走 API 数据政策（默认不用于训练），但仍需遵守组织数据留存与区域设置…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-inplace-003）。 成本口径同步记录：预算记录口径：Playground 本身免费使用，运行按所选模型的 API…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-inplace-003）。
8. **复盘与迁移。** 将本页的 官方文档访问记录、命令输出、权限配置片段与核验记… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-inplace-003）。 跨工具或跨版本迁移前，把「在既有 R01 提示页原位追加 OpenAI…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D02-inplace-003）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「OpenAI Playground /…」时直接复用而不是重新摸索（记录 D02-inplace-003）。

### R02 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Playground / Prompts · API 提示试验台与提示管理 · OpenAI · （D02-inplace-003） |
| 定价档位与计费单位 | Playground 本身免费使用，运行按所选模型的 API token 价计费（从 API 账单扣除）；以 platform.openai.com 为准。（D02-inplace-003） |
| 许可与分发 | 专有平台功能（OpenAI 条款）；平台内保存的提示词受账户权限控制。（D02-inplace-003） |
| 数据留存/训练条款 | Playground 调用走 API 数据政策（默认不用于训练），但仍需遵守组织数据留存与区域设置；不要在共享屏幕/公开链接暴露客户数据。（D02-inplace-003） |
| 上下文窗口与限制 | 上下文受所选模型窗口与 max_tokens 限制；界面可调 temperature、top_p、response_format 与工具，长提示有 token 计数提示。（D02-inplace-003） |
| 可用平台与模型 | Web 平台；支持 Chat/Responses/结构化输出/函数调用与 Prompt 版本对比；可将配置导出为代码。（D02-inplace-003） |
| CLI/配置命令或快捷键实例 | `platform.openai.com/playground 选择模型并输入消息；View code 导出 SDK 片段；Prompts 页面管理版本并比较输出；无 CLI 子命令。`（D02-inplace-003） |
| 权限/沙箱能力 | Playground 只有 API 调用权限，不能执行本地代码或访问仓库；工具调用只返回结构化参数，实际执行需在应用侧受控实现。（D02-inplace-003） |
| 补充事实与适用版本 | 适合验证 JSON Schema、few-shot 与模型参数；固定 seed/temperature 并保存提示版本与评测样本，生产前替换为评测集回归。 适用版本：2026-12 当前平台版本（D02-inplace-003） |
| 官方来源 URL 与核验日期 | [OpenAI Playground 文档](https://platform.openai.com/docs/playground)；[OpenAI Prompt 指南](https://platform.openai.com/docs/guides/prompt-engineering)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-003） |

### R02 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 R02-003；核验日期：2026-12-16）
# 对象：OpenAI Playground / Prompts（API 提示试验台与提示管理 / OpenAI）
# 适用版本：2026-12 当前平台版本
platform.openai.com/playground 选择模型并输入消息；View code 导出 SDK 片段；Prompts 页面管理版本并比较输出；无 CLI 子命令。
# 权限/沙箱核对：Playground 只有 API 调用权限，不能执行本地代码或访问仓库；工具调用只返回结构化参数，实际执行需在应用侧受控实现。
# 数据条款核对：Playground 调用走 API 数据政策（默认不用于训练），但仍需遵守组织数据留存与区域设置；不要在共享屏幕/公开链接暴露客户数据。
# 官方来源：https://platform.openai.com/docs/playground ； https://platform.openai.com/docs/guides/prompt-engineering
# 记录：价格口径=Playground 本身免费使用，运行按所选模型的 API token 价计费（从 API…；限制=上下文受所选模型窗口与 max_tokens 限制；界面可调 temperature、top_p…
```

- 核验记录：`platform.openai.com/playground 选择模型并输入消息` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 OpenAI Playground 文档 及官网 2026-12-16 当前页面为准（记录 D02-inplace-003）。
- 与 R02 对应页互链：[打开 R02 对应页](r02-009-task-brief-can.md)；对应页已回链本页。

### R02 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（OpenAI Playground…） |
| --- | --- | --- | --- |
| 目标 | “按 OpenAI Playground / Prompts 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 LoRa 收发与占空比合规 相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：SX1262 命令集（SetRf 频率… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `platform.openai.com/playground 选择模型并输入消息` |
| 验收 | “应该没问题” | 可执行断言：两台节点互发 20 B 载荷统计 RSSI/SNR… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（R02 原位补充：OpenAI Playground /…）
- 硬件：STM32G4+SX1262 / ESP32-S3+SX1262 / RP2040+SX1262；引脚：SPI 接 SX1262、BUSY/DIO1/RESET 控制脚…
- 寄存器/外设：SX1262 命令集（SetRf 频率/PktParams/SetSleep）…
- 时序：SF7/BW125 下空中时间按公式计算，发送占空比 ≤ 1%（按地区…
- 规则/工具事实：OpenAI Playground / Prompts，计费口径 Playground 本身免费使用，运行按所选模型的 API…；许可 专有平台功能（OpenAI 条款）…
- 验收命令：platform.openai.com/playground 选择模型并输入消息
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### R02 检查清单

- [ ] 已写明「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的范围、禁止项与完成定义（记录 D02-inplace-003）
- [ ] 已核对「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」所用 OpenAI Playground 文档 的版本/日期并记录核验日期 2026-12-16（记录 D02-inplace-003）
- [ ] 已确认「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」关键参数 价格口径：Playground 本身免费使用… 与 OpenAI Playground / Prompts（API 提示试验台与提示管理 · OpenAI） 实际版本一致（记录 D02-inplace-003）
- [ ] 已运行「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的 `platform.openai.com/playground 选择模型并输入消息` 并保存输出、退出码或波形/日志证据（记录 D02-inplace-003）
- [ ] 已为「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的 Playground 只有 API 调用权限… 准备失败注入或反例检查（记录 D02-inplace-003）
- [ ] 已确认「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥（记录 D02-inplace-003）
- [ ] 已记录「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项（记录 D02-inplace-003）
- [ ] 已将「OpenAI Playground / Prompts R01 提示页 R02 工具事实核验补充」与相关 R02 页面互链并在团队模板/记录中归档（记录 D02-inplace-003）

### R02 来源与核验

- OpenAI Playground 文档：[https://platform.openai.com/docs/playground](https://platform.openai.com/docs/playground)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- OpenAI Prompt 指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-003）
