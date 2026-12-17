---
title: "深化：对比：旧日志全贴 vs 关键 20 行加时间戳"
description: "深化：对比：旧日志全贴 vs 关键 20 行加时间戳：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「上下文选择：给路径而不是贴全文」的独立深化页，新增主题「对比：旧日志全贴 vs 关键 20 行加时间戳」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[上下文选择：给路径而不是贴全文](./r01-016-context.md)。

# 深化：对比：旧日志全贴 vs 关键 20 行加时间戳

处理「对比：旧日志全贴 vs 关键 20 行加时间戳」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **模板版本化。** 处理「对比：旧日志全贴 vs 关键 20 行加时间戳」时，先把模板版本化的合格标准写出来，再讨论用什么工具或模型去完成。 当在多轮排错中裁剪和重组上下文涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 学习「对比：旧日志全贴 vs 关键 20 行加时间戳」时，不要只记住工具按钮，更要理解模板版本化背后的原因：它让结果可追溯、可比较。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **效果度量。** 如果只把效果度量当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 下次同类任务开始前先阅读Few-shot 样例集，确认上次的遗留项是否已经关闭。 当需求发生变化时，效果度量也是影响分析的入口：先看变更触及哪些约束与验收项。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **验收标准。** 在为嵌入式项目设计验收命令的复核环节，验收标准通常对应一条可勾选的检查项和一个明确的证据存放位置。 将输出 Schema集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 「对比：旧日志全贴 vs 关键 20 行加时间戳」中容易出现的问题，大多可以追溯到验收标准没有被写清、没有被检查或没有被归档。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
4. **输出格式约定。** 面向给外部 issue 内容加隔离边界落地输出格式约定时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 针对「对比：旧日志全贴 vs 关键 20 行加时间戳」，输出格式约定首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
5. **不可信数据封装。** 把不可信数据封装纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 谈到不可信数据封装，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
6. **提示注入隔离。** 当团队同时处理不可信数据封装与环境与版本信息时，提示注入隔离帮助大家使用一致的术语、格式和验收口径。 把不可信数据封装相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 在验收命令清单的产出过程中，提示注入隔离是必须显式记录的字段，而不是事后补一段总结。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
7. **计划先行。** 对为团队建立可复用提示模板库而言，计划先行提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 从风险控制视角看，计划先行是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
8. **Token 预算。** 在上下文与提示工程模块里，Token 预算常与效果度量一起出现，两者需要在同一份任务记录里互相印证。 把不可信数据封装的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 「对比：旧日志全贴 vs 关键 20 行加时间戳」的实践表明，越早明确Token 预算，后续越不容易在无关细节上反复消耗注意力。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。

## 原理与操作框架

### 适用边界与前置条件
学习「对比：旧日志全贴 vs 关键 20 行加时间戳」时，不要只记住工具按钮，更要理解模板版本化背后的原因：它让结果可追溯、可比较。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。

### 执行步骤
1. 界定范围：说明「对比：旧日志全贴 vs 关键 20 行加时间戳」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把一个模糊的驱动迁移需求改写成任务书 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新验收命令清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 模板版本化 | 模板版本化的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 效果度量 | 效果度量的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 输出格式约定 | 输出格式约定的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「对比：旧日志全贴 vs 关键 20 行加时间戳」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "对比：旧日志全贴 vs 关键 20 行加时间戳",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为验收命令清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 目标是否能被一条命令判定
- [ ] 外部文本是否标注为不可信数据
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 约束是否列出允许修改的路径
- [ ] 上下文是否只保留高信号片段
- [ ] 输出格式是否有校验器
- [ ] 对「对比：旧日志全贴 vs 关键 20 行加时间戳」的每个结论标注来源、核验日期与适用版本
- [ ] 确认验收命令清单已归档，且把一个模糊的驱动迁移需求改写成任务书中的关键步骤可复现

## 常见误区与纠正

1. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[上下文选择：给路径而不是贴全文](./r01-016-context.md)
- 同模块关联：[反例：冲突文档同时进入上下文](./r01-deepen-017-context-counterexample.md)
- 同模块关联：[反例：计划不设验证命令](./r01-deepen-021-counterexample.md)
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

> **第 2 层 R02 原位深化说明（核验日期：2026-12-16）**：本区块为「深化：对比：旧日志全贴 vs 关键 20 行加时间戳」的 R02 原位补充，保留上方 R01 全部正文与原 URL 不变；围绕「ChatGPT Custom GPTs」追加 8 条新要点、工具事实核验表、命令模板、反例与检查清单，并与 [R02 对应页](r02-037-inject-readme.md) 双向互链。「第 2 层 R02 工具事实核验补充」以本区块为准（记录 D02-inplace-010）。

## 第 2 层 R02 工具事实核验补充

### R02 新增核心要点（8 条）

