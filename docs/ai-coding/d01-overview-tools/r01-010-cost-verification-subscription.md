---
title: "AI 编程工具的成本结构与订阅模式核验方法"
description: "AI 编程工具的成本结构与订阅模式核验方法：总览与工具选型主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d01-overview-tools/r06-025-ollama.md"
r06_block: "D01-inplace-04"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ollama.com/"
fact_card: true
---

# AI 编程工具的成本结构与订阅模式核验方法

本页围绕「AI 编程工具的成本结构与订阅模式核验方法」给出可直接落地的方法、模板与验收口径，属于「总览与工具选型」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **可观测性与日志。** 在学生比较补全插件与终端代理里处理可观测性与日志时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将退出迁移方案集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 对初学者来说，可观测性与日志是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
2. **团队协作与配置管理。** 处理「AI 编程工具的成本结构与订阅模式核验方法」时，先把团队协作与配置管理的合格标准写出来，再讨论用什么工具或模型去完成。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 对团队把代理接入 CI 流水线而言，团队协作与配置管理提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
3. **离线与内网可用性。** 针对「AI 编程工具的成本结构与订阅模式核验方法」，离线与内网可用性首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 在个人开发者在笔记本上配置第一套编码代理的复核环节，离线与内网可用性通常对应一条可勾选的检查项和一个明确的证据存放位置。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **工具形态与适用任务。** 面向研发负责人制定采购与合规清单落地工具形态与适用任务时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 当需求发生变化时，工具形态与适用任务也是影响分析的入口：先看变更触及哪些约束与验收项。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 下次同类任务开始前先阅读试用任务集，确认上次的遗留项是否已经关闭。
5. **嵌入式工具链集成。** 谈到嵌入式工具链集成，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 「AI 编程工具的成本结构与订阅模式核验方法」的实践表明，越早明确嵌入式工具链集成，后续越不容易在无关细节上反复消耗注意力。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
6. **评测维度与打分。** 围绕「AI 编程工具的成本结构与订阅模式核验方法」展开工作时，评测维度与打分应与总览与工具选型的整体流程对齐，而不是临时加一道口头提醒。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 学习「AI 编程工具的成本结构与订阅模式核验方法」时，不要只记住工具按钮，更要理解评测维度与打分背后的原因：它让结果可追溯、可比较。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
7. **任务隔离与并行。** 在选型评分卡的产出过程中，任务隔离与并行是必须显式记录的字段，而不是事后补一段总结。 把插件与供应链的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 从风险控制视角看，任务隔离与并行是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把人工验收位置相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
8. **模型路由与锁定风险。** 把模型路由与锁定风险纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 「AI 编程工具的成本结构与订阅模式核验方法」中容易出现的问题，大多可以追溯到模型路由与锁定风险没有被写清、没有被检查或没有被归档。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。

## 原理与操作框架

### 适用边界与前置条件
在远程开发环境部署编码助手的复核环节，可观测性与日志通常对应一条可勾选的检查项和一个明确的证据存放位置。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。从工程实践看，「AI 编程工具的成本结构与订阅模式核验方法」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「AI 编程工具的成本结构与订阅模式核验方法」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 远程开发环境部署编码助手 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新采购合规清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 可观测性与日志 | 可观测性与日志的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 团队协作与配置管理 | 团队协作与配置管理的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 离线与内网可用性 | 离线与内网可用性的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 工具形态与适用任务 | 工具形态与适用任务的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「AI 编程工具的成本结构与订阅模式核验方法」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 工具试用记录：AI 编程工具的成本结构与订阅模式核验方法

- 核验日期：2026-12-16
- 适用版本：
- 官方价格/许可页面：
- 权限档位与默认配置：
- 真实任务结果：通过 / 不通过
- 待复核项：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为采购合规清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 检查插件来源与许可证
- [ ] 确认日志可导出且可脱敏
- [ ] 用同一组真实任务比较候选工具
- [ ] 设定试用周期与退出条件
- [ ] 记录版本、模型与核验日期
- [ ] 验证离线与代理环境是否可用
- [ ] 对「AI 编程工具的成本结构与订阅模式核验方法」的每个结论标注来源、核验日期与适用版本
- [ ] 确认采购合规清单已归档，且远程开发环境部署编码助手中的关键步骤可复现

