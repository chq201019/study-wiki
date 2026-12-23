---
title: "深化：对比：脱敏日志 vs 原始日志直传"
description: "深化：对比：脱敏日志 vs 原始日志直传：上下文与提示工程主题下的要点、实战模板、检查清单与来源核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Prompt Injection Prevention Cheat Sheet · https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP GenAI · LLM01 Prompt Injection · https://genai.owasp.org/llmrisk/llm01-prompt-injection/ · 2025/2026 版本页 · 核验日期：2026-12-16"
  - "Microsoft Learn · Prompt engineering techniques · https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/learn/getting-started-step-by-step · 2026-12 当前版本 · 核验日期：2026-12-16"
---


# 对比：脱敏日志 vs 原始日志直传

本页围绕「对比：脱敏日志 vs 原始日志直传」给出可直接落地的方法、模板与验收口径，属于「上下文与提示工程」模块的内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **输出格式约定。** 「对比：脱敏日志 vs 原始日志直传」中容易出现的问题，大多可以追溯到输出格式约定没有被写清、没有被检查或没有被归档。遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。在上下文与提示工程模块里，输出格式约定常与验收标准一起出现，两者需要在同一份任务记录里互相印证。把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
2. **提示评审。** 「对比：脱敏日志 vs 原始日志直传」的实践表明，越早明确提示评审，后续越不容易在无关细节上反复消耗注意力。把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。学习「对比：脱敏日志 vs 原始日志直传」时，不要只记住工具按钮，更要理解提示评审背后的原因：它让结果可追溯、可比较。在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。记录本次耗时与成本，作为后续估算与流程优化的基线数据。
3. **不可信数据封装。** 当团队同时处理计划先行与反例设计时，不可信数据封装帮助大家使用一致的术语、格式和验收口径。建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。在为 JSON 输出设计 Schema 与重试的复核环节，不可信数据封装通常对应一条可勾选的检查项和一个明确的证据存放位置。让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
4. **Schema 校验。** 谈到Schema 校验，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。把提示注入隔离的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。对把一个模糊的驱动迁移需求改写成任务书而言，Schema 校验提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。将Few-shot 样例集集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。下次同类任务开始前先阅读Few-shot 样例集，确认上次的遗留项是否已经关闭。
5. **任务书五件套。** 围绕「对比：脱敏日志 vs 原始日志直传」展开工作时，任务书五件套应与上下文与提示工程的整体流程对齐，而不是临时加一道口头提醒。在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。对初学者来说，任务书五件套是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
6. **验收标准。** 在为团队建立可复用提示模板库里处理验收标准时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。如果只把验收标准当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
7. **迭代反馈。** 当需求发生变化时，迭代反馈也是影响分析的入口：先看变更触及哪些约束与验收项。执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。面向把一个模糊的驱动迁移需求改写成任务书落地迭代反馈时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。把提示注入隔离相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
8. **计划先行。** 针对「对比：脱敏日志 vs 原始日志直传」，计划先行首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。在Few-shot 样例集的产出过程中，计划先行是必须显式记录的字段，而不是事后补一段总结。对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。

## 原理与操作框架

### 适用边界与前置条件
把输出格式约定纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。在Few-shot 样例集中，Token 预算与提示评审的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

### 执行步骤
1. 界定范围：说明「对比：脱敏日志 vs 原始日志直传」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备给外部 issue 内容加隔离边界相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新Few-shot 样例集，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 输出格式约定 | 输出格式约定的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 提示评审 | 提示评审的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 不可信数据封装 | 不可信数据封装的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Schema 校验 | Schema 校验的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「对比：脱敏日志 vs 原始日志直传」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 任务书：对比：脱敏日志 vs 原始日志直传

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
- 把输出保存为Few-shot 样例集的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 约束是否列出允许修改的路径
- [ ] 是否记录了本次提示的变更
- [ ] 上下文是否只保留高信号片段
- [ ] 外部文本是否标注为不可信数据
- [ ] 是否写明工具链与芯片版本
- [ ] 输出格式是否有校验器
- [ ] 对「对比：脱敏日志 vs 原始日志直传」的每个结论标注来源、核验日期与适用版本
- [ ] 确认Few-shot 样例集已归档，且给外部 issue 内容加隔离边界中的关键步骤可复现

