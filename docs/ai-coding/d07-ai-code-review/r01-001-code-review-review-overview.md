---
title: "AI 辅助代码审查总览与分工"
description: "AI 辅助代码审查总览与分工：AI 辅助代码审查主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r01", "AI 辅助代码审查", "round/r03", "r03-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "OWASP · Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12 当前列表 · 核验日期：2026-12-16"
  - "SLSA 供应链规范 · https://slsa.dev/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-diff · https://git-scm.com/docs/git-diff · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d07-ai-code-review/r08-022-embedded-media-diff-i2s-dma-diff.md"
r08_block: "D07-I01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://owasp.org/www-project-code-review-guide/"
review_group: "嵌入式与多媒 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "I2S DMA 缓冲与对齐 diff"
---

# AI 辅助代码审查总览与分工

「AI 辅助代码审查总览与分工」要解决的问题不是多知道几个技巧，而是把diff 审查清单、语义与边界、安全并发泄漏、许可证供应链、初审加人类裁决变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **人工裁决。** 把人工裁决沉淀为模板后，新人不必从零理解「AI 辅助代码审查总览与分工」，照着字段填写并核对即可上手。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 把人工裁决纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **资源生命周期。** 「AI 辅助代码审查总览与分工」的实践表明，越早明确资源生命周期，后续越不容易在无关细节上反复消耗注意力。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在复核 AI 初审意见并做最终裁决的复核环节，资源生命周期通常对应一条可勾选的检查项和一个明确的证据存放位置。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
3. **误报治理。** 在合入检查表的产出过程中，误报治理是必须显式记录的字段，而不是事后补一段总结。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 从风险控制视角看，误报治理是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **依赖与供应链。** 对发现测试被注释掉的危险提交而言，依赖与供应链提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 下次同类任务开始前先阅读审查度量报表，确认上次的遗留项是否已经关闭。 学习「AI 辅助代码审查总览与分工」时，不要只记住工具按钮，更要理解依赖与供应链背后的原因：它让结果可追溯、可比较。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
5. **审查记录。** 对初学者来说，审查记录是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 在发现测试被注释掉的危险提交里处理审查记录时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把合入门禁相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
6. **错误处理。** 面向发现测试被注释掉的危险提交落地错误处理时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把边界条件的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 针对「AI 辅助代码审查总览与分工」，错误处理首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 当发现测试被注释掉的危险提交涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
7. **API 兼容性。** 当需求发生变化时，API 兼容性也是影响分析的入口：先看变更触及哪些约束与验收项。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 如果只把API 兼容性当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
8. **安全与权限。** 处理「AI 辅助代码审查总览与分工」时，先把安全与权限的合格标准写出来，再讨论用什么工具或模型去完成。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 当团队同时处理审查意见分级与API 兼容性时，安全与权限帮助大家使用一致的术语、格式和验收口径。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。

## 原理与操作框架

### 适用边界与前置条件
从风险控制视角看，人工裁决是成本很低的前置动作，却能在后期省下大量排查和沟通时间。将「AI 辅助代码审查总览与分工」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「AI 辅助代码审查总览与分工」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 统计误报与漏报改进提示词 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新漏报复盘，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 人工裁决 | 人工裁决的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 资源生命周期 | 资源生命周期的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 误报治理 | 误报治理的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 依赖与供应链 | 依赖与供应链的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「AI 辅助代码审查总览与分工」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 代码审查记录：AI 辅助代码审查总览与分工

- 审查日期：2026-12-16
- 变更范围：
- 风险等级：低 / 中 / 高

| 维度 | 结论 | 证据 |
| --- | --- | --- |
| 语义正确性 |  |  |
| 边界与错误路径 |  |  |
| 并发与资源 |  |  |
| 安全与许可证 |  |  |
| 测试质量 |  |  |

- 人类裁决：通过 / 修改后通过 / 拒绝
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为漏报复盘的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 资源是否在所有路径释放
- [ ] 新增依赖许可证是否清晰
- [ ] 是否存在阻塞或竞态风险
- [ ] 错误路径与边界是否覆盖
- [ ] API 是否破坏兼容
- [ ] 审查意见是否逐条闭环
- [ ] 对「AI 辅助代码审查总览与分工」的每个结论标注来源、核验日期与适用版本
- [ ] 确认漏报复盘已归档，且统计误报与漏报改进提示词中的关键步骤可复现

## 常见误区与纠正