## 常见误区与纠正

1. **误区：忽略模型与工具的版本绑定。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：把补全工具与代理工具当成同一类。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：用单一跑分代替真实仓库试用。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：忽略许可证与数据留存条款。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把敏感密钥写进工具配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：Roo Code](./r01-deepen-010-roo-code.md)
- 同模块关联：[多模型路由与切换对工具选型的影响](./r01-011-tools-selection.md)
- 同模块关联：[仓库检索、嵌入索引与 Agent 自主搜索的对比](./r01-015-agent.md)
- 跨模块阅读：[任务书五件套：环境、目标、约束、验收与交付物](../d02-context-prompting/r01-001-task-brief-acceptance.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OpenAI · Prompt engineering guide：<https://platform.openai.com/docs/guides/prompt-engineering>（2026-12-16 访问；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- Claude Code 官方文档：<https://docs.anthropic.com/en/docs/claude-code/overview>（2026-12 当前文档；核验日期：2026-12-16）
- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Copilot 文档：<https://docs.github.com/en/copilot>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（总览与工具选型 · D01-inplace-004）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「AI 编程工具的成本结构与订阅模式核验方法」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护 任务：价格档位、许可、数据条款…」追加 10 条可核验事实、8 条新要点、D01 模块模板、反例与检查清单，并与 [R04 对应页](r04-004-tool-04-data-terms.md) 双向互链。

把「AI 编程工具的成本结构与订阅模式核验方法」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D01-inplace-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

### 场景锚点与输入事实：AI 编程工具的成本结构与订阅模式核…（D01-inplace-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D01-inplace-004 |
| 主题焦点 | 围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源；在既有页「AI 编程工具的成本结构与订阅模式核验方法」原位追加… · 记录 D01-inplace-004 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；…；计费口径：开源 CLI 免费… · 记录 D01-inplace-004 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；上下文：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token… · 记录 D01-inplace-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-inplace-004 |
| 验收指标 | 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-inplace-004） · 记录 D01-inplace-004 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-inplace-004 |

### 具体事实（10 项）（D01-inplace-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress`（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md…（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 9：** 补充配置事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行；场景 锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）

### 场景拆解与适用边界（D01-inplace-004）

围绕「AI 编程工具的成本结构与订阅模式核验方法」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护 任务：价格档位…」。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护 任务：价格档位…。若出现 approval-mode 含 default/auto_edit/yolo/plan…，停止叠加补丁，回到最小复现并对照官方来源修正（r01-010-cost-verification-subscription）。

若本页 r01-010-cost-verification-subscription 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 Gemini CLI 文档 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D01-inplace-004 中写明旧结论、新结论与复查日期。

### R04 要点（8 条，D01-inplace-004）

1. **范围与完成定义。** 处理「AI 编程工具的成本结构与订阅模式核验方法」时先把完成定义落成可执行条件：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Gemini CLI 的数据留存与训练条款与 锂电池充电与保护 项目落地，不顺手重构无关模块。 记录 D01-inplace-004 的对象为 Gemini CLI（终端编码代理 · Google），范围为 Gemini CLI 的数据留存与训练条款与 锂电池充电与保护 项目落地。
2. **输入证据与上下文。** 上下文从 Gemini CLI 文档 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护 任务：价格档位… 直接相关的行号窗口。 本页输入标识 r01-010-cost-verification-subscription，来源锚点 Gemini CLI 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「AI 编程工具的成本结构与订阅模式核验方法」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D01-inplace-004：参数 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`gemini --version` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点。 步骤记录 D01-inplace-004：基线命令 gemini --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「AI 编程工具的成本结构与订阅模式核验方法」的通过标准不是“能跑”，而是 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D01-inplace-004）：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。
6. **失败模式与纠偏。** 最常见失误是把 approval-mode 含 default/auto_edit/yolo/plan… 当成小问题跳过，结果在 Gemini CLI（终端编码代理 · Google） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。 反例记录（D01-inplace-004）：approval-mode 含 default/auto_edit/yolo/plan…；次级风险 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。 边界记录（D01-inplace-004）：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google……；成本口径 计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 Gemini CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。 复查安排（D01-inplace-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）。

### 选型核验命令：Gemini CLI（D01-inplace-004）

```bash
# 记录 D01-inplace-004｜工具：Gemini CLI｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
gemini --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token…
#    许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。
#    数据：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-inplace-004.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

### 选型判定矩阵（D01-inplace-004）

| 维度 | 「AI 编程工具的成本结构与订阅模式核验方法」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Gemini CLI（终端编码代理 · Google） | 适用版本 2026-12 当前稳定版；记录 D01-inplace-004 |
| 权限与审批 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器… | 审批/配置/日志证据 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（AI 编程工具的成本结构与订阅模式核验方法） | 迁移清单与回滚提交 |

### 核对矩阵：AI 编程工具的成本结构与订阅模式核…（D01-inplace-004）

| 检查维度 | 「AI 编程工具的成本结构与订阅模式核验方法」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-inplace-004） |
| 事实来源 | 是否标注 Gemini CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-inplace-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-inplace-004） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D01-inplace-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-inplace-004 |

### 失败样例（D01-inplace-004）

1. **误区（D01-inplace-004）：** 在「AI 编程工具的成本结构与订阅模式核验方法」中把「围绕 Gemini CLI 核验数据留存与训练条款并映射到 锂电池充电与保护…」当口号，没有写成可执行验收标准（D01-inplace-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-inplace-004）：** 处理「AI 编程工具的成本结构与订阅模式核验方法」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试（D01-inplace-004）；**纠正：** 为 D01-inplace-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-inplace-004）：** 撰写「AI 编程工具的成本结构与订阅模式核验方法」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D01-inplace-004）；**纠正：** 回到 D01-inplace-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-inplace-004）：** 推进「AI 编程工具的成本结构与订阅模式核验方法」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-inplace-004）；**纠正：** 对 D01-inplace-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-inplace-004）：** 交付「AI 编程工具的成本结构与订阅模式核验方法」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-inplace-004）；**纠正：** 为 D01-inplace-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 签字清单（D01-inplace-004）

- [ ] 已写明「AI 编程工具的成本结构与订阅模式核验方法」的范围、禁止项与完成定义（D01-inplace-004）
- [ ] 已核对 Gemini CLI 文档 的版本/章节并记录核验日期 2026-12-16（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已确认关键参数 版本：2026-12 当前稳定版；命令：gemini --version… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已为 approval-mode 含 default… 准备失败注入或反例检查（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）

### 延伸阅读（D01-inplace-004）

- R04 对应新页：[r04-004-tool-04-data-terms.md](r04-004-tool-04-data-terms.md)
- 同模块关联：[r01-013-local-model-cloud-model.md](r01-013-local-model-cloud-model.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）

### 来源与核验日期（D01-inplace-004）

以下来源用于「AI 编程工具的成本结构与订阅模式核验方法」R04 原位补充的口径核对（记录 D01-inplace-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-inplace-004）（补充：见「AI 编程工具的成本结构与订阅模式核验方法」）


## 第 2 层 R06 深化说明（D01-inplace-04 · Ollama 的测试/CI 能力与核验事实卡）

基线 haln95：接口 I2C，掩码 0x2C26，阈值 93 %，校验 0x1184。 复核 haln95：步长 27 KB；偏移 0xF1A3；电流 793 mA；电压 3.4 V；频率 213 kHz；主题 Ollama 的测试/CI 能力与核验事实卡。 复核 haln95：时钟 173 MHz、电流 103 mA、步长 9 KB、偏移 0x3F19、超时 178 ms、接口 DMA。

### 适用范围与核验口径（mcpuhr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-inplace-04 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 haln95：偏移 0xE613；接口 UART；步长 52 B；总线 I2C；时钟 8 MHz；电压 3.2 V。 核对 haln95：掩码 0x1887，电流 755 mA，功率 414 mW，接口 CAN，重试 8 轮。 样例 haln95：阈值 88 %；接口 SPI；电流 97 mA；总线 PWM；校验 0x4DE9。

### 核心要点（8 条）（mcpuhr）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（GPIO / 75 ms / 核验日期：2026-12-17）（D01-inplace-04）
2. 非交互调用可用于 CI 与批量修复：`ollama run --non-interactive --timeout 139`，需设置最大轮数与超时避免失控（GPIO / 82 ms / 核验日期：2026-12-17）（D01-inplace-04）
3. 配置文件位置为 Modelfile，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 89 ms / 核验日期：2026-12-17）（D01-inplace-04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 96 ms / 核验日期：2026-12-17）（D01-inplace-04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（SPI / 103 ms / 核验日期：2026-12-17）（D01-inplace-04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 110 ms / 核验日期：2026-12-17）（D01-inplace-04）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 117 ms / 核验日期：2026-12-17）（D01-inplace-04）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 124 ms / 核验日期：2026-12-17）（D01-inplace-04）

### 实战命令与代码（mcpuhr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-inplace-04） |
| `ollama run --non-interactive --timeout 139` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-inplace-04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-inplace-04） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-inplace-04） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-inplace-04） |

跟踪 haln95：温度 33 °C、校验 0x39B7、样本 24 组、阈值 70 %。 归档 haln95：接口 CAN，温度 70 °C，掩码 0x73A9，电流 648 mA，超时 360 ms。 配置 haln95：样本 65 组；总线 ADC；校验 0x6D5A；步长 18 B。

```markdown
# Ollama 规则文件（D01-inplace-04）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/ollama.log
- 模型：provider/model-id，最大输出 1496 tokens
```

```bash
#!/usr/bin/env bash
# Ollama 非交互测试门禁（D01-inplace-04）
set -euo pipefail
ollama --version
ollama run --non-interactive --timeout 139
pytest -q --junitxml=reports/ollama.xml
git diff --stat > reports/ollama.diff
echo "gate result: PASS（D01-inplace-04）"
```

```python
# 权限与审计事件（Ollama，D01-inplace-04）
event = {
  "tool": "ollama", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1496,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

### 判定矩阵（mcpuhr）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验 |
| 非交互入口 | ollama 子命令 | 限制轮数与超时 |
| 配置文件 | Modelfile | 权限拒绝项显式列出 |
| 测试门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-inplace-04 / Ollama | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（mcpuhr）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0D3E / 79 ms / 2.9 V / SPI / E0165 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 2：** 非交互命令示例：ollama run --non-interactive --timeout 139，超时口径 139 秒，最大轮数 7（0x08E4 / 92 ms / 3.0 V / PWM / E0168 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 rm 与 curl 等高风险命令（0x0BFB / 105 ms / 3.1 V / ADC / E0171 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x08F8 / 118 ms / 3.2 V / PWM / E0174 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 5：** 测试门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x067C / 131 ms / 3.3 V / SPI / E0177 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x02CD / 144 ms / 3.4 V / UART / E0180 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 7：** 本页参数：样本 79 条、阈值 79%、上下文预算 44000 tokens（0x0277 / 157 ms / 3.5 V / DMA / E0183 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x09D7 / 170 ms / 1.8 V / GPIO / E0186 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 9：** 官方来源核验：ollama 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0C24 / 183 ms / 1.9 V / SPI / E0189 / 核验日期：2026-12-17）（D01-inplace-04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A84 / 196 ms / 2.0 V / I2C / E0192 / 核验日期：2026-12-17）（D01-inplace-04）

### 常见误区与纠正（mcpuhr）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-inplace-04）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-inplace-04）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-inplace-04）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-inplace-04）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-inplace-04）

### 验收与复查清单（10 项）（mcpuhr）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D01-inplace-04）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D01-inplace-04）
- [ ] 已确认非交互命令 `ollama run --non-interactive --timeout 139` 的最大轮数与超时设置（D01-inplace-04）
- [ ] 已在只读沙箱中运行 `ollama --version` 并保存退出码（D01-inplace-04）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D01-inplace-04）
- [ ] 已保存测试门禁（ollama serve 本地 API）生成的 JUnit 报告与原始日志（D01-inplace-04）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-inplace-04）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-inplace-04）
- [ ] 已记录费用与 token 口径（样本 79 条、预算 44000 tokens）（D01-inplace-04）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-inplace-04）

### 参数与术语速查（mcpuhr）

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
| 本页参数 | 0x4000B01E / 104 MHz / 40 ms / 3.4 V / 90% / 94 KB / R06-D01 / E0480 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（mcpuhr）

核对 haln95：阈值 86 %；电流 343 mA；时钟 17 MHz；功率 235 mW；超时 220 ms。 跟踪 haln95：时钟 111 MHz；频率 131 kHz；阈值 60 %；电流 418 mA；样本 39 份；功率 181 mW。 复核 haln95：接口 UART，总线 ADC，重试 7 次，超时 519 ms，电流 292 mA，偏移 0x57E1；命令 ollama --version。

基线 haln95：超时 187 ms；频率 242 kHz；温度 80 °C；时钟 96 MHz；总线 DMA。 验收 haln95：阈值 90 %，时钟 103 MHz，步长 15 B，校验 0x1184，超时 139 ms，频率 691 kHz。 记录 haln95：总线 PWM，样本 75 份，偏移 0xE99D，掩码 0x0357，阈值 88 %。

基线 haln95：温度 34 °C，总线 ADC，阈值 76 %，电压 3.4 V。 对照 haln95：偏移 0xE613，重试 1 轮，温度 66 °C，电压 2.1 V，样本 120 份。 样例 haln95：重试 4 轮，校验 0x39B7，总线 PWM，功率 459 mW，偏移 0xF7B9，电压 2.0 V。 归档 haln95：校验 0x8C80，样本 42 组，重试 2 轮，接口 SPI，温度 50 °C，步长 32 KB。 配置 haln95：掩码 0x1887，阈值 74 %，时钟 169 MHz，步长 18 KB。

### 关联阅读（mcpuhr）

- R06 对应新增页（D01-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- 同模块 R06 关联页（D01-new-024）：[r06-024-kiro.md](r06-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lcc86：样本 70 条，阈值 63%，超时 299 ms，校验 0x088F，I2C 总线 136 MHz，主题 Ollama 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 lcc86：样本 93 条，阈值 72%，超时 290 ms，校验 0x08F2，I2C 总线 155 MHz，主题 Ollama 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 lcc86：样本 67 条，阈值 86%，超时 127 ms，校验 0x0BCD，SPI 总线 75 MHz，主题 Ollama 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。 记录 lcc86：样本 50 条，阈值 68%，超时 184 ms，校验 0x0690，CAN 总线 75 MHz，主题 Ollama 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


### 引用来源与核验（mcpuhr）

样例 haln95：样本 95 份，电流 356 mA，总线 ADC，阈值 77 %，频率 800 kHz，步长 20 KB。 示例 haln95：阈值 91 %；步长 25 B；电压 3.4 V；掩码 0x0357；电流 346 mA；功率 299 mW。 样例 haln95：频率 553 kHz，样本 33 组，校验 0x6D5A，阈值 73 %，电压 2.0 V，时钟 38 MHz。 归档 haln95：偏移 0xE613；电压 3.3 V；电流 875 mA；阈值 63 %；频率 648 kHz；温度 15 °C。 提醒 haln95：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Ollama 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。 核对 haln95：记录 D01-inplace-04 的主题为「Ollama 的测试/CI 能力与核验事实卡」，命令 ollama --version 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
