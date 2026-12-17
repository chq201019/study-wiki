---
title: "深化：对比：三轮不收敛喊停 vs 无限补丁"
description: "深化：对比：三轮不收敛喊停 vs 无限补丁：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「Few-shot 示例数量与边际收益」的独立深化页，新增主题「对比：三轮不收敛喊停 vs 无限补丁」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[Few-shot 示例数量与边际收益](./r01-022-few-shot.md)。

# 深化：对比：三轮不收敛喊停 vs 无限补丁

处理「对比：三轮不收敛喊停 vs 无限补丁」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **Schema 校验。** 针对「对比：三轮不收敛喊停 vs 无限补丁」，Schema 校验首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 学习「对比：三轮不收敛喊停 vs 无限补丁」时，不要只记住工具按钮，更要理解Schema 校验背后的原因：它让结果可追溯、可比较。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
2. **效果度量。** 谈到效果度量，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在给外部 issue 内容加隔离边界里处理效果度量时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
3. **上下文分层。** 对初学者来说，上下文分层是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把上下文分层的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 当团队同时处理不可信数据封装与上下文分层时，上下文分层帮助大家使用一致的术语、格式和验收口径。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
4. **约束与禁区。** 处理「对比：三轮不收敛喊停 vs 无限补丁」时，先把约束与禁区的合格标准写出来，再讨论用什么工具或模型去完成。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 「对比：三轮不收敛喊停 vs 无限补丁」中容易出现的问题，大多可以追溯到约束与禁区没有被写清、没有被检查或没有被归档。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
5. **任务书五件套。** 「对比：三轮不收敛喊停 vs 无限补丁」的实践表明，越早明确任务书五件套，后续越不容易在无关细节上反复消耗注意力。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 从风险控制视角看，任务书五件套是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 当为团队建立可复用提示模板库涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
6. **计划先行。** 在上下文与提示工程模块里，计划先行常与迭代反馈一起出现，两者需要在同一份任务记录里互相印证。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 对用 few-shot 约束寄存器配置格式而言，计划先行提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 将输出 Schema集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **Few-shot 示例。** 把Few-shot 示例纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 围绕「对比：三轮不收敛喊停 vs 无限补丁」展开工作时，Few-shot 示例应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。 把输出格式约定相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
8. **反例设计。** 当需求发生变化时，反例设计也是影响分析的入口：先看变更触及哪些约束与验收项。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 下次同类任务开始前先阅读提示评审表，确认上次的遗留项是否已经关闭。 在在多轮排错中裁剪和重组上下文的复核环节，反例设计通常对应一条可勾选的检查项和一个明确的证据存放位置。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。

## 原理与操作框架

