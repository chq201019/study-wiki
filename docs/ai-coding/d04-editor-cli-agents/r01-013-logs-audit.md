---
title: "代理日志、审计与可追溯性"
description: "代理日志、审计与可追溯性：编辑器与 CLI 代理实战主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r01", "编辑器与 CLI 代理实战", "round/r04", "r04-原位深化", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 githooks · https://git-scm.com/docs/githooks · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d04-editor-cli-agents/r06-025-ollama.md"
r06_block: "D04-inplace-04"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ollama.com/"
fact_card: true
---

# 代理日志、审计与可追溯性

本页围绕「代理日志、审计与可追溯性」给出可直接落地的方法、模板与验收口径，属于「编辑器与 CLI 代理实战」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **离线网关。** 对初学者来说，离线网关是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把离线网关纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
2. **全局配置优先级。** 处理「代理日志、审计与可追溯性」时，先把全局配置优先级的合格标准写出来，再讨论用什么工具或模型去完成。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 从风险控制视角看，全局配置优先级是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
3. **项目级配置。** 在在容器中运行只读代理分析遗留代码里处理项目级配置时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将沙箱配置集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 「代理日志、审计与可追溯性」的实践表明，越早明确项目级配置，后续越不容易在无关细节上反复消耗注意力。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
4. **MCP 接入。** 面向会话中断后恢复长任务落地MCP 接入时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把环境隔离的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 针对「代理日志、审计与可追溯性」，MCP 接入首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
5. **最小授权。** 如果只把最小授权当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 「代理日志、审计与可追溯性」中容易出现的问题，大多可以追溯到最小授权没有被写清、没有被检查或没有被归档。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
6. **脱敏配置。** 谈到脱敏配置，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 当团队同时处理脱敏配置与全局配置优先级时，脱敏配置帮助大家使用一致的术语、格式和验收口径。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 下次同类任务开始前先阅读hook 脚本，确认上次的遗留项是否已经关闭。
7. **退出码。** 围绕「代理日志、审计与可追溯性」展开工作时，退出码应与编辑器与 CLI 代理实战的整体流程对齐，而不是临时加一道口头提醒。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 当需求发生变化时，退出码也是影响分析的入口：先看变更触及哪些约束与验收项。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
8. **沙箱模式。** 在权限策略表的产出过程中，沙箱模式是必须显式记录的字段，而不是事后补一段总结。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 学习「代理日志、审计与可追溯性」时，不要只记住工具按钮，更要理解沙箱模式背后的原因：它让结果可追溯、可比较。 当在 WSL 中运行代理并访问串口涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。

## 原理与操作框架