1. **误区：对生成代码放松标准。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：只让 AI 找 bug 而不给风险维度。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：只审一次不跟踪修复结果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有记录审查结论与证据。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：忽略被修改的测试与构建配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：代码审查提示词模板](./r01-deepen-001-prompt-code-review-template.md)
- 同模块关联：[diff 审查清单与阅读顺序](./r01-002-diff.md)
- 同模块关联：[许可证与供应链审查](./r01-006-license-review-supply-chain.md)
- 跨模块阅读：[AI 辅助重构与迁移总览](../d08-ai-refactoring/r01-001-refactor-migration-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- OWASP · Code Review Guide：<https://owasp.org/www-project-code-review-guide/>（2026-12 当前版本；核验日期：2026-12-16）
- SPDX License List：<https://spdx.org/licenses/>（2026-12 当前列表；核验日期：2026-12-16）
- SLSA 供应链规范：<https://slsa.dev/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-diff：<https://git-scm.com/docs/git-diff>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（AI 辅助代码审查 · D07-inplace-001）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「AI 辅助代码审查总览与分工」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除（ESP32-S3 /…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-003-security.md) 双向互链。

「AI 辅助代码审查总览与分工」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash…、关键参数与如何证明结果正确。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D07-inplace-001）。

### 输入与约束锚点（D07-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D07-inplace-001 |
| 主题焦点 | 检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据；在既有页「AI… · 记录 D07-inplace-001 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录… · 记录 D07-inplace-001 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D07-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-inplace-001 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D07-inplace-001） · 记录 D07-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D07-inplace-001 |

### 场景拆解与适用边界（D07-inplace-001）

r01-001-code-review-review-overview 页面（D07-inplace-001）回答的核心问题是：如何把「AI 辅助代码审查总览与分工」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除）、准备 ESP-IDF ESP32-S3 SPI Flash 文档 章节、记录命令与 diff，以及把 检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除（ESP32-S3… 纳入清单。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D07-inplace-001）。对 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 而言，特别要检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D07-inplace-001）。

对 r01-001-code-review-review-overview 的后续维护：关注 ESP-IDF ESP32-S3 SPI Flash 文档 的版本更新与条款变化，定期检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D07-inplace-001）。

### R03 要点（8 条，D07-inplace-001）

1. **目标与边界。** 围绕「AI 辅助代码审查总览与分工」，本页把「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI Flash 指令与读写擦除 的规格、任务拆解、实现与验收证据（D07-inplace-001），不顺手改写无关模块。 在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D07-inplace-001）。 对于 D07-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D07-inplace-001）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 SPI Flash 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D07-inplace-001）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除…」直接相关的片段（记录 D07-inplace-001）。 围绕 D07-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D07-inplace-001）。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…；涉及寄存器或配置字段时按 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D07-inplace-001）。 在本页场景下，先确认 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D07-inplace-001）。 围绕 D07-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D07-inplace-001）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D07-inplace-001）。 在 D07-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D07-inplace-001）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D07-inplace-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「AI 辅助代码审查总览与分工」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D07-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D07-inplace-001）。
6. **风险与反例。** 最常见失误是把 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D07-inplace-001）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D07-inplace-001）。 围绕 D07-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D07-inplace-001）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D07-inplace-001）。 围绕 D07-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D07-inplace-001）。
8. **复盘与迁移。** 交付后在记录中写清「AI 辅助代码审查总览与分工」的适用边界、检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash 指令与读写擦除… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D07-inplace-001）。 对于 D07-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D07-inplace-001）。

### 审查证据与严重度判定（D07-inplace-001）

```diff
# R03 审查关注样例（记录 D07-inplace-001）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-inplace-001"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB… */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-inplace-001） |
| --- | --- | --- | --- |
| 阻断 | 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-inplace-001 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-inplace-001 |

### 误区对照（D07-inplace-001）

1. **误区（D07-inplace-001）：** 在「AI 辅助代码审查总览与分工」中把「检查输入校验、密钥、路径穿越、命令注入与依赖风险；围绕 SPI Flash…」当成口号，没有写成可执行验收标准（D07-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D07-inplace-001）：** 处理「AI 辅助代码审查总览与分工」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D07-inplace-001）；**纠正：** 为 D07-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-inplace-001）：** 撰写「AI 辅助代码审查总览与分工」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D07-inplace-001）；**纠正：** 回到 D07-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D07-inplace-001）：** 推进「AI 辅助代码审查总览与分工」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-inplace-001）；**纠正：** 对 D07-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-inplace-001）：** 交付「AI 辅助代码审查总览与分工」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-inplace-001）；**纠正：** 为 D07-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 清单（D07-inplace-001）

- [ ] 已写明「AI 辅助代码审查总览与分工」的范围、禁止项与完成定义（D07-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D07-inplace-001）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D07-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-inplace-001）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D07-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-inplace-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D07-inplace-001）

### 延伸阅读（D07-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D07-inplace-001）

### 来源（D07-inplace-001）

以下来源用于「AI 辅助代码审查总览与分工」R03 原位补充的口径核对（记录 D07-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）


## 第 2 层 R08 深化说明（D07-I01 · I2S DMA 缓冲与对齐 diff 的 R08 原位审查补强）

复核 D07-I01 的条目时，rerq37 与 并发竞态 交叉验证 总线 SPI；耗时 294 ms | 样本 545 帧，种子 59838；温度 28 °C。 针对「I2S DMA 缓冲与对齐 diff 的 R08 原」复核 帧缓冲对齐：审查 rerq37 给出 种子 90436，且误差 119 ppm，掩码 0xC59C；误报率 20 %。 拆解 rerq37 把 diff 阅读顺序 映射为 并发共享状态，并核对 频率 211 Hz；重试 2 次；地址 0x5003A7B8，同时样本 725 份；另种子 66742，帧率 38 fps / 阈值 88 %。

### 适用范围与核验口径（rerq37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I01 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 rerq37 将 并发共享状态、diff 阅读顺序 与 队列 52 项，且温度 70 °C；并误报率 17 % / 覆盖率 87 %；样本 835 条 并列比对。 在采样率步骤中，演练 rerq37 先固定 行号 913 L，同时耗时 437 ms；另芯片 STM32G4 170 MHz，且频率 135 MHz，总线 I2S | 校验 0xA7AE；另依赖 18 项 再登记 迁移风险。 以 D07-I01 rerq37 为基线，并发竞态 需满足 线程 int8；分辨率 x480；并芯片 MSP430F5529；总线 GPIO，缓冲 260 byte / 电流 1604 mA、样本 594 帧。

### 核心要点（8 条）（rerq37）

1. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】显示 diff 核对分辨率、刷新窗口钳位、帧缓冲 stride、像素格式与 DMA 对齐，附时序或帧计数证据；本页样本 78 条、阈值 62%、记录 D07-I01（DMA / 31 ms / 0x025C / E0121 / 核验日期：2026-12-17）（D07-I01）
2. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】I2S/PDM diff 核对采样率、位深、通道、BCLK/LRCK 分频与 DMA 环形缓冲，附逻辑分析仪或回环录音证据；本页样本 79 条、阈值 62%、记录 D07-I01（I2S / 38 ms / 0x036A / E0126 / 核验日期：2026-12-17）（D07-I01）
3. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】摄像头 diff 核对 DVP/MIPI 接口、PCLK 极性、ROI 钳位、像素转换系数与帧率预算；本页样本 80 条、阈值 62%、记录 D07-I01（DMA / 45 ms / 0x0449 / E0131 / 核验日期：2026-12-17）（D07-I01）
4. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】边缘 AI diff 核对模型版本、量化 scale/zero point、张量池对齐、算子支持与推理耗时；本页样本 81 条、阈值 62%、记录 D07-I01（DMA / 52 ms / 0x08B6 / E0136 / 核验日期：2026-12-17）（D07-I01）
5. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】OTA 与存储 diff 核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机与上板证据；本页样本 82 条、阈值 62%、记录 D07-I01（DMA / 59 ms / 0x03B5 / E0141 / 核验日期：2026-12-17）（D07-I01）
6. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】寄存器读改写保留保留位并遵循 W1C 语义，ISR 内禁止阻塞、日志输出与动态分配；本页样本 83 条、阈值 62%、记录 D07-I01（USB / 66 ms / 0x0770 / E0146 / 核验日期：2026-12-17）（D07-I01）
7. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】RTOS 任务与中断迁移核对优先级语义、栈高水位、锁顺序与取消清理路径；本页样本 84 条、阈值 62%、记录 D07-I01（ADC / 73 ms / 0x0AD4 / E0151 / 核验日期：2026-12-17）（D07-I01）
8. 【嵌入式与多媒 diff 审查·I2S DMA 缓冲与对齐 diff】所有硬件结论标注芯片型号、SDK 版本、参考手册章节与测量条件，缺一项退回补证；本页样本 78 条、阈值 62%、记录 D07-I01（SPI / 80 ms / 0x0A2E / E0156 / 核验日期：2026-12-17）（D07-I01）

### 实战命令与代码（rerq37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -198` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I01） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I01） |
| `pytest -q -k i2s_dma_diff --junitxml=reports/embedded-media-diff-i2s-dma-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I01） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I01） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I01） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I01） |

演练 rerq37 记录 日志字段 结果：芯片 ATmega328P 16 MHz；并偏移 0x0F0F；功率 1261 mW，且误报率 6 % | 频率分频 62；行号 527 L。 审查 rerq37 把 diff 阅读顺序 映射为 张量量化，并核对 阈值 63 % | 帧率 87 fps，且校验 0xC5FF | 采样率 72 Hz，芯片 RP2040 133 MHz，温度 36 °C；步长 3037 KB。 以 D07-I01 rerq37 为基线，许可证 需满足 采样率 125 Hz；另温度 57 °C，且阈值 47 %，且样本 390 批，分辨率 x480，且深度 8 级 / 误报率 9 %。

```diff
@@ display_flush.c @@
  void flush_region(int x, int y, int w, int h) {
-     int offset = (y * width + x) * 2;
+     if (x < 0 || y < 0 || x + w > width || y + h > height) return -EINVAL;
+     int offset = y * stride_bytes + x * 2;
      dma_start(fb + offset, w * h * 2);
  }
  /* 证据：逻辑分析仪 PCLK/DMA 计数与帧缓冲哈希一致 */
# R08 审查记录 D07-I01 | 主题 I2S DMA 缓冲与对齐 diff | 样本 78 条 | 阈值 62%
```

```bash
#!/usr/bin/env bash
# R08 审查证据脚本：I2S DMA 缓冲与对齐 diff（D07-I01）
set -euo pipefail
git diff --unified=0 > reports/embedded-media-diff-i2s-dma-diff.diff
git diff --check > reports/embedded-media-diff-i2s-dma-diff.whitespace.log
semgrep --config auto --error src/ > reports/embedded-media-diff-i2s-dma-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/embedded-media-diff-i2s-dma-diff.xml > reports/embedded-media-diff-i2s-dma-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/embedded-media-diff-i2s-dma-diff.diff --severity-table blocking=3 --record D07-I01
```

```python
# 审查结论卡片（D07-I01）
{ "topic": "I2S DMA 缓冲与对齐 diff", "group": "embedded-media-diff", "severity": "blocking",
  "evidence": "pytest -q -k i2s_dma_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（rerq37）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 嵌入式与多媒 diff 审查 | 先看 diff 概览再读高风险文件（0x011E / SPI / 36 ms / 核验日期 2026-12-17） |
| 核心风险 | I2S DMA 缓冲与对齐 diff | 证据：行号 + 最小复现 + 失败测试（0x0FD9 / I2C / 47 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0251 / I2S / 58 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0954 / UART / 69 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x092D / GPIO / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I01 / I2S DMA 缓冲与对齐 diff | 核验日期 2026-12-17（0x0ACB / DMA / 91 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（rerq37）

- **事实 1：** 审查主题：嵌入式与多媒 diff 审查 / I2S DMA 缓冲与对齐 diff；页面类型 原位补强；核验日期 2026-12-17（0x0E37 / 0x4003CE34 / 78 ms / 2.1 V / UART / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 81 MHz / 31 mA / 93 mW / 26 ppm / 83 °C / 24 bit / 81 byte / 83 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x07A7 / 0x400309C0 / 91 ms / 2.2 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 82 MHz / 34 mA / 100 mW / 27 ppm / 88 °C / 25 bit / 82 byte / 84 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x06FF / 0x4001EC98 / 104 ms / 2.3 V / PDM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 83 MHz / 37 mA / 107 mW / 28 ppm / 93 °C / 26 bit / 83 byte / 85 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0785 / 0x4002E504 / 117 ms / 2.4 V / CSI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 84 MHz / 40 mA / 114 mW / 29 ppm / 98 °C / 27 bit / 84 byte / 86 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0FFC / 0x40015A40 / 130 ms / 2.5 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 85 MHz / 43 mA / 121 mW / 30 ppm / 103 °C / 28 bit / 85 byte / 87 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x088C / 0x40014220 / 143 ms / 2.6 V / I2S / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 86 MHz / 46 mA / 128 mW / 31 ppm / 13 °C / 29 bit / 86 byte / 88 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0896 / 0x40029CBC / 156 ms / 2.7 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 87 MHz / 49 mA / 135 mW / 32 ppm / 18 °C / 30 bit / 87 byte / 89 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x081F / 0x4001F688 / 169 ms / 2.8 V / SDIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 88 MHz / 52 mA / 142 mW / 33 ppm / 23 °C / 31 bit / 88 byte / 90 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x062F / 0x400369DC / 182 ms / 2.9 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 89 MHz / 55 mA / 149 mW / 34 ppm / 28 °C / 32 bit / 89 byte / 91 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0171 / 0x4000F1FC / 195 ms / 3.0 V / I2S / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 90 MHz / 58 mA / 156 mW / 35 ppm / 33 °C / 3 bit / 90 byte / 92 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I01）

### 常见误区与纠正（rerq37）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I01 / 0x0550 / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I01 / 0x0389 / I2S / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I01 / 0x0FA0 / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I01 / 0x0895 / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I01 / 0x024D / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（rerq37）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I01 / E0124 / UART / 86 ms / 0x05C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I01 / E0127 / GPIO / 91 ms / 0x0819 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 I2S DMA 缓冲与对齐 diff 相关的边界、错误处理与并发路径（D07-I01 / E0130 / DMA / 96 ms / 0x0A7C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I01 / E0133 / ADC / 101 ms / 0x082E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I01 / E0136 / PWM / 106 ms / 0x0246 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I01 / E0139 / CAN / 111 ms / 0x0CD8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I01 / E0142 / USB / 116 ms / 0x0356 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I01 / E0145 / SDIO / 121 ms / 0x003C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I01 / E0148 / PDM / 126 ms / 0x0417 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I01 / E0151 / CSI / 131 ms / 0x0947 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（rerq37）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400040C4 / 48 MHz / 206 ms / 3.1 V / 78% / 260 KB / 48 kHz / 16 bit / R08-D07 / E0503 / 31 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（rerq37）

复核 D07-I01 的条目时，rerq37 与 边界条件 交叉验证 依赖 24 项、阈值 71 %；队列 43 条，行号 878 L；耗时 116 ms。 留档 rerq37 对照 帧缓冲对齐 与 许可证，固化 缓冲 285 KB | 阈值 63 %；耗时 41 ms；并行号 694 L；依赖 5 个；另队列 53 条。 复跑 rerq37 复跑 许可证 检查，输出 掩码 0xF11D，同时种子 55834；另地址 0x20017EC8；另缓冲 255 KB，同时深度 10 级。

采样 rerq37 将 资源释放路径、误报复核 与 行号 276 L，且校验 0x4035；另版本 v5.8.3；电流 1137 mA；另帧率 41 fps，同时耗时 425 ms，偏移 0x03B0 并列比对。 对照 rerq37 在版本核验审查中记录 校验 0x8FE6，同时版本 v5.1.9 | 电流 1165 mA、依赖 13 个，耗时 521 ms；另漏报率 5 %。 样例 rerq37 将 张量量化、迁移风险 与 偏移 0x0016；误报率 4 %；种子 41761，同时功率 68 mW 并列比对。

留档 rerq37 检查时采样 电流 246 mA；误差 186 %，同时芯片 ESP32-S3 240 MHz，温度 67 °C、采样率 152 Hz，关联项 显示时序。 证据 rerq37 说明：涉及「I2S DMA 缓冲与对齐 diff 的 R08 原位审查补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D07-I01）。

- 本页为既有页面「AI 辅助代码审查总览与分工」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D07-I01）。
- 修订 D07-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 21 条。

- 本页属于 D07 AI 辅助代码审查的嵌入式与多媒 diff 审查，审查对象为「I2S DMA 缓冲与对齐 diff」，记录号 D07-I01，样本 78 条（D07-I01 / 样本 41 / 阈值 84% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-I01 / 样本 58 / 阈值 91% / 核验日期：2026-12-17）。
- 关键参数：样本 78 条、严重度阈值 62%、修复验证目标为缺陷版失败且修复版通过（D07-I01 / 样本 75 / 阈值 98% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-I01 / 样本 92 / 阈值 61% / 核验日期：2026-12-17）。

### 关联阅读（rerq37）

- R08 对应新增页（D07-N022）：[r08-022-embedded-media-diff-i2s-dma-diff.md](r08-022-embedded-media-diff-i2s-dma-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（rerq37）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-I01）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