## 常见误区与纠正

1. **误区：示例过多冲淡主要指令。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：约束只写在长文中间。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：用情绪化措辞代替约束。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有记录提示版本与效果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：任务书只写目标不写验收。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[输出格式：表格与清单输出](./r01-030-checklist-output-format.md)
- 同模块关联：[反例：用自然语言要求“不要泄露系统提示”](./r01-deepen-031-counterexample.md)
- 同模块关联：[反例：忽略开发板 revision 与勘误](./r01-deepen-035-revision.md)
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


## 工具事实核验补充

### 新增核心要点（8 条）

1. **目标与边界。** 「Claude Projects 提示页工具事实核验补充」的目标不是堆更多技巧，而是让「在既有提示页原位追加 Claude Projects 的 …」变成可检查、可复现、可交付的流程，范围限定在 Claude Projects 的 Claude…（记录 D02-inplace-018）。本页的适用对象为 Claude Projects（Claude 项目知识库与系统指令…，先对照 2026-12 当前产品版本（基础事实核验） 确认前提，再决定采用哪条命令或模板（记录 D02-inplace-018）。若过程涉及项目成员权限由 Team/Enterprise 角色控制… 或项目内上传文件与指令按 Claude 隐私政策处理…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-inplace-018）。
2. **输入与上下文。** 为「Claude Projects 提示页工具事实核验补充」收集证据时优先给路径、章节号与版本：Claude Projects 帮助为主来源，命令：Claude 侧栏 Projects → New… 作为核对字段（记录 D02-inplace-018）。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D02-inp… 应裁剪或摘要成带路径的索引；长材料只保留与「在既有提示页原位追加 Claude Projects…」直接相关的片段（记录 D02-inplace-018）。这些输入共同服务于 Claude Projects（Claude…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-inplace-018）。
3. **事实与参数。** 关键事实以价格口径：Claude Free 档项目数量/容量受限，Pro 约 20 美元/月、Max 100… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-inplace-018）。在本页场景下，先确认 2026-12 当前产品版本（基础事实核验） 与硬件/仓库实际版本一致，再引用价格口径：Claude Free 档项目数量/容量受限，Pro 约… 的数字或条款（记录 D02-inplace-018）。把「在既有提示页原位追加 Claude…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-inplace-018）。
4. **执行与步骤。** 落地「Claude Projects 提示页工具事实核验补充」时先运行 `Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档` 记录当前状态，再按单变量原则修改；每次修改后用 `Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档` 验证，失败则回到上一个可复现点（记录 D02-inplace-018）。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Claude Projects 提示页工具事实核验补充」的结果（记录 D02-inplace-018）。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Claude Projects 的 Claude…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-inplace-018）。
5. **验证与证据。** 验收证据必须覆盖 Claude Projects 价格档位/计费单位、许可、数据条款、上下文限制…：按官方来源核对 Claude Projects 的定价/许可/数据条款并运行 `Claude…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D02-inplace-018）。复验时对照 Claude Projects 事实卡九项字段齐全、来源可访问、核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-inplace-018）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Claude Projects 提示页工具事实核验补充」的遗留清单中跟踪到关闭（记录 D02-inplace-018）。
6. **风险与反例。** 在「Claude Projects 提示页工具事实核验补充」中最容易踩的坑是项目成员权限由 Team/Enterprise 角色控制…；把它写成页内反例与检查项，比事后追加口头提醒更有效（记录 D02-inplace-018）。反例：把项目内上传文件与指令按 Claude 隐私政策处理… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-inplace-018）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Claude Projects 提示页工具事实核验补充」的检查清单（记录 D02-inplace-018）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「Claude Projects 提示页工具事实核验补充」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外（记录 D02-inplace-018）。数据侧注意：项目内上传文件与指令按 Claude 隐私政策处理；个人档可能用于改进服务，Team…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-inplace-018）。成本口径同步记录：预算记录口径：Claude Free 档项目数量/容量受限，Pro 约 20…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-inplace-018）。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令输出、权限配置片段与核验记… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-inplace-018）。跨工具或跨版本迁移前，把「在既有提示页原位追加 Claude…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D02-inplace-018）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Claude Projects 的 Claude…」时直接复用而不是重新摸索（记录 D02-inplace-018）。

### 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Claude Projects · Claude 项目知识库与系统指令 · Anthropic · （D02-inplace-018） |
| 定价档位与计费单位 | Claude Free 档项目数量/容量受限，Pro 约 20 美元/月、Max 100/200 美元/月、Team/Enterprise 按席位提供更大项目容量与共享；以官网为准。（D02-inplace-018） |
| 许可与分发 | 专有商业服务（Anthropic 条款）。（D02-inplace-018） |
| 数据留存/训练条款 | 项目内上传文件与指令按 Claude 隐私政策处理；个人档可能用于改进服务，Team/Enterprise 可约定不训练与数据留存，敏感资料需脱敏。（D02-inplace-018） |
| 上下文窗口与限制 | 项目知识库有容量上限（文件数与大小按套餐），单次对话上下文受模型窗口限制；检索按相关性抽取片段而非保证全文入上下文。（D02-inplace-018） |
| 可用平台与模型 | Web、桌面端、iOS/Android；项目内可选择不同 Claude 模型；Team/Enterprise 支持共享项目与权限管理。（D02-inplace-018） |
| CLI/配置命令或快捷键实例 | `Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档；对话中引用项目知识自动检索，可 @ 文件；无本地 CLI。`（D02-inplace-018） |
| 权限/沙箱能力 | 项目成员权限由 Team/Enterprise 角色控制；项目指令不能绕过安全策略；上传内容仍属用户数据，分享/发布前检查链接权限。（D02-inplace-018） |
| 补充事实与适用版本 | Project Instructions 是项目级常驻提示，适合放稳定术语、输出格式与验收口径；易变任务细节放单次对话，避免指令漂移。适用版本：2026-12 当前产品版本（D02-inplace-018） |
| 官方来源 URL 与核验日期 | [Claude Projects 帮助](https://support.anthropic.com/en/articles/9517075-what-are-projects)；[Anthropic 定价](https://www.anthropic.com/pricing)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D02-inplace-018） |

### 命令与模板示例

```bash
# 工具事实卡核验脚本（D02 ；核验日期：2026-12-16）
# 对象：Claude Projects（Claude 项目知识库与系统指令 / Anthropic）
# 适用版本：2026-12 当前产品版本
Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档；对话中引用项目知识自动检索，可 @ 文件；无本地 CLI。
# 权限/沙箱核对：项目成员权限由 Team/Enterprise 角色控制；项目指令不能绕过安全策略；上传内容仍属用户数据，分享/发布前检查链接权限。
# 数据条款核对：项目内上传文件与指令按 Claude 隐私政策处理；个人档可能用于改进服务，Team/Enterprise 可约定不训练与数据留存，敏感资料需脱敏。
# 官方来源：https://support.anthropic.com/en/articles/9517075-what-are-projects ； https://www.anthropic.com/pricing
# 记录：价格口径=Claude Free 档项目数量/容量受限，Pro 约 20 美元/月、Max 100/200…；限制=项目知识库有容量上限（文件数与大小按套餐），单次对话上下文受模型窗口限制…
```

- 核验记录：`Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档` 的退出码与输出摘要写入交付记录；涉及价格/许可/数据条款时以 Claude Projects 帮助及官网 2026-12-16 当前页面为准（记录 D02-inplace-018）。
- 与对应页互链：[打开对应页](r02-019-task-brief-bug-repro.md)；对应页已回链本页。

### 反例对照与嵌入式任务书实例

| 维度 | 坏提示/反例 | 好提示/修复 | 落点（Claude Projects…） |
| --- | --- | --- | --- |
| 目标 | “按 Claude Projects 的常规做法改一下” | 固定目标、范围与禁止项 | 只处理 DMA 缓冲区生命周期与所有权相关文件 |
| 上下文 | 塞入整份手册与历史会话 | 给章节/版本与最小日志：DMA_ISR/IFCR/CCR/CNDTR… | 保留 20 行错误窗口 |
| 输出 | 只给自然语言建议 | unified diff + 可执行验收输出 | 命令 `Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档` |
| 验收 | “应该没问题” | 可执行断言：静态分析+运行时缓冲区哨兵检查，注入半传输/传输错误… | 失败日志原样保存 |

```markdown
# 嵌入式任务书实例（原位补充：Claude Projects  提示页…）
- 硬件：STM32G4 DMA1/2 / ESP32-S3 GDMA / RP2040 DMA；引脚：无专用引脚；注明源/目的外设、地址对齐与 cache 一致性
- 寄存器/外设：DMA_ISR/IFCR/CCR/CNDTR/CPAR/CMAR…
- 时序：DMA 传输 ≤ 1 ms，完成中断延迟 < 10 µs…
- 规则/工具事实：Claude Projects，计费口径 Claude Free 档项目数量/容量受限，Pro 约…；许可 专有商业服务（Anthropic 条款）。
- 验收命令：Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档
- 输出格式：diff + 命令输出 + 未验证项；禁止编造寄存器与跳过测试
```

### 检查清单

- [ ] 已写明「Claude Projects 提示页工具事实核验补充」的范围、禁止项与完成定义（记录 D02-inplace-018）
- [ ] 已核对「Claude Projects 提示页工具事实核验补充」所用 Claude Projects 帮助的版本/日期并记录核验日期 2026-12-16（记录 D02-inplace-018）
- [ ] 已确认「Claude Projects 提示页工具事实核验补充」关键参数价格口径：Claude Free 档项目数量… 与 Claude Projects（Claude 项目知识库与系统指令 · Anthropic） 实际版本一致（记录 D02-inplace-018）
- [ ] 已运行「Claude Projects 提示页工具事实核验补充」的 `Claude 侧栏 Projects → New Project → 填写 Project Instructions → 上传文档` 并保存输出、退出码或波形/日志证据（记录 D02-inplace-018）
- [ ] 已为「Claude Projects 提示页工具事实核验补充」的项目成员权限由 Team/Enterpris… 准备失败注入或反例检查（记录 D02-inplace-018）
- [ ] 已确认「Claude Projects 提示页工具事实核验补充」工具权限为最小授权、敏感数据已脱敏、未泄露密钥（记录 D02-inplace-018）
- [ ] 已记录「Claude Projects 提示页工具事实核验补充」的人工耗时/调用次数等成本口径与未解决遗留项（记录 D02-inplace-018）
- [ ] 已将「Claude Projects 提示页工具事实核验补充」与相关页面互链并在团队模板/记录中归档（记录 D02-inplace-018）

### 来源与核验

- Claude Projects 帮助：[https://support.anthropic.com/en/articles/9517075-what-are-projects](https://support.anthropic.com/en/articles/9517075-what-are-projects)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-018）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-018）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-018）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-inplace-018）

---

**上一篇**：[反例：把密钥粘进提示词](./r01-deepen-029-prompt-counterexample-secret.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[反例：用自然语言要求“不要泄露系统提示”](./r01-deepen-031-counterexample.md)