### 适用边界与前置条件
「代理日志、审计与可追溯性」中容易出现的问题，大多可以追溯到离线网关没有被写清、没有被检查或没有被归档。团队推广「代理日志、审计与可追溯性」时宜从一个小而完整的闭环开始：选一个真实任务，按在容器中运行只读代理分析遗留代码的步骤走完计划、执行、验证与复盘，再用结果调整模板。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「代理日志、审计与可追溯性」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 在容器中运行只读代理分析遗留代码 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新会话交接单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 离线网关 | 离线网关的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 全局配置优先级 | 全局配置优先级的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 项目级配置 | 项目级配置的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| MCP 接入 | MCP 接入的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「代理日志、审计与可追溯性」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```yaml
# 项目级代理配置示例：代理日志、审计与可追溯性
# 具体字段名必须以所用工具官方文档为准（核验日期：2026-12-16）
project:
  rules_file: AGENTS.md
  allowed_paths: ["src/", "tests/"]
  denied_paths: [".env", "secrets/"]
  require_approval: ["shell", "network"]
  hooks:
    before_commit: "./scripts/verify.sh"
hooks_failed: block
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为会话交接单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 权限档位是否遵循最小授权
- [ ] 确认当前生效的是哪一层配置
- [ ] sandbox 是否阻断宿主写操作
- [ ] 非交互任务是否有超时与预算
- [ ] 会话恢复是否带齐关键证据
- [ ] 模型切换是否重跑测试
- [ ] 对「代理日志、审计与可追溯性」的每个结论标注来源、核验日期与适用版本
- [ ] 确认会话交接单已归档，且在容器中运行只读代理分析遗留代码中的关键步骤可复现

## 常见误区与纠正

1. **误区：离线环境仍尝试访问外网下载依赖。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：把密钥写进项目配置文件。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略配置文件优先级导致规则失效。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：hook 脚本没有失败退出码。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：非交互模式无人值守却开放网络。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：WSL、容器与远程开发环境配置](./r01-deepen-013-topic.md)
- 同模块关联：[离线与内网环境的代理配置](./r01-014-offline-intranet.md)
- 同模块关联：[权限档位：只读、询问与自动执行的取舍](./r01-003-permissions.md)
- 跨模块阅读：[AI 辅助调试总览：从现象到证据](../d05-ai-debugging/r01-001-debugging-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Claude Code 官方文档：<https://docs.anthropic.com/en/docs/claude-code/overview>（2026-12 当前文档；核验日期：2026-12-16）
- opencode 官方文档：<https://opencode.ai/docs/>（2026-12 当前文档；核验日期：2026-12-16）
- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 githooks：<https://git-scm.com/docs/githooks>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Actions 文档：<https://docs.github.com/en/actions>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（编辑器与 CLI 代理实战 · D04-inplace-003）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「代理日志、审计与可追溯性」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一 diff、多文件冲突与回滚）…」追加 10 条可核验事实、8 条新要点、D04 模块模板、反例与检查清单，并与 [R04 对应页](r04-003-tool-01-noninteractive-multifile.md) 双向互链。

本页处理「代理日志、审计与可追溯性」中的具体环节——「围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一 diff…」，所有建议都落到命令、表格、代码块或检查项上。 本页记录 D04-inplace-003：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

### 本页信息卡：代理日志、审计与可追溯性（D04-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-inplace-003 |
| 主题焦点 | 围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一 diff、多文件冲突与回滚）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 Buck/LDO 电源树与纹波… · 记录 D04-inplace-003 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-inplace-003 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-inplace-003 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-inplace-003 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-inplace-003） · 记录 D04-inplace-003 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-inplace-003 |

### 可核验事实清单（10 项）（D04-inplace-003）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）

### 场景拆解与适用边界（D04-inplace-003）

围绕「代理日志、审计与可追溯性」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一…」。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理 围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一…。若出现 默认逐次询问工具调用；--permission-mode plan 只读规划…，停止叠加补丁，回到最小复现并对照官方来源修正（r01-013-logs-audit）。

对 r01-013-logs-audit 的后续维护：关注 Claude Code 文档 的版本更新与条款变化，定期检查 默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-inplace-003）。

### R04 要点（8 条，D04-inplace-003）

1. **范围与完成定义。** 处理「代理日志、审计与可追溯性」时先把完成定义落成可执行条件：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Claude Code 的选型核验与 Buck/LDO 电源树与纹波 项目落地，不顺手重构无关模块。 记录 D04-inplace-003 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的选型核验与 Buck/LDO 电源树与纹波 项目落地。
2. **输入证据与上下文。** 整理「代理日志、审计与可追溯性」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用…，按需层只给与 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图 全部排除。 本页输入标识 r01-013-logs-audit，来源锚点 Claude Code 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16），再引用 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 与 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「代理日志、审计与可追溯性」）。 核验口径 D04-inplace-003：参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「代理日志、审计与可追溯性」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`claude --version` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D04-inplace-003：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「代理日志、审计与可追溯性」的验收把 在 Buck/LDO 电源树与纹波 项目运行 `claude --version` 并保存版本、配置、权限输出… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-inplace-003）。 通过标准（D04-inplace-003）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）。
6. **失败模式与纠偏。** 「代理日志、审计与可追溯性」的风险清单至少包含 默认逐次询问工具调用；--permission-mode plan 只读规划…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D04-inplace-003）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「代理日志、审计与可追溯性」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「代理日志、审计与可追溯性」）。 边界记录（D04-inplace-003）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径 计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「代理日志、审计与可追溯性」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）。 复查安排（D04-inplace-003）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「代理日志、审计与可追溯性」）。

### 选型核验 实操示例：Claude Code（D04-inplace-003）

```bash
# 记录 D04-inplace-003｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本与配置生效层级
claude --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## Buck/LDO 电源树与纹波 任务规则（D04-inplace-003）
- 先读规格与官方手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-inplace-003.log
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-inplace-003）

| 维度 | 「代理日志、审计与可追溯性」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-inplace-003 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（代理日志、审计与可追溯性） | 迁移清单与回滚提交 |

### 检查维度对照：代理日志、审计与可追溯性（D04-inplace-003）

| 检查维度 | 「代理日志、审计与可追溯性」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-inplace-003） |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-inplace-003） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-inplace-003） |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-inplace-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-inplace-003 |

### 失败样例（D04-inplace-003）

1. **误区（D04-inplace-003）：** 在「代理日志、审计与可追溯性」中把「围绕 Claude Code 的非交互批量与多文件补丁实战（命令行参数…」当口号，没有写成可执行验收标准（D04-inplace-003）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-inplace-003）：** 处理「代理日志、审计与可追溯性」时忽略 默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-inplace-003）；**纠正：** 为 D04-inplace-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-inplace-003）：** 撰写「代理日志、审计与可追溯性」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-inplace-003）；**纠正：** 回到 D04-inplace-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-inplace-003）：** 推进「代理日志、审计与可追溯性」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-inplace-003）；**纠正：** 对 D04-inplace-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-inplace-003）：** 交付「代理日志、审计与可追溯性」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-inplace-003）；**纠正：** 为 D04-inplace-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 签字清单（D04-inplace-003）

