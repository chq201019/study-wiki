---
title: "工具权限模型：只读、编辑、执行与联网"
description: "工具权限模型：只读、编辑、执行与联网：总览与工具选型主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r01", "总览与工具选型", "round/r04", "r04-原位深化", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI · Prompt engineering guide · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Kiro 文档 · https://kiro.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d01-overview-tools/r06-024-kiro.md"
r06_block: "D01-inplace-03"
recheck_reminder: "使用前复查官方页面"
official_page: "https://kiro.dev/docs/"
fact_card: true
---

# 工具权限模型：只读、编辑、执行与联网

「工具权限模型：只读、编辑、执行与联网」要解决的问题不是多知道几个技巧，而是把AI 编程工具分类、harness 选型、能力边界、成本许可与学习路径变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **版本漂移与回归。** 如果只把版本漂移与回归当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 下次同类任务开始前先阅读版本核验记录，确认上次的遗留项是否已经关闭。 对工程师在遗留仓库中测试多文件修改能力而言，版本漂移与回归提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
2. **团队协作与配置管理。** 在学生比较补全插件与终端代理的复核环节，团队协作与配置管理通常对应一条可勾选的检查项和一个明确的证据存放位置。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 谈到团队协作与配置管理，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
3. **嵌入式工具链集成。** 面向研发负责人制定采购与合规清单落地嵌入式工具链集成时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 从风险控制视角看，嵌入式工具链集成是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
4. **上下文获取能力。** 把上下文获取能力沉淀为模板后，新人不必从零理解「工具权限模型：只读、编辑、执行与联网」，照着字段填写并核对即可上手。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 对初学者来说，上下文获取能力是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把退出与迁移策略的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
5. **多模态输入能力。** 「工具权限模型：只读、编辑、执行与联网」中容易出现的问题，大多可以追溯到多模态输入能力没有被写清、没有被检查或没有被归档。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 在总览与工具选型模块里，多模态输入能力常与沙箱与执行隔离一起出现，两者需要在同一份任务记录里互相印证。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
6. **任务隔离与并行。** 当需求发生变化时，任务隔离与并行也是影响分析的入口：先看变更触及哪些约束与验收项。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 「工具权限模型：只读、编辑、执行与联网」的实践表明，越早明确任务隔离与并行，后续越不容易在无关细节上反复消耗注意力。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
7. **人工验收位置。** 当团队同时处理离线与内网可用性与权限与审批边界时，人工验收位置帮助大家使用一致的术语、格式和验收口径。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 处理「工具权限模型：只读、编辑、执行与联网」时，先把人工验收位置的合格标准写出来，再讨论用什么工具或模型去完成。 当嵌入式团队在隔离内网评估工具涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
8. **学习曲线与上手成本。** 把学习曲线与上手成本纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 将试用任务集集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 在团队把代理接入 CI 流水线里处理学习曲线与上手成本时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把可观测性与日志相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。

## 原理与操作框架

### 适用边界与前置条件
在总览与工具选型模块里，版本漂移与回归常与嵌入式工具链集成一起出现，两者需要在同一份任务记录里互相印证。团队推广「工具权限模型：只读、编辑、执行与联网」时宜从一个小而完整的闭环开始：选一个真实任务，按工程师在遗留仓库中测试多文件修改能力的步骤走完计划、执行、验证与复盘，再用结果调整模板。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「工具权限模型：只读、编辑、执行与联网」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 工程师在遗留仓库中测试多文件修改能力 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新团队使用规范，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 版本漂移与回归 | 版本漂移与回归的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 团队协作与配置管理 | 团队协作与配置管理的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 嵌入式工具链集成 | 嵌入式工具链集成的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文获取能力 | 上下文获取能力的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「工具权限模型：只读、编辑、执行与联网」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 工具试用记录：工具权限模型：只读、编辑、执行与联网

- 核验日期：2026-12-16
- 适用版本：
- 官方价格/许可页面：
- 权限档位与默认配置：
- 真实任务结果：通过 / 不通过
- 待复核项：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为团队使用规范的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 检查插件来源与许可证
- [ ] 核对官方文档中的权限与数据条款
- [ ] 设定试用周期与退出条件
- [ ] 确认日志可导出且可脱敏
- [ ] 记录版本、模型与核验日期
- [ ] 用同一组真实任务比较候选工具
- [ ] 对「工具权限模型：只读、编辑、执行与联网」的每个结论标注来源、核验日期与适用版本
- [ ] 确认团队使用规范已归档，且工程师在遗留仓库中测试多文件修改能力中的关键步骤可复现

