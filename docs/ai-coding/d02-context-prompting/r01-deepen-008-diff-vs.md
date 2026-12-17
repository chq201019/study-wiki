---
title: "深化：对比：一次性大 diff vs 分步小提交"
description: "深化：对比：一次性大 diff vs 分步小提交：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「任务书模板：缺陷修复」的独立深化页，新增主题「对比：一次性大 diff vs 分步小提交」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[任务书模板：缺陷修复](./r01-008-task-brief-template.md)。

# 深化：对比：一次性大 diff vs 分步小提交

本页围绕「对比：一次性大 diff vs 分步小提交」给出可直接落地的方法、模板与验收口径，属于「上下文与提示工程」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **验收标准。** 把验收标准沉淀为模板后，新人不必从零理解「对比：一次性大 diff vs 分步小提交」，照着字段填写并核对即可上手。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 谈到验收标准，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
2. **交付物定义。** 在提示评审表的产出过程中，交付物定义是必须显式记录的字段，而不是事后补一段总结。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 当需求发生变化时，交付物定义也是影响分析的入口：先看变更触及哪些约束与验收项。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
3. **反例设计。** 处理「对比：一次性大 diff vs 分步小提交」时，先把反例设计的合格标准写出来，再讨论用什么工具或模型去完成。 把模板版本化相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 对在多轮排错中裁剪和重组上下文而言，反例设计提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
4. **压缩与检查点。** 学习「对比：一次性大 diff vs 分步小提交」时，不要只记住工具按钮，更要理解压缩与检查点背后的原因：它让结果可追溯、可比较。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 在上下文与提示工程模块里，压缩与检查点常与不可信数据封装一起出现，两者需要在同一份任务记录里互相印证。 把提示评审的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
5. **不可信数据封装。** 在用 few-shot 约束寄存器配置格式里处理不可信数据封装时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 如果只把不可信数据封装当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 下次同类任务开始前先阅读提示评审表，确认上次的遗留项是否已经关闭。
6. **上下文分层。** 面向用 few-shot 约束寄存器配置格式落地上下文分层时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 从风险控制视角看，上下文分层是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
7. **模板版本化。** 在用 few-shot 约束寄存器配置格式的复核环节，模板版本化通常对应一条可勾选的检查项和一个明确的证据存放位置。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 把模板版本化纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
8. **提示评审。** 「对比：一次性大 diff vs 分步小提交」中容易出现的问题，大多可以追溯到提示评审没有被写清、没有被检查或没有被归档。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 针对「对比：一次性大 diff vs 分步小提交」，提示评审首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 当为团队建立可复用提示模板库涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
在在多轮排错中裁剪和重组上下文里处理验收标准时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。不要把「对比：一次性大 diff vs 分步小提交」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「对比：一次性大 diff vs 分步小提交」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 在多轮排错中裁剪和重组上下文 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新验收命令清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 验收标准 | 验收标准的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 交付物定义 | 交付物定义的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 反例设计 | 反例设计的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 压缩与检查点 | 压缩与检查点的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「对比：一次性大 diff vs 分步小提交」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "对比：一次性大 diff vs 分步小提交",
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

- [ ] 是否写明工具链与芯片版本
- [ ] 目标是否能被一条命令判定
- [ ] 上下文是否只保留高信号片段
- [ ] 是否记录了本次提示的变更
- [ ] 输出格式是否有校验器
- [ ] 约束是否列出允许修改的路径
- [ ] 对「对比：一次性大 diff vs 分步小提交」的每个结论标注来源、核验日期与适用版本
- [ ] 确认验收命令清单已归档，且在多轮排错中裁剪和重组上下文中的关键步骤可复现

## 常见误区与纠正

1. **误区：一次任务塞进多个不相关目标。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把整份日志原样粘进上下文。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[任务书模板：缺陷修复](./r01-008-task-brief-template.md)
- 同模块关联：[反例：把模型自评当作验收证据](./r01-deepen-009-acceptance-counterexample.md)
- 同模块关联：[反例：输出格式没有校验与重试](./r01-deepen-013-output-format-counterexample.md)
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

> **第 2 层 R02 原位深化说明（核验日期：2026-12-16）**：本区块为「深化：对比：一次性大 diff vs 分步小提交」的 R02 原位补充，保留上方 R01 全部正文与原 URL 不变；围绕「Gemini context caching」追加 8 条新要点、工具事实核验表、命令模板、反例与检查清单，并与 [R02 对应页](r02-017-task-brief-review.md) 双向互链。「第 2 层 R02 工具事实核验补充」以本区块为准（记录 D02-inplace-005）。