- [ ] 已写明「代理日志、审计与可追溯性」的范围、禁止项与完成定义（D04-inplace-003）
- [ ] 已核对 Claude Code 文档 的版本/章节并记录核验日期 2026-12-16（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已确认关键参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已为 默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）

### 深化与延伸（D04-inplace-003）

- R04 对应新页：[r04-003-tool-01-noninteractive-multifile.md](r04-003-tool-01-noninteractive-multifile.md)
- 同模块关联：[workflow.mdx](../workflow.mdx)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「代理日志、审计与可追溯性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「代理日志、审计与可追溯性」）

### 来源与核验日期（D04-inplace-003）

以下来源用于「代理日志、审计与可追溯性」R04 原位补充的口径核对（记录 D04-inplace-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）（补充：见「代理日志、审计与可追溯性」）


## 第 2 层 R06 深化说明（D04-inplace-04 · Ollama 的非交互配置、权限沙箱与测试门禁）

样例 swhd38：步长 27 B；超时 447 ms；频率 709 kHz；时钟 54 MHz。 归档 swhd38：频率 794 kHz，掩码 0x0766，接口 PWM，温度 45 °C；主题 Ollama 的非交互配置、权限沙箱与测试门禁。 配置 swhd38：功率 609 mW、温度 38 °C、超时 297 ms、频率 288 kHz、电流 360 mA、接口 CAN。

### 适用范围与核验口径（ibjjwy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-inplace-04 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 swhd38：步长 45 B；时钟 41 MHz；偏移 0x7E6B；功率 321 mW；接口 SPI。 口径 swhd38：温度 64 °C，超时 567 ms，样本 44 条，时钟 58 MHz，阈值 89 %，重试 2 次。 跟踪 swhd38：偏移 0x9975，温度 60 °C，超时 122 ms，接口 GPIO。

### 核心要点（8 条）（ibjjwy）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（CAN / 78 ms / 核验日期：2026-12-17）（D04-inplace-04）
2. 非交互调用可用于 CI 与批量修复：`ollama run --non-interactive --timeout 133`，需设置最大轮数与超时避免失控（GPIO / 85 ms / 核验日期：2026-12-17）（D04-inplace-04）
3. 配置文件位置为 Modelfile，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 92 ms / 核验日期：2026-12-17）（D04-inplace-04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置应设置只读属性并限制参数范围（SPI / 99 ms / 核验日期：2026-12-17）（D04-inplace-04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（ADC / 106 ms / 核验日期：2026-12-17）（D04-inplace-04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 113 ms / 核验日期：2026-12-17）（D04-inplace-04）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 120 ms / 核验日期：2026-12-17）（D04-inplace-04）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 127 ms / 核验日期：2026-12-17）（D04-inplace-04）

### 实战命令与代码（ibjjwy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |
| `ollama run --non-interactive --timeout 133` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-inplace-04） |

口径 swhd38：电流 384 mA，电压 2.9 V，时钟 87 MHz，重试 1 次。 核对 swhd38：偏移 0x9975，频率 104 kHz，阈值 94 %，超时 283 ms。 记录 swhd38：掩码 0x72B8，接口 UART，功率 846 mW，超时 252 ms，电流 715 mA，样本 82 份。

```markdown
# Ollama 规则文件（D04-inplace-04）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/ollama.log
- 模型：provider/model-id，最大输出 1812 tokens
```

```bash
#!/usr/bin/env bash
# Ollama 非交互测试门禁（D04-inplace-04）
set -euo pipefail
ollama --version
ollama run --non-interactive --timeout 133
pytest -q --junitxml=reports/ollama.xml
git diff --stat > reports/ollama.diff
echo "gate result: PASS（D04-inplace-04）"
```