1. **目标与边界。** 本页围绕「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」把「在既有 R01 提示页原位追加 ChatGPT Custom GPTs 的…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块（记录 D02-inplace-010）。 对象是 ChatGPT Custom GPTs（可配置助手（GPTs） ·…，所有结论都要能落到 价格口径：创建与使用 GPTs 需 ChatGPT 付费档（Plus 约 20 美元/月… 与一条可重复执行的命令上，而不是停在概念解释（记录 D02-inplace-010）。 若过程涉及 Actions 可调用外部 API，需自己审查… 或 GPT 对话数据按 ChatGPT…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-inplace-010）。
2. **输入与上下文。** 上下文从 OpenAI GPTs 帮助 与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去（记录 D02-inplace-010）。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有 R01 提示页原位追加 ChatGPT Custom…」直接相关的片段（记录 D02-inplace-010）。 这些输入共同服务于 ChatGPT Custom GPTs（可配置助手（GPTs…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-inplace-010）。
3. **事实与参数。** 参数侧先记录 价格口径：创建与使用 GPTs 需 ChatGPT 付费档（Plus 约 20 美元/月、Pro 约…；涉及寄存器或配置字段时按 命令：ChatGPT → Explore GPTs → Create；配置… 逐项核对复位值、写值与副作用（记录 D02-inplace-010）。 涉及 ChatGPT Custom GPTs（可配置助手（GP… 的运行环境与版本前提（2026-12 当前产品版本（基础事实核验））要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-inplace-010）。 把「在既有 R01 提示页原位追加 ChatGPT Custom…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-inplace-010）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「在既有 R01 提示页原位追加 ChatGPT Custom…」→ 运行 `ChatGPT → Explore GPTs → Create` → 归档证据；`ChatGPT → Explore GPTs → Create` 用于确认工作区与基线状态（记录 D02-inplace-010）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的结果（记录 D02-inplace-010）。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「ChatGPT Custom GPTs 的…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-inplace-010）。
5. **验证与证据。** 验证侧以 `ChatGPT → Explore GPTs → Create` 为主命令，记录 ChatGPT Custom GPTs 事实卡九项字段齐全、来源可访问、核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-inplace-010）。 复验时对照 ChatGPT Custom GPTs 事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-inplace-010）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的遗留清单中跟踪到关闭（记录 D02-inplace-010）。
6. **风险与反例。** 最常见失误是把 Actions 可调用外部 API，需自己审查 OAuth… 当成小问题跳过，结果在 ChatGPT Custom GPTs（可配置助手（… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D02-inplace-010）。 反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 OpenAI GPTs 帮助 对照版本，再运行 `ChatGPT → Explore GPTs → Create` 或人工复核（记录 D02-inplace-010）。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的检查清单（记录 D02-inplace-010）。
7. **权限、合规与成本。** 执行「在既有 R01 提示页原位追加 ChatGPT…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-inplace-010）。 数据侧注意：GPT 对话数据按 ChatGPT 隐私政策与账户设置（训练开关）；发布到 GPT Store 的公开…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-inplace-010）。 成本口径同步记录：预算记录口径：创建与使用 GPTs 需 ChatGPT 付费档（Plus 约…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-inplace-010）。
8. **复盘与迁移。** 交付后在记录中写清「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的适用边界、在既有 R01 提示页原位追加 ChatGPT Custom… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单（记录 D02-inplace-010）。 本页结论只适用于已核验的 2026-12 当前产品版本（基础事实核验）；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-inplace-010）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「ChatGPT Custom GPTs 的…」时直接复用而不是重新摸索（记录 D02-inplace-010）。