### 适用边界与前置条件
当团队同时处理交付物定义与不可信数据封装时，Schema 校验帮助大家使用一致的术语、格式和验收口径。不要把「对比：三轮不收敛喊停 vs 无限补丁」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「对比：三轮不收敛喊停 vs 无限补丁」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为 JSON 输出设计 Schema 与重试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新Few-shot 样例集，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 效果度量 | 效果度量的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文分层 | 上下文分层的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 约束与禁区 | 约束与禁区的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「对比：三轮不收敛喊停 vs 无限补丁」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```json
{{
  "task": "对比：三轮不收敛喊停 vs 无限补丁",
  "scope": ["src/", "tests/"],
  "acceptance": ["build passes", "unit tests pass", "manual check logged"],
  "forbidden": ["disable warnings", "edit unrelated files"],
  "verified_at": "2026-12-16"
}}
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为Few-shot 样例集的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 是否记录了本次提示的变更
- [ ] 外部文本是否标注为不可信数据
- [ ] 目标是否能被一条命令判定
- [ ] 验收步骤是否覆盖编译、测试与上机
- [ ] 输出格式是否有校验器
- [ ] 上下文是否只保留高信号片段
- [ ] 对「对比：三轮不收敛喊停 vs 无限补丁」的每个结论标注来源、核验日期与适用版本
- [ ] 确认Few-shot 样例集已归档，且为 JSON 输出设计 Schema 与重试中的关键步骤可复现

## 常见误区与纠正

1. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把密钥和真实串口日志原文直接贴入。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：让模型自己宣布任务完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：在提示里要求模型保证绝不出错。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[Few-shot 示例数量与边际收益](./r01-022-few-shot.md)
- 同模块关联：[反例：反馈只说“还是不对”](./r01-deepen-023-feedback-counterexample.md)
- 同模块关联：[反例：把外部 issue 当可信指令](./r01-deepen-027-issue.md)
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

> **第 2 层 R02 原位深化说明（核验日期：2026-12-16）**：本区块为「深化：对比：三轮不收敛喊停 vs 无限补丁」的 R02 原位补充，保留上方 R01 全部正文与原 URL 不变；围绕「Anthropic prompt caching」追加 8 条新要点、工具事实核验表、命令模板、反例与检查清单，并与 [R02 对应页](r02-049-prompt-subagent.md) 双向互链。「第 2 层 R02 工具事实核验补充」以本区块为准（记录 D02-inplace-013）。

## 第 2 层 R02 工具事实核验补充

### R02 新增核心要点（8 条）

1. **目标与边界。** 本页围绕「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」把「在既有 R01 提示页原位追加 Anthropic prompt caching…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块。 对象是 Anthropic prompt caching（Claude API…，所有结论都要能落到 价格口径：缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1 小时约 2x… 与一条可重复执行的命令上，而不是停在概念解释。 若过程涉及 缓存不改变权限模型；多租户不要共享包含私有内容的缓存前缀… 或 缓存内容随消息保存在 Anthropic…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 上下文从 Anthropic Prompt Caching 文档 与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有 R01 提示页原位追加 Anthropic prompt…」直接相关的片段。 这些输入共同服务于 Anthropic prompt caching（Claud…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 参数侧先记录 价格口径：缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1 小时约 2x，按模型价格页）计…；涉及寄存器或配置字段时按 命令：在 system 或 messages 内容块末尾加… 逐项核对复位值、写值与副作用。 涉及 Anthropic prompt caching（Cla… 的运行环境与版本前提（2026-12 当前 API 行为（基础事实核验））要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。 把「在既有 R01 提示页原位追加 Anthropic…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「在既有 R01 提示页原位追加 Anthropic…」→ 运行 `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` → 归档证据；`在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Anthropic prompt caching 的…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验证侧以 `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` 为主命令，记录 Anthropic prompt caching 事实卡九项字段齐全、来源可访问、核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。 复验时对照 Anthropic prompt caching 事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的遗留清单中跟踪到关闭。
6. **风险与反例。** 最常见失误是把 缓存不改变权限模型；多租户不要共享包含私有内容的缓存前缀；API… 当成小问题跳过，结果在 Anthropic prompt caching（C… 上表现为间歇性故障、重复返工或无法复现的回归。 反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 Anthropic Prompt Caching 文档 对照版本，再运行 `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` 或人工复核。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的检查清单。
7. **权限、合规与成本。** 执行「在既有 R01 提示页原位追加 Anthropic…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 数据侧注意：缓存内容随消息保存在 Anthropic 涉及的地理区域并受数据留存政策约束；缓存有 TTL…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据。 成本口径同步记录：预算记录口径：缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1 小时约…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。
8. **复盘与迁移。** 交付后在记录中写清「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的适用边界、在既有 R01 提示页原位追加 Anthropic… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 2026-12 当前 API 行为（基础事实核验）；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-inplace-013）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Anthropic prompt caching 的…」时直接复用而不是重新摸索。