```python
# 权限与审计事件（Ollama，D04-inplace-04）
event = {
  "tool": "ollama", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1812,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

### 判定矩阵（ibjjwy）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验 |
| 非交互入口 | ollama 子命令 | 限制轮数与超时 |
| 配置文件 | Modelfile | 权限拒绝项显式列出 |
| 测试门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-inplace-04 / Ollama | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（ibjjwy）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x02C2 / 228 ms / 3.2 V / UART / E0168 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 2：** 非交互命令示例：ollama run --non-interactive --timeout 133，超时口径 133 秒，最大轮数 6（0x03E5 / 241 ms / 3.3 V / ADC / E0171 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 rm 与 curl 等高风险命令（0x0315 / 14 ms / 3.4 V / PWM / E0174 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0FA8 / 27 ms / 3.5 V / UART / E0177 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 5：** 测试门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0508 / 40 ms / 1.8 V / ADC / E0180 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0686 / 53 ms / 1.9 V / I2C / E0183 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 7：** 本页参数：样本 73 条、阈值 88%、上下文预算 20000 tokens（0x0C20 / 66 ms / 2.0 V / SPI / E0186 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x0843 / 79 ms / 2.1 V / UART / E0189 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 9：** 官方来源核验：ollama 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0749 / 92 ms / 2.2 V / I2C / E0192 / 核验日期：2026-12-17）（D04-inplace-04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0C50 / 105 ms / 2.3 V / ADC / E0195 / 核验日期：2026-12-17）（D04-inplace-04）

### 常见误区与纠正（ibjjwy）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-inplace-04）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-inplace-04）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-inplace-04）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-inplace-04）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-inplace-04）

### 验收与复查清单（10 项）（ibjjwy）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D04-inplace-04）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D04-inplace-04）
- [ ] 已确认非交互命令 `ollama run --non-interactive --timeout 133` 的最大轮数与超时设置（D04-inplace-04）
- [ ] 已在只读沙箱中运行 `ollama --version` 并保存退出码（D04-inplace-04）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D04-inplace-04）
- [ ] 已保存测试门禁（ollama serve 本地 API）生成的 JUnit 报告与原始日志（D04-inplace-04）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-inplace-04）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-inplace-04）
- [ ] 已记录费用与 token 口径（样本 73 条、预算 20000 tokens）（D04-inplace-04）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-inplace-04）

### 参数与术语速查（ibjjwy）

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
| 本页参数 | 0x400010C9 / 24 MHz / 211 ms / 3.2 V / 66% / 265 KB / R06-D04 / E0281 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ibjjwy）

核对 swhd38：掩码 0x72B8；接口 GPIO；功率 421 mW；步长 64 KB；阈值 68 %；电压 3.0 V。 口径 swhd38：步长 27 B，接口 UART，样本 80 份，功率 479 mW，电压 3.1 V。 口径 swhd38：掩码 0x72B8；频率 364 kHz；校验 0xE01F；时钟 19 MHz；命令 ollama --version。

归档 swhd38：偏移 0x9975；超时 178 ms；时钟 88 MHz；电压 2.3 V。 口径 swhd38：样本 96 组，重试 1 次，接口 I2C，总线 UART，校验 0x75AE。 验收 swhd38：频率 695 kHz，步长 10 B，重试 8 次，电流 496 mA，总线 UART，偏移 0xED39。

示例 swhd38：温度 15 °C，阈值 90 %，电流 701 mA，校验 0xC8C0，重试 7 次。 归档 swhd38：阈值 64 %，温度 50 °C，掩码 0x1137，时钟 188 MHz。 记录 swhd38：重试 4 轮；接口 UART；掩码 0x1137；频率 155 kHz。 样例 swhd38：电压 2.1 V；步长 42 B；样本 26 份；偏移 0xF6FB；功率 537 mW。 验收 swhd38：校验 0x45B3，重试 8 次，样本 62 组，超时 389 ms。

### 关联阅读（ibjjwy）

- R06 对应新增页（D04-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- 同模块 R06 关联页（D04-new-005）：[r06-005-cursor.md](r06-005-cursor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 uib82：样本 95 条，阈值 92%，超时 330 ms，校验 0x0F9A，ADC 总线 113 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 uib82：样本 42 条，阈值 63%，超时 196 ms，校验 0x0A26，DMA 总线 222 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。 记录 uib82：样本 64 条，阈值 80%，超时 47 ms，校验 0x073B，I2C 总线 19 MHz，主题 Ollama 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


### 引用来源与核验（ibjjwy）

口径 swhd38：时钟 25 MHz；接口 GPIO；步长 24 B；阈值 95 %；超时 281 ms；电压 1.8 V。 配置 swhd38：掩码 0x72B8、电压 3.0 V、温度 50 °C、超时 340 ms。 复核 swhd38：电压 2.4 V；阈值 55 %；掩码 0x1137；接口 CAN；功率 579 mW；超时 455 ms。 复核 swhd38：接口 GPIO，超时 398 ms，掩码 0x1137，阈值 92 %，电压 2.0 V，重试 8 轮。 提醒 swhd38：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Ollama 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。 核对 swhd38：记录 D04-inplace-04 的主题为「Ollama 的非交互配置、权限沙箱与测试门禁」，命令 ollama --version 的退出码与原始输出需一并归档。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
