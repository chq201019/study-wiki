---
title: "深化：反例：多轮对话累计超长未压缩"
description: "深化：反例：多轮对话累计超长未压缩：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「中文提示与英文提示的差异管理」的独立深化页，新增主题「反例：多轮对话累计超长未压缩」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[中文提示与英文提示的差异管理](./r01-073-topic.md)。

# 深化：反例：多轮对话累计超长未压缩

处理「反例：多轮对话累计超长未压缩」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **压缩与检查点。** 针对「反例：多轮对话累计超长未压缩」，压缩与检查点首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把Few-shot 示例相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 从风险控制视角看，压缩与检查点是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
2. **提示注入隔离。** 「反例：多轮对话累计超长未压缩」的实践表明，越早明确提示注入隔离，后续越不容易在无关细节上反复消耗注意力。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 学习「反例：多轮对话累计超长未压缩」时，不要只记住工具按钮，更要理解提示注入隔离背后的原因：它让结果可追溯、可比较。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **Few-shot 示例。** 处理「反例：多轮对话累计超长未压缩」时，先把Few-shot 示例的合格标准写出来，再讨论用什么工具或模型去完成。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 围绕「反例：多轮对话累计超长未压缩」展开工作时，Few-shot 示例应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
4. **提示评审。** 当团队同时处理压缩与检查点与迭代反馈时，提示评审帮助大家使用一致的术语、格式和验收口径。 当把一个模糊的驱动迁移需求改写成任务书涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 把提示评审沉淀为模板后，新人不必从零理解「反例：多轮对话累计超长未压缩」，照着字段填写并核对即可上手。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
5. **模板版本化。** 在把串口日志压缩成高信号上下文的复核环节，模板版本化通常对应一条可勾选的检查项和一个明确的证据存放位置。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 面向把串口日志压缩成高信号上下文落地模板版本化时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
6. **交付物定义。** 对初学者来说，交付物定义是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把交付物定义的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 谈到交付物定义，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
7. **Schema 校验。** 把Schema 校验纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 将输出 Schema集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 如果只把Schema 校验当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
8. **效果度量。** 在上下文与提示工程模块里，效果度量常与环境与版本信息一起出现，两者需要在同一份任务记录里互相印证。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 「反例：多轮对话累计超长未压缩」中容易出现的问题，大多可以追溯到效果度量没有被写清、没有被检查或没有被归档。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。

## 原理与操作框架

### 适用边界与前置条件
在用 few-shot 约束寄存器配置格式里处理压缩与检查点时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。将「反例：多轮对话累计超长未压缩」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「反例：多轮对话累计超长未压缩」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 用 few-shot 约束寄存器配置格式 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新注入隔离标注块，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 压缩与检查点 | 压缩与检查点的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 提示注入隔离 | 提示注入隔离的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Few-shot 示例 | Few-shot 示例的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 提示评审 | 提示评审的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「反例：多轮对话累计超长未压缩」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "反例：多轮对话累计超长未压缩",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为注入隔离标注块的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 上下文是否只保留高信号片段
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 是否写明工具链与芯片版本
- [ ] 输出格式是否有校验器
- [ ] 目标是否能被一条命令判定
- [ ] 是否记录了本次提示的变更
- [ ] 对「反例：多轮对话累计超长未压缩」的每个结论标注来源、核验日期与适用版本
- [ ] 确认注入隔离标注块已归档，且用 few-shot 约束寄存器配置格式中的关键步骤可复现

## 常见误区与纠正

1. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[中文提示与英文提示的差异管理](./r01-073-topic.md)
- 同模块关联：[对比：定期写 NOTES 检查点 vs 全靠会话记忆](./r01-deepen-074-notes-vs.md)
- 同模块关联：[对比：把约束写成可检查条目 vs 情绪化强调](./r01-deepen-078-comparison.md)
- 跨模块阅读：[规格驱动开发总览：从提示到规格的转变](../d03-spec-driven/r01-001-spec-driver-overview.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Prompt Injection Prevention Cheat Sheet：<https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP GenAI · LLM01 Prompt Injection：<https://genai.owasp.org/llmrisk/llm01-prompt-injection/>（2025/2026 版本页；核验日期：2026-12-16）
- Microsoft Learn · Prompt engineering techniques：<https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>（2026-12 当前文档；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/learn/getting-started-step-by-step>（2026-12 当前版本；核验日期：2026-12-16）


---

> **第 2 层 R02 原位深化说明（核验日期：2026-12-16）**：本区块为「深化：反例：多轮对话累计超长未压缩」的 R02 原位补充，保留上方 R01 全部正文与原 URL 不变；围绕「Aider conventions & read-only」追加 8 条新要点、工具事实核验表、命令模板、反例与检查清单，并与 [R02 对应页](r02-039-inject-secrets.md) 双向互链。「第 2 层 R02 工具事实核验补充」以本区块为准（记录 D02-inplace-023）。

## 第 2 层 R02 工具事实核验补充

### R02 新增核心要点（8 条）

1. **目标与边界。** 处理「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」时先把「在既有 R01 提示页原位追加 Aider conventions &…」的完成定义写清：Aider conventions & read-only 价格档位/计费单位…；范围之外的优化另开任务。 在 Aider conventions & read-only（Aide… 上执行前先固定版本与基线：价格口径：功能免费开源（Apache-2.0）；模型费用按 provider token…，并在任务卡写明退出条件与回滚方式。 若过程涉及 默认只修改 /add 的 git 跟踪文件… 或 CONVENTIONS.md 会加入每次请求上下文…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 Aider 文档 的版本/章节或访问记录，以及 命令：aider --read CONVENTIONS.md；--read-only… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有 R01 提示页原位追加 Aider…」直接相关的片段。 这些输入共同服务于 Aider conventions &…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：功能免费开源（Apache-2.0）；模型费用按 provider token 计… 与 命令：aider --read CONVENTIONS.md…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前版本（基础事实核验） 与复查日期，不把某一时点信息当永久结论（记录 D02-inplace-023）。 把「在既有 R01 提示页原位追加 Aider…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `aider --read CONVENTIONS.md` 建立基线，再完成「在既有 R01 提示页原位追加 Aider conventions…」的最小改动，每一步运行 `aider --read CONVENTIONS.md` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Aider conventions &…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的验收要把 按官方来源核对 Aider conventions & read-only 的定价/许可… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。 复验时对照 Aider conventions & read-only 事实卡九项字段齐全、来源可访问…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 默认只修改 /add 的 git 跟踪文件；每次改动自动提交可回滚…… 与 CONVENTIONS.md 会加入每次请求上下文…：前者影响功能正确性，后者影响可追溯性与验收有效性。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「在既有 R01 提示页原位追加 Aider…」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「在既有 R01 提示页原位追加 Aider…」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：CONVENTIONS.md 会加入每次请求上下文，禁止写密钥；Aider 只把…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据。 成本口径同步记录：预算记录口径：功能免费开源（Apache-2.0）；模型费用按 provider…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。
8. **复盘与迁移。** 复盘「在既有 R01 提示页原位追加 Aider…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `aider --read CONVENTIONS.md` 与关键样例，对比 Aider conventions & read-only… 是否退化，再决定是否迁移并更新来源日期。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Aider conventions &…」时直接复用而不是重新摸索。

### R02 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Aider conventions & read-only · Aider 约定文件与只读/测试选项 · Aider · （D02-inplace-023） |
| 定价档位与计费单位 | 功能免费开源（Apache-2.0）；模型费用按 provider token 计；conventions 文件无额外费用。（D02-inplace-023） |
| 许可与分发 | Apache-2.0 开源；约定文件随项目仓库。（D02-inplace-023） |
| 数据留存/训练条款 | CONVENTIONS.md 会加入每次请求上下文，禁止写密钥；Aider 只把 /add 的文件与仓库地图发送给模型，可用本地模型完全离线。（D02-inplace-023） |
| 上下文窗口与限制 | 仓库地图 token 由 --map-tokens 控制；CONVENTIONS 常驻占用系统提示，建议精简并用 --read 让模型只读特定文件。（D02-inplace-023） |
| 可用平台与模型 | 终端 CLI（Python）；支持读取 AGENTS.md/CONVENTIONS.md（按说明）；git 仓库必需；模型可为云或本地。（D02-inplace-023） |
| CLI/配置命令或快捷键实例 | `aider --read CONVENTIONS.md；--read-only 只读文件；/read-only file 标记只读；/test 运行测试命令；配置 .aider.conf.yml 设置 read/auto-test。`（D02-inplace-023） |
| 权限/沙箱能力 | 默认只修改 /add 的 git 跟踪文件；每次改动自动提交可回滚；--yes-always 跳过确认需配只读/测试门禁；--no-auto-commits 保留人工审查。（D02-inplace-023） |
| 补充事实与适用版本 | 推荐把验收命令放 .aider.conf.yml 的 test 或 /test；用 --read-only 提供数据手册/规格文件作为只读上下文，避免模型误改参考资料。 适用版本：2026-12 当前版本（D02-inplace-023） |
| 官方来源 URL 与核验日期 | [Aider 文档](https://aider.chat/docs/usage/conventions.html)；[Aider 配置](https://aider.chat/docs/config.html)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-023） |

### R02 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 R02-023；核验日期：2026-12-16）
# 对象：Aider conventions & read-only（Aider 约定文件与只读/测试选项 / Aider）
# 适用版本：2026-12 当前版本
aider --read CONVENTIONS.md；--read-only 只读文件；/read-only file 标记只读；/test 运行测试命令；配置 .aider.conf.yml 设置 read/auto-test。
# 权限/沙箱核对：默认只修改 /add 的 git 跟踪文件；每次改动自动提交可回滚；--yes-always 跳过确认需配只读/测试门禁；--no-auto-commits 保留人工审查。
# 数据条款核对：CONVENTIONS.md 会加入每次请求上下文，禁止写密钥；Aider 只把 /add 的文件与仓库地图发送给模型，可用本地模型完全离线。
# 官方来源：https://aider.chat/docs/usage/conventions.html ； https://aider.chat/docs/config.html
# 记录：价格口径=功能免费开源（Apache-2.0）；模型费用按 provider token 计…；限制=仓库地图 token 由 --map-tokens 控制；CONVENTIONS 常驻占用系统提示…
```

- 核验记录：`aider --read CONVENTIONS.md` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 Aider 文档 及官网 2026-12-16 当前页面为准。
- 与 R02 对应页互链：[打开 R02 对应页](r02-039-inject-secrets.md)；对应页已回链本页。

### R02 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（Aider conventions…） |
| --- | --- | --- | --- |
| 目标 | “按 Aider conventions & read-only 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 SPI OLED 显示刷新与总线共享 相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：SPI 寄存器、OLED 控制器命令（0xAE… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `aider --read CONVENTIONS.md` |
| 验收 | “应该没问题” | 可执行断言：显示棋盘格/文字/反色并拍照比对，示波器看 CS 与… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（R02 原位补充：Aider conventions &…）
- 硬件：ESP32-S3 SPI / STM32G4 SPI / RP2040 SPI；引脚：SCLK/MOSI/CS/DC/RESET，3.3 V 供电与去耦电容…
- 寄存器/外设：SPI 寄存器、OLED 控制器命令（0xAE/0xAF/0x20/0x21…
- 时序：SPI 8 MHz，整屏 128×64 刷新 ≤ 20 ms，命令/数据…
- 规则/工具事实：Aider conventions & read-only，计费口径 功能免费开源（Apache-2.0）；模型费用按…；许可 Apache-2.0 开源；约定文件随项目仓库。
- 验收命令：aider --read CONVENTIONS.md
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### R02 检查清单

- [ ] 已写明「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的范围、禁止项与完成定义
- [ ] 已核对「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」所用 Aider 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」关键参数 价格口径：功能免费开源（Apache-2.0）… 与 Aider conventions & read-only（Aider 约定文件与只读/测试选项 · Aider） 实际版本一致
- [ ] 已运行「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的 `aider --read CONVENTIONS.md` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的 默认只修改 /add 的 git 跟踪文件… 准备失败注入或反例检查
- [ ] 已确认「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Aider conventions & read-only R01 提示页 R02 工具事实核验补充」与相关 R02 页面互链并在团队模板/记录中归档

### R02 来源与核验

- Aider 文档：[https://aider.chat/docs/usage/conventions.html](https://aider.chat/docs/usage/conventions.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-023）
- Aider 配置：[https://aider.chat/docs/config.html](https://aider.chat/docs/config.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-023）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-023）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-023）