## 第 2 层 R02 工具事实核验补充

### R02 新增核心要点（8 条）

1. **目标与边界。** 处理「Gemini context caching R01 提示页 R02 工具事实核验补充」时先把「在既有 R01 提示页原位追加 Gemini context caching…」的完成定义写清：Gemini context caching 价格档位/计费单位、许可、数据条款…；范围之外的优化另开任务。 在 Gemini context caching（Gemini API… 上执行前先固定版本与基线：价格口径：提供显式缓存（按缓存 token 每小时 + 存储时长计费…，并在任务卡写明退出条件与回滚方式（记录 D02-inplace-005）。 若过程涉及 缓存绑定 API key/项目权限；函数调用工具定义可缓… 或 缓存对象保存在 Google 项目区域内，有 TTL…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-inplace-005）。
2. **输入与上下文。** 输入先准备 Gemini Context Caching 文档 的版本/章节或访问记录，以及 命令：client.caches.create(model=...,… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-inplace-005）。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有 R01 提示页原位追加 Gemini context…」直接相关的片段。 这些输入共同服务于 Gemini context caching（Gemini…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-inplace-005）。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：提供显式缓存（按缓存 token 每小时 + 存储时长计费… 与 命令：client.caches.create(model=...,…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D02-inplace-005）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前 API 版本（基础事实核验） 与复查日期，不把某一时点信息当永久结论（记录 D02-inplace-005）。 把「在既有 R01 提示页原位追加 Gemini context…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `client.caches.create(model=..., contents=..., ttl="3600s")` 建立基线，再完成「在既有 R01 提示页原位追加 Gemini context…」的最小改动，每一步运行 `client.caches.create(model=..., contents=..., ttl="3600s")` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Gemini context caching R01 提示页 R02 工具事实核验补充」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Gemini context caching 的…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-inplace-005）。
5. **验证与证据。** 对「Gemini context caching R01 提示页 R02 工具事实核验补充」的验收要把 按官方来源核对 Gemini context caching 的定价/许可/数据条款并运行… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。 复验时对照 Gemini context caching 事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-inplace-005）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Gemini context caching R01 提示页 R02 工具事实核验补充」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 缓存绑定 API key/项目权限；函数调用工具定义可缓存但执行仍受… 与 缓存对象保存在 Google 项目区域内，有 TTL…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-inplace-005）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「在既有 R01 提示页原位追加 Gemini…」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Gemini context caching R01 提示页 R02 工具事实核验补充」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「在既有 R01 提示页原位追加 Gemini…」所需的文件与端点，其他网络与外发默认拒绝（记录 D02-inplace-005）。 数据侧注意：缓存对象保存在 Google 项目区域内，有 TTL 与权限边界；敏感内容需评估共享缓存范围，删除缓存可提前释放…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-inplace-005）。 成本口径同步记录：预算记录口径：提供显式缓存（按缓存 token 每小时 +…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-inplace-005）。
8. **复盘与迁移。** 复盘「在既有 R01 提示页原位追加 Gemini…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `client.caches.create(model=..., contents=..., ttl="3600s")` 与关键样例，对比 Gemini context caching 事实卡九项字段齐全… 是否退化，再决定是否迁移并更新来源日期（记录 D02-inplace-005）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Gemini context caching 的…」时直接复用而不是重新摸索（记录 D02-inplace-005）。

### R02 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Gemini context caching · Gemini API 上下文缓存 · Google · （D02-inplace-005） |
| 定价档位与计费单位 | 提供显式缓存（按缓存 token 每小时 + 存储时长计费，读取按折扣价）与隐式缓存（自动，部分模型支持，按折扣读取价）；以 Gemini 定价页为准。（D02-inplace-005） |
| 许可与分发 | 专有 API 功能（Google APIs 条款）。（D02-inplace-005） |
| 数据留存/训练条款 | 缓存对象保存在 Google 项目区域内，有 TTL 与权限边界；敏感内容需评估共享缓存范围，删除缓存可提前释放。（D02-inplace-005） |
| 上下文窗口与限制 | 显式缓存要求输入 token 达到最小阈值，支持指定模型与 TTL；缓存内容有存活时间上限，命中只适用于相同前缀/内容。（D02-inplace-005） |
| 可用平台与模型 | Gemini API 与 Vertex AI；支持缓存文本/多模态/系统指令；SDK 提供 create/get/delete cache 接口。（D02-inplace-005） |
| CLI/配置命令或快捷键实例 | `client.caches.create(model=..., contents=..., ttl="3600s")；generate_content 时传 cached_content=...；设置过期时间并及时 delete。`（D02-inplace-005） |
| 权限/沙箱能力 | 缓存绑定 API key/项目权限；函数调用工具定义可缓存但执行仍受应用控制；不要用缓存绕过内容审查，仍需输出安全过滤。（D02-inplace-005） |
| 补充事实与适用版本 | 适合长数据手册/仓库摘要反复问答；把稳定手册章节缓存、把用户问题放请求末尾，记录缓存 token 与命中节省，过期后刷新版本。 适用版本：2026-12 当前 API 版本（D02-inplace-005） |
| 官方来源 URL 与核验日期 | [Gemini Context Caching 文档](https://ai.google.dev/gemini-api/docs/caching)；[Gemini API 定价](https://ai.google.dev/gemini-api/docs/pricing)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-005） |

### R02 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 R02-005；核验日期：2026-12-16）
# 对象：Gemini context caching（Gemini API 上下文缓存 / Google）
# 适用版本：2026-12 当前 API 版本
client.caches.create(model=..., contents=..., ttl="3600s")；generate_content 时传 cached_content=...；设置过期时间并及时 delete。
# 权限/沙箱核对：缓存绑定 API key/项目权限；函数调用工具定义可缓存但执行仍受应用控制；不要用缓存绕过内容审查，仍需输出安全过滤。
# 数据条款核对：缓存对象保存在 Google 项目区域内，有 TTL 与权限边界；敏感内容需评估共享缓存范围，删除缓存可提前释放。
# 官方来源：https://ai.google.dev/gemini-api/docs/caching ； https://ai.google.dev/gemini-api/docs/pricing
# 记录：价格口径=提供显式缓存（按缓存 token 每小时 + 存储时长计费，读取按折扣价）与隐式缓存（自动…；限制=显式缓存要求输入 token 达到最小阈值，支持指定模型与 TTL；缓存内容有存活时间上限…
```

- 核验记录：`client.caches.create(model=..., contents=..., ttl="3600s")` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 Gemini Context Caching 文档 及官网 2026-12-16 当前页面为准。
- 与 R02 对应页互链：[打开 R02 对应页](r02-017-task-brief-review.md)；对应页已回链本页。

### R02 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（Gemini context…） |
| --- | --- | --- | --- |
| 目标 | “按 Gemini context caching 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 无刷电机 PWM 与故障保护 相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：TIM1_BDTR/MOE/CCER、比较寄存器… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `client.caches.create(model=..., contents=..., ttl="3600s")` |
| 验收 | “应该没问题” | 可执行断言：限流源下测试三相换向、注入 BRK 故障… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（R02 原位补充：Gemini context caching R01…）
- 硬件：STM32G4 TIM1 高级定时器 / ESP32-S3 MCPWM / RP2040 PWM；引脚：三相 PWM 接栅极驱动器、母线采样电阻、霍尔/编码器输入…
- 寄存器/外设：TIM1_BDTR/MOE/CCER、比较寄存器、BRK 故障输入与 ADC…
- 时序：PWM 20 kHz，死区 500 ns，过流到封波 ≤ 2 µs，堵转检测…
- 规则/工具事实：Gemini context caching，计费口径 提供显式缓存（按缓存 token 每小时 + 存储时长计费…；许可 专有 API 功能（Google APIs 条款）。
- 验收命令：client.caches.create(model=..., contents=..., ttl="3600s")
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### R02 检查清单

- [ ] 已写明「Gemini context caching R01 提示页 R02 工具事实核验补充」的范围、禁止项与完成定义
- [ ] 已核对「Gemini context caching R01 提示页 R02 工具事实核验补充」所用 Gemini Context Caching 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Gemini context caching R01 提示页 R02 工具事实核验补充」关键参数 价格口径：提供显式缓存（按缓存 token 每小时… 与 Gemini context caching（Gemini API 上下文缓存 · Google） 实际版本一致
- [ ] 已运行「Gemini context caching R01 提示页 R02 工具事实核验补充」的 `client.caches.create(model=..., contents=..., ttl="3600s")` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Gemini context caching R01 提示页 R02 工具事实核验补充」的 缓存绑定 API key/项目权限… 准备失败注入或反例检查
- [ ] 已确认「Gemini context caching R01 提示页 R02 工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Gemini context caching R01 提示页 R02 工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Gemini context caching R01 提示页 R02 工具事实核验补充」与相关 R02 页面互链并在团队模板/记录中归档

### R02 来源与核验

- Gemini Context Caching 文档：[https://ai.google.dev/gemini-api/docs/caching](https://ai.google.dev/gemini-api/docs/caching)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-005）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-005）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-005）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-005）