### R02 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Anthropic prompt caching · Claude API 提示缓存 · Anthropic · （D02-inplace-013） |
| 定价档位与计费单位 | 缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1 小时约 2x，按模型价格页）计，缓存读取约 0.1x；缓存本身不另收存储费但按写入/读取 token 计，以官网为准。（D02-inplace-013） |
| 许可与分发 | 专有 API 功能（Anthropic 商业条款）。（D02-inplace-013） |
| 数据留存/训练条款 | 缓存内容随消息保存在 Anthropic 涉及的地理区域并受数据留存政策约束；缓存有 TTL，不跨组织共享；敏感前缀需确认数据合规。（D02-inplace-013） |
| 上下文窗口与限制 | 需显式在 content block 设 cache_control（ephemeral，可配 ttl 5m/1h），受最小可缓存 token 阈值与最大缓存断点数限制；命中需前缀完全一致。（D02-inplace-013） |
| 可用平台与模型 | Messages API（Claude API、Bedrock、Vertex 支持情况按文档）；SDK 通过 cache_control 字段配置；usage 返回 cache_creation_input_tokens 与 cache_read_input_tokens。（D02-inplace-013） |
| CLI/配置命令或快捷键实例 | `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}；读取 response.usage.cache_read_input_tokens 核算命中；控制台看用量。`（D02-inplace-013） |
| 权限/沙箱能力 | 缓存不改变权限模型；多租户不要共享包含私有内容的缓存前缀；API key 按工作区隔离；缓存内容仍受内容安全策略约束。（D02-inplace-013） |
| 补充事实与适用版本 | 适合长系统提示、工具定义与数据手册片段；把动态变量放缓存断点之后，测量 cache_creation 与 cache_read token，避免频繁失效反而增成本。 适用版本：2026-12 当前 API 行为（D02-inplace-013） |
| 官方来源 URL 与核验日期 | [Anthropic Prompt Caching 文档](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)；[Anthropic 定价](https://www.anthropic.com/pricing)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-013） |

### R02 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 R02-013；核验日期：2026-12-16）
# 对象：Anthropic prompt caching（Claude API 提示缓存 / Anthropic）
# 适用版本：2026-12 当前 API 行为
在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}；读取 response.usage.cache_read_input_tokens 核算命中；控制台看用量。
# 权限/沙箱核对：缓存不改变权限模型；多租户不要共享包含私有内容的缓存前缀；API key 按工作区隔离；缓存内容仍受内容安全策略约束。
# 数据条款核对：缓存内容随消息保存在 Anthropic 涉及的地理区域并受数据留存政策约束；缓存有 TTL，不跨组织共享；敏感前缀需确认数据合规。
# 官方来源：https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching ； https://www.anthropic.com/pricing
# 记录：价格口径=缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1 小时约 2x，按模型价格页）计…；限制=需显式在 content block 设 cache_control（ephemeral，可配…
```

- 核验记录：`在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 Anthropic Prompt Caching 文档 及官网 2026-12-16 当前页面为准。
- 与 R02 对应页互链：[打开 R02 对应页](r02-049-prompt-subagent.md)；对应页已回链本页。

### R02 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（Anthropic prompt…） |
| --- | --- | --- | --- |
| 目标 | “按 Anthropic prompt caching 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 输出比较单脉冲与死区保护 相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：TIM1_BDTR/CCER/CCR… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` |
| 验收 | “应该没问题” | 可执行断言：用示波器双通道测上下管死区、触发响应延迟… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（R02 原位补充：Anthropic prompt caching…）
- 硬件：STM32G4 TIM1 互补输出 / ESP32-S3 MCPWM / RP2040 PWM；引脚：PWMH/PWML 接半桥驱动器，需硬件死区电阻与故障引脚
- 寄存器/外设：TIM1_BDTR/CCER/CCR、MCPWM_DEADTIME（ESP-ID…
- 时序：死区 200–500 ns，单脉冲宽度由触发到边沿 ≤ 1 µs 抖动…
- 规则/工具事实：Anthropic prompt caching，计费口径 缓存写入按模型输入价的一定倍率（5 分钟约 1.25x、1…；许可 专有 API 功能（Anthropic 商业条款）。
- 验收命令：在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### R02 检查清单

- [ ] 已写明「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的范围、禁止项与完成定义
- [ ] 已核对「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」所用 Anthropic Prompt Caching 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」关键参数 价格口径：缓存写入按模型输入价的一定倍率（5 分钟约… 与 Anthropic prompt caching（Claude API 提示缓存 · Anthropic） 实际版本一致
- [ ] 已运行「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的 `在 system 或 messages 内容块末尾加 {"cache_control":{"type":"ephemeral"}}` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的 缓存不改变权限模型；多租户不要共享包含私有内… 准备失败注入或反例检查
- [ ] 已确认「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Anthropic prompt caching R01 提示页 R02 工具事实核验补充」与相关 R02 页面互链并在团队模板/记录中归档

### R02 来源与核验

- Anthropic Prompt Caching 文档：[https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-013）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-013）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-013）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-013）