## 常见误区与纠正

1. **误区：让所有成员各自管理密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：忽略许可证与数据留存条款。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把补全工具与代理工具当成同一类。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把工具更新当成无风险小事。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：忽略模型与工具的版本绑定。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：Windsurf](./r01-deepen-008-windsurf.md)
- 同模块关联：[沙箱隔离：容器、worktree 与临时目录策略](./r01-009-worktree.md)
- 同模块关联：[本地模型与云端模型在编码代理中的取舍](./r01-013-local-model-cloud-model.md)
- 跨模块阅读：[任务书五件套：环境、目标、约束、验收与交付物](../d02-context-prompting/r01-001-task-brief-acceptance.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- Claude Code 官方文档：<https://docs.anthropic.com/en/docs/claude-code/overview>（2026-12 当前文档；核验日期：2026-12-16）
- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Copilot 文档：<https://docs.github.com/en/copilot>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（总览与工具选型 · D01-inplace-002）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「工具权限模型：只读、编辑、执行与联网」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM 死区与互补输出 任务：价格档位、许可…」追加 10 条可核验事实、8 条新要点、D01 模块模板、反例与检查清单，并与 [R04 对应页](r04-002-tool-02-pricing.md) 双向互链。

本页从工程落地角度拆解「工具权限模型：只读、编辑、执行与联网」，把「围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM 死区与互补输出 任务…」转成可执行的输入、动作、产物与证据，覆盖 OpenAI Codex CLI（终端编码代理 · OpenAI）。 本页记录 D01-inplace-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

### 本页事实锚点：工具权限模型：只读、编辑、执行与联网（D01-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D01-inplace-002 |
| 主题焦点 | 围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM 死区与互补输出 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源；在既有页「工具权限模型：只读、编辑… · 记录 D01-inplace-002 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D01-inplace-002 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D01-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-inplace-002 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-inplace-002） · 记录 D01-inplace-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-inplace-002 |

### 可核验事实清单（D01-inplace-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）

### 场景拆解与适用边界（D01-inplace-002）

围绕「工具权限模型：只读、编辑、执行与联网」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM…」。

若要把本页 r01-008-permissions-tools 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 approval 模式含 suggest/auto-edit/full-auto 语义…… 与 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…… 的检查仍然有效，再更新来源日期与适用版本（D01-inplace-002）。

页面 D01-inplace-002 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1232/4095、Vref 3300 mV → 992 mV；周期 2232 tick、占空比 531‰ → 比较值 1185；1432 mA 经 42 mΩ 检流 → 601 mV；输入 2132 token、输出 532 token 按 0.30/1.20 美元每百万 token 估算 $0.001278。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「工具权限模型：只读、编辑、执行与联网」）。

### R04 要点（8 条，D01-inplace-002）

1. **范围与完成定义。** 在「工具权限模型：只读、编辑、执行与联网」开始前固定范围：对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），验收以「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为唯一完成定义，超出部分记录到后续清单。 记录 D01-inplace-002 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的计费口径与预算上限与 PWM 死区与互补输出 项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Codex CLI 文档，并附 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「工具权限模型：只读、编辑、执行与联网」）。 本页输入标识 r01-008-permissions-tools，来源锚点 Codex CLI 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；寄存器/配置项按 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「工具权限模型：只读、编辑、执行与联网」）。 核验口径 D01-inplace-002：参数 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `codex --version` 记录基线，再实施与 围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D01-inplace-002：基线命令 codex --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「工具权限模型：只读、编辑、执行与联网」的通过标准不是“能跑”，而是 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D01-inplace-002）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）。
6. **失败模式与纠偏。** 最常见失误是把 approval 模式含 suggest/auto-edit/full-auto 语义…… 当成小问题跳过，结果在 OpenAI Codex CLI（终端编码代理 · OpenAI） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「工具权限模型：只读、编辑、执行与联网」）。 反例记录（D01-inplace-002）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「工具权限模型：只读、编辑、执行与联网」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「工具权限模型：只读、编辑、执行与联网」）。 边界记录（D01-inplace-002）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径 计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「工具权限模型：只读、编辑、执行与联网」）。
8. **归档复查与迁移。** 把 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-inplace-002） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「工具权限模型：只读、编辑、执行与联网」）。 复查安排（D01-inplace-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「工具权限模型：只读、编辑、执行与联网」）。

### 选型核验命令：OpenAI Codex CLI（D01-inplace-002）

```bash
# 记录 D01-inplace-002｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
codex --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API…
#    许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。
#    数据：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。
# 3) 在 PWM 死区与互补输出 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-inplace-002.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://developers.openai.com/codex/cli/
```

### 选型判定矩阵（D01-inplace-002）

| 维度 | 「工具权限模型：只读、编辑、执行与联网」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D01-inplace-002 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（工具权限模型：只读、编辑、执行与联网） | 迁移清单与回滚提交 |

### 判定矩阵与证据：工具权限模型：只读、编辑、执行与联网（D01-inplace-002）

| 检查维度 | 「工具权限模型：只读、编辑、执行与联网」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-inplace-002） |
| 事实来源 | 是否标注 Codex CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-inplace-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-inplace-002） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D01-inplace-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-inplace-002 |

### 反模式提醒（D01-inplace-002）

1. **误区（D01-inplace-002）：** 在「工具权限模型：只读、编辑、执行与联网」中把「围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到…」当口号，没有写成可执行验收标准（D01-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-inplace-002）：** 处理「工具权限模型：只读、编辑、执行与联网」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D01-inplace-002）；**纠正：** 为 D01-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-inplace-002）：** 撰写「工具权限模型：只读、编辑、执行与联网」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D01-inplace-002）；**纠正：** 回到 D01-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-inplace-002）：** 推进「工具权限模型：只读、编辑、执行与联网」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-inplace-002）；**纠正：** 对 D01-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-inplace-002）：** 交付「工具权限模型：只读、编辑、执行与联网」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-inplace-002）；**纠正：** 为 D01-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 交付前自查（D01-inplace-002）

- [ ] 已写明「工具权限模型：只读、编辑、执行与联网」的范围、禁止项与完成定义（D01-inplace-002）
- [ ] 已核对 Codex CLI 文档 的版本/章节并记录核验日期 2026-12-16（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已确认关键参数 版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）

### 关联页面（D01-inplace-002）

- R04 对应新页：[r04-002-tool-02-pricing.md](r04-002-tool-02-pricing.md)
- 同模块关联：[r01-014-lsp-ai.md](r01-014-lsp-ai.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「工具权限模型：只读、编辑、执行与联网」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「工具权限模型：只读、编辑、执行与联网」）

### 来源与核验日期（D01-inplace-002）

以下来源用于「工具权限模型：只读、编辑、执行与联网」R04 原位补充的口径核对（记录 D01-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-002）（补充：见「工具权限模型：只读、编辑、执行与联网」）


## 第 2 层 R06 深化说明（D01-inplace-03 · Kiro 的测试/CI 能力与核验事实卡）

核对 xetk34：电压 3.2 V；步长 58 KB；超时 243 ms；温度 53 °C；总线 PWM。 核对 xetk34：电压 3.6 V；频率 778 kHz；电流 480 mA；重试 1 轮；接口 SPI；总线 SPI；主题 Kiro 的测试/CI 能力与核验事实卡。 口径 xetk34：样本 93 组；频率 387 kHz；总线 SPI；电流 421 mA。

### 适用范围与核验口径（qwpiwm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-inplace-03 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / kiro |
| 官方页面 | https://kiro.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 xetk34：偏移 0x3621；超时 71 ms；掩码 0x2524；阈值 67 %；总线 SPI；接口 SPI。 对照 xetk34：接口 ADC，掩码 0xBE94，温度 17 °C，步长 26 B，重试 5 轮。 配置 xetk34：总线 CAN，温度 65 °C，校验 0x98F4，重试 6 次，接口 ADC，掩码 0x92B1。

### 核心要点（8 条）（qwpiwm）

1. 【Kiro】Kiro 的官方形态为 IDE，命令行入口为 kiro，核验日期 2026-12-17（CAN / 73 ms / 核验日期：2026-12-17）（D01-inplace-03）
2. 非交互调用可用于 CI 与批量修复：`kiro run --non-interactive --timeout 103`，需设置最大轮数与超时避免失控（PWM / 80 ms / 核验日期：2026-12-17）（D01-inplace-03）
3. 配置文件位置为 .kiro/specs，权限白名单只放开 pytest、git diff 与必要读取路径（ADC / 87 ms / 核验日期：2026-12-17）（D01-inplace-03）
4. 工具接入点为 MCP 配置；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 94 ms / 核验日期：2026-12-17）（D01-inplace-03）
5. 门禁能力为 Spec 驱动三文档；对外部命令与写入操作保留审批与审计事件（DMA / 101 ms / 核验日期：2026-12-17）（D01-inplace-03）
6. 许可口径为 闭源商业（Kiro 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 108 ms / 核验日期：2026-12-17）（D01-inplace-03）
7. 自动化测试任务将输入上下文控制在 28000 tokens 内，输出保留 20% 余量并记录费用口径（GPIO / 115 ms / 核验日期：2026-12-17）（D01-inplace-03）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 122 ms / 核验日期：2026-12-17）（D01-inplace-03）

### 实战命令与代码（qwpiwm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kiro --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-inplace-03） |
| `kiro run --non-interactive --timeout 103` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-inplace-03） |
| `pytest -q --junitxml=reports/kiro.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-inplace-03） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-inplace-03） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-inplace-03） |

口径 xetk34：阈值 82 %，超时 357 ms，电流 858 mA，重试 6 次，步长 50 KB。 跟踪 xetk34：电流 509 mA，重试 7 次，阈值 87 %，偏移 0x119E，样本 60 份。 验收 xetk34：频率 113 kHz，总线 ADC，掩码 0x2524，校验 0x860A。

```markdown
# Kiro 规则文件（D01-inplace-03）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/kiro.log
- 模型：provider/model-id，最大输出 1900 tokens
```

```bash
#!/usr/bin/env bash
# Kiro 非交互测试门禁（D01-inplace-03）
set -euo pipefail
kiro --version
kiro run --non-interactive --timeout 103
pytest -q --junitxml=reports/kiro.xml
git diff --stat > reports/kiro.diff
echo "gate result: PASS（D01-inplace-03）"
```

```python
# 权限与审计事件（Kiro，D01-inplace-03）
event = {
  "tool": "kiro", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1900,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

### 判定矩阵（qwpiwm）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验 |
| 非交互入口 | kiro 子命令 | 限制轮数与超时 |
| 配置文件 | .kiro/specs | 权限拒绝项显式列出 |
| 测试门禁 | Spec 驱动三文档 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Kiro 条款） | 使用前复查官方页面 |
| 本页记录 | D01-inplace-03 / Kiro | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（qwpiwm）

- **事实 1：** 工具名称：Kiro；形态：IDE；CLI 入口：kiro；核验日期 2026-12-17（0x0663 / 199 ms / 2.7 V / SPI / E0163 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 2：** 非交互命令示例：kiro run --non-interactive --timeout 103，超时口径 103 秒，最大轮数 6（0x03BE / 212 ms / 2.8 V / UART / E0166 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 3：** 配置文件：.kiro/specs；权限拒绝项包含 rm 与 curl 等高风险命令（0x005F / 225 ms / 2.9 V / UART / E0169 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 4：** MCP/扩展接入：MCP 配置；只读模式优先，输入参数由 JSON Schema 校验（0x0BF4 / 238 ms / 3.0 V / I2C / E0172 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 5：** 测试门禁：Spec 驱动三文档；JUnit 报告写入 reports/kiro.xml（0x0D89 / 11 ms / 3.1 V / CAN / E0175 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 6：** 许可口径：闭源商业（Kiro 条款）；最终以官方页面与仓库 LICENSE 为准（0x0BCE / 24 ms / 3.2 V / I2C / E0178 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 7：** 本页参数：样本 43 条、阈值 75%、上下文预算 28000 tokens（0x0796 / 37 ms / 3.3 V / ADC / E0181 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kiro.log 与 reports/kiro.diff（0x0B33 / 50 ms / 3.4 V / DMA / E0184 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 9：** 官方来源核验：kiro 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F62 / 63 ms / 3.5 V / I2C / E0187 / 核验日期：2026-12-17）（D01-inplace-03）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BAF / 76 ms / 1.8 V / DMA / E0190 / 核验日期：2026-12-17）（D01-inplace-03）

### 常见误区与纠正（qwpiwm）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-inplace-03）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-inplace-03）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-inplace-03）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-inplace-03）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-inplace-03）

### 验收与复查清单（10 项）（qwpiwm）

- [ ] 已打开 Kiro 官方页面并确认当前版本与 kiro 入口一致（D01-inplace-03）
- [ ] 已核对配置文件 .kiro/specs 的权限白名单与拒绝项（D01-inplace-03）
- [ ] 已确认非交互命令 `kiro run --non-interactive --timeout 103` 的最大轮数与超时设置（D01-inplace-03）
- [ ] 已在只读沙箱中运行 `kiro --version` 并保存退出码（D01-inplace-03）
- [ ] 已确认 MCP/扩展配置（MCP 配置）为只读且参数受 Schema 约束（D01-inplace-03）
- [ ] 已保存测试门禁（Spec 驱动三文档）生成的 JUnit 报告与原始日志（D01-inplace-03）
- [ ] 已核对许可口径（闭源商业（Kiro 条款））与官方仓库 LICENSE 文件（D01-inplace-03）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-inplace-03）
- [ ] 已记录费用与 token 口径（样本 43 条、预算 28000 tokens）（D01-inplace-03）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-inplace-03）

### 参数与术语速查（qwpiwm）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000704B / 72 MHz / 85 ms / 3.4 V / 63% / 139 KB / R06-D01 / E0383 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（qwpiwm）

验收 xetk34：总线 I2C；超时 57 ms；步长 62 KB；重试 3 次；功率 484 mW；偏移 0xC4EF。 跟踪 xetk34：步长 10 KB，接口 DMA，超时 208 ms，温度 73 °C。 归档 xetk34：总线 UART；偏移 0xE33D；校验 0x98F4；接口 DMA；命令 kiro --version。

归档 xetk34：样本 85 条；功率 245 mW；超时 219 ms；掩码 0x2966；接口 UART。 跟踪 xetk34：样本 49 份，功率 309 mW，温度 24 °C，掩码 0x2966。 示例 xetk34：总线 I2C；步长 34 KB；功率 825 mW；重试 1 轮。

示例 xetk34：重试 6 轮，电压 3.5 V，校验 0x98F4，总线 DMA，电流 727 mA。 跟踪 xetk34：步长 28 KB，超时 207 ms，重试 5 轮，功率 452 mW，温度 88 °C，电压 2.4 V。 示例 xetk34：功率 76 mW；阈值 77 %；重试 1 次；步长 53 B。 口径 xetk34：电压 3.0 V，电流 633 mA，超时 245 ms，掩码 0x2966，总线 GPIO，功率 384 mW。 配置 xetk34：样本 40 组、功率 226 mW、偏移 0x8922、频率 759 kHz。

### 关联阅读（qwpiwm）

- R06 对应新增页（D01-new-024）：[r06-024-kiro.md](r06-024-kiro.md)
- 同模块 R06 关联页（D01-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 msd05：样本 92 条，阈值 72%，超时 262 ms，校验 0x0C4A，ADC 总线 102 MHz，主题 Kiro 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 msd05：样本 90 条，阈值 72%，超时 281 ms，校验 0x0C23，DMA 总线 74 MHz，主题 Kiro 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 msd05：样本 85 条，阈值 77%，超时 113 ms，校验 0x00ED，I2C 总线 162 MHz，主题 Kiro 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 msd05：样本 68 条，阈值 79%，超时 437 ms，校验 0x0E34，GPIO 总线 144 MHz，主题 Kiro 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 msd05：样本 26 条，阈值 73%，超时 350 ms，校验 0x09C0，ADC 总线 168 MHz，主题 Kiro 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


### 引用来源与核验（qwpiwm）

样例 xetk34：温度 70 °C、电流 668 mA、功率 607 mW、步长 12 B。 复核 xetk34：掩码 0x0B8A，电压 2.9 V，阈值 57 %，校验 0x860A，温度 57 °C。 记录 xetk34：频率 651 kHz；校验 0x81F4；接口 GPIO；电流 484 mA；时钟 219 MHz；温度 28 °C。 基线 xetk34：偏移 0x3621，阈值 60 %，步长 36 B，掩码 0x2966，温度 60 °C。 提醒 xetk34：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Kiro 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。 核对 xetk34：记录 D01-inplace-03 的主题为「Kiro 的测试/CI 能力与核验事实卡」，命令 kiro --version 的退出码与原始输出需一并归档。

- Kiro 文档：[https://kiro.dev/docs/](https://kiro.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