### R02 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | ChatGPT Custom GPTs · 可配置助手（GPTs） · OpenAI · （D02-inplace-010） |
| 定价档位与计费单位 | 创建与使用 GPTs 需 ChatGPT 付费档（Plus 约 20 美元/月、Pro 约 200、Team/Business 按席位）；使用自定义 GPT 消耗所属账户模型额度，以官网为准。（D02-inplace-010） |
| 许可与分发 | 专有平台功能（OpenAI 条款）；上传知识文件与指令归创建者配置。（D02-inplace-010） |
| 数据留存/训练条款 | GPT 对话数据按 ChatGPT 隐私政策与账户设置（训练开关）；发布到 GPT Store 的公开 GPT 的说明/文件可见，私有知识不得放入公开 GPT。（D02-inplace-010） |
| 上下文窗口与限制 | 指令长度与知识文件数量/大小有上限（按产品文档）；运行时检索知识片段受模型窗口限制，长文件需切分与摘要。（D02-inplace-010） |
| 可用平台与模型 | ChatGPT Web、桌面与移动端；可配置 Actions（OpenAPI 调用第三方 API）与代码解释器（按套餐）。（D02-inplace-010） |
| CLI/配置命令或快捷键实例 | `ChatGPT → Explore GPTs → Create；配置 Instructions、Conversation starters、Knowledge；发布设 Only me/Workspace/Public；无本地 CLI。`（D02-inplace-010） |
| 权限/沙箱能力 | Actions 可调用外部 API，需自己审查 OAuth/密钥与返回内容；代码解释器在沙箱运行但可访问上传文件；公开 GPT 不要嵌入私有密钥。（D02-inplace-010） |
| 补充事实与适用版本 | Instructions 建议包含角色边界、输入格式、禁止项、输出模板；Knowledge 放稳定手册，动态数据用 Action 拉取并做引用校验。 适用版本：2026-12 当前产品版本（D02-inplace-010） |
| 官方来源 URL 与核验日期 | [OpenAI GPTs 帮助](https://help.openai.com/en/articles/8554407-gpts-faq)；[OpenAI 定价](https://openai.com/chatgpt/pricing/)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-010） |

### R02 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 R02-010；核验日期：2026-12-16）
# 对象：ChatGPT Custom GPTs（可配置助手（GPTs） / OpenAI）
# 适用版本：2026-12 当前产品版本
ChatGPT → Explore GPTs → Create；配置 Instructions、Conversation starters、Knowledge；发布设 Only me/Workspace/Public；无本地 CLI。
# 权限/沙箱核对：Actions 可调用外部 API，需自己审查 OAuth/密钥与返回内容；代码解释器在沙箱运行但可访问上传文件；公开 GPT 不要嵌入私有密钥。
# 数据条款核对：GPT 对话数据按 ChatGPT 隐私政策与账户设置（训练开关）；发布到 GPT Store 的公开 GPT 的说明/文件可见，私有知识不得放入公开 GPT。
# 官方来源：https://help.openai.com/en/articles/8554407-gpts-faq ； https://openai.com/chatgpt/pricing/
# 记录：价格口径=创建与使用 GPTs 需 ChatGPT 付费档（Plus 约 20 美元/月、Pro 约 200…；限制=指令长度与知识文件数量/大小有上限（按产品文档）；运行时检索知识片段受模型窗口限制…
```

- 核验记录：`ChatGPT → Explore GPTs → Create` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 OpenAI GPTs 帮助 及官网 2026-12-16 当前页面为准（记录 D02-inplace-010）。
- 与 R02 对应页互链：[打开 R02 对应页](r02-037-inject-readme.md)；对应页已回链本页。

### R02 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（ChatGPT Custom…） |
| --- | --- | --- | --- |
| 目标 | “按 ChatGPT Custom GPTs 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 引脚复用与电气约束 相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：GPIO 复用功能表（AF0–AF15）、PAD… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `ChatGPT → Explore GPTs → Create` |
| 验收 | “应该没问题” | 可执行断言：静态核对引脚表（信号-引脚-复用-电气四列）与原理图… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（R02 原位补充：ChatGPT Custom GPTs R01…）
- 硬件：全平台通用（ESP32-S3/STM32G4/RP2040/nRF52840）；引脚：引脚号、封装引脚、复用外设、5 V 容忍、驱动电流、上电默认状态
- 寄存器/外设：GPIO 复用功能表（AF0–AF15）、PAD 配置寄存器、驱动强度与上下拉
- 时序：外设复用切换前后无毛刺；复位期间引脚默认态不触发外部功率器件…
- 规则/工具事实：ChatGPT Custom GPTs，计费口径 创建与使用 GPTs 需 ChatGPT 付费档（Plus…；许可 专有平台功能（OpenAI 条款）…
- 验收命令：ChatGPT → Explore GPTs → Create
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### R02 检查清单

- [ ] 已写明「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的范围、禁止项与完成定义（记录 D02-inplace-010）
- [ ] 已核对「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」所用 OpenAI GPTs 帮助 的版本/日期并记录核验日期 2026-12-16（记录 D02-inplace-010）
- [ ] 已确认「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」关键参数 价格口径：创建与使用 GPTs 需 ChatGPT… 与 ChatGPT Custom GPTs（可配置助手（GPTs） · OpenAI） 实际版本一致（记录 D02-inplace-010）
- [ ] 已运行「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的 `ChatGPT → Explore GPTs → Create` 并保存输出、退出码或波形/日志证据（记录 D02-inplace-010）
- [ ] 已为「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的 Actions 可调用外部 API… 准备失败注入或反例检查（记录 D02-inplace-010）
- [ ] 已确认「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥（记录 D02-inplace-010）
- [ ] 已记录「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项（记录 D02-inplace-010）
- [ ] 已将「ChatGPT Custom GPTs R01 提示页 R02 工具事实核验补充」与相关 R02 页面互链并在团队模板/记录中归档（记录 D02-inplace-010）

### R02 来源与核验

- OpenAI GPTs 帮助：[https://help.openai.com/en/articles/8554407-gpts-faq](https://help.openai.com/en/articles/8554407-gpts-faq)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-010）
- OpenAI 定价：[https://openai.com/chatgpt/pricing/](https://openai.com/chatgpt/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-010）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-010）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-010）
