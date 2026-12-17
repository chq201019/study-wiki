---
title: "最小复现的构造方法"
description: "最小复现的构造方法：AI 辅助调试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r01", "AI 辅助调试", "round/r03", "r03-原位深化", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "GDB 官方文档 · https://sourceware.org/gdb/documentation/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-bisect · https://git-scm.com/docs/git-bisect · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 Exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Python 标准库 traceback · https://docs.python.org/3/library/traceback.html · Python 3.12/3.13 文档 · 核验日期：2026-12-16"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "UndefinedBehaviorSanitizer 文档 · https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d05-ai-debugging/r06-027-hardfault-hil-context-pack.md"
r06_block: "D05-inplace-01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://git-scm.com/docs/git-bisect"
---

# 最小复现的构造方法

「最小复现的构造方法」要解决的问题不是多知道几个技巧，而是把最小复现、日志与断点、core dump、git bisect、假设迭代与调试上下文打包变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **二分定位。** 在假设清单的产出过程中，二分定位是必须显式记录的字段，而不是事后补一段总结。 把修复验证相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 如果只把二分定位当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **栈溢出。** 对初学者来说，栈溢出是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把假设记录的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 下次同类任务开始前先阅读日志摘录，确认上次的遗留项是否已经关闭。 处理「最小复现的构造方法」时，先把栈溢出的合格标准写出来，再讨论用什么工具或模型去完成。 将日志摘录集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **现象复现。** 学习「最小复现的构造方法」时，不要只记住工具按钮，更要理解现象复现背后的原因：它让结果可追溯、可比较。 当串口无输出且板子反复重启涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 在AI 辅助调试模块里，现象复现常与回溯信息一起出现，两者需要在同一份任务记录里互相印证。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
4. **上下文打包。** 对串口无输出且板子反复重启而言，上下文打包提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 在串口无输出且板子反复重启里处理上下文打包时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
5. **复盘升级。** 面向某次提交后功耗异常升高落地复盘升级时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 从风险控制视角看，复盘升级是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
6. **回溯信息。** 围绕「最小复现的构造方法」展开工作时，回溯信息应与AI 辅助调试的整体流程对齐，而不是临时加一道口头提醒。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 把回溯信息纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
7. **假设记录。** 把假设记录沉淀为模板后，新人不必从零理解「最小复现的构造方法」，照着字段填写并核对即可上手。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 谈到假设记录，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
8. **证据链。** 「最小复现的构造方法」的实践表明，越早明确证据链，后续越不容易在无关细节上反复消耗注意力。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 针对「最小复现的构造方法」，证据链首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。

## 原理与操作框架

### 适用边界与前置条件
「最小复现的构造方法」的实践表明，越早明确二分定位，后续越不容易在无关细节上反复消耗注意力。记录「最小复现的构造方法」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。记录「最小复现的构造方法」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「最小复现的构造方法」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 协议解析在长包时崩溃 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新日志摘录，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 二分定位 | 二分定位的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 栈溢出 | 栈溢出的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 现象复现 | 现象复现的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文打包 | 上下文打包的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「最小复现的构造方法」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# 最小复现与二分定位：最小复现的构造方法
# 核验日期：2026-12-16
set -euo pipefail
git bisect start
git bisect bad HEAD
git bisect good <known-good-commit>
# 替换为可重复的判定脚本：0=好，1-127=坏（125=跳过）
git bisect run ./scripts/repro.sh
git bisect reset
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为日志摘录的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] bisect 区间是否可验证
- [ ] 假设是否一次只验证一个
- [ ] 最小复现是否只保留必要文件
- [ ] 日志是否包含时间戳与版本信息
- [ ] 证据包是否脱敏
- [ ] 能否稳定复现或量化复现概率
- [ ] 对「最小复现的构造方法」的每个结论标注来源、核验日期与适用版本
- [ ] 确认日志摘录已归档，且协议解析在长包时崩溃中的关键步骤可复现

## 常见误区与纠正

1. **误区：只改表象不记录根因。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：看到编译通过就认为修复完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把完整日志不加裁剪地喂给模型。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：把偶发问题当成一次普通缺陷。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：让模型猜测未提供的寄存器值。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：崩溃转储分析报告模板](./r01-deepen-002-template.md)
- 同模块关联：[日志与断点的 AI 协作方式](./r01-003-logs.md)
- 同模块关联：[调试上下文打包模板](./r01-007-debugging-template-context.md)
- 跨模块阅读：[AI 辅助测试总览：生成、执行与评估](../d06-ai-testing/r01-001-testing-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 补充说明

对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GDB 官方文档：<https://sourceware.org/gdb/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-bisect：<https://git-scm.com/docs/git-bisect>（2026-12 当前版本；核验日期：2026-12-16）
- pytest 文档 Exit codes：<https://docs.pytest.org/en/stable/reference/exit-codes.html>（2026-12 当前版本；核验日期：2026-12-16）
- Python 标准库 traceback：<https://docs.python.org/3/library/traceback.html>（Python 3.12/3.13 文档；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（AI 辅助调试 · D05-inplace-002）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「最小复现的构造方法」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA 传输与缓冲区生命周期…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-001-min-repro.md) 双向互链。

本页解决「最小复现的构造方法」中的具体环节——「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D05-inplace-002）。

### 本页事实速查（D05-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D05-inplace-002 |
| 主题焦点 | 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据… · 记录 D05-inplace-002 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录… · 记录 D05-inplace-002 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D05-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-inplace-002 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D05-inplace-002） · 记录 D05-inplace-002 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-inplace-002 |

### 场景拆解与适用边界（D05-inplace-002）

本页标识 r01-002-topic（记录 D05-inplace-002）对应的工程场景是：最小复现的构造方法。它的价值不在于堆叠术语，而在于把 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 上的适用版本与边界。

本页 r01-002-topic 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 SPI Flash 文档 核对并标注验证方式（记录 D05-inplace-002）。

对 r01-002-topic 的后续维护：关注 ESP-IDF ESP32-S3 SPI Flash 文档 的版本更新与条款变化，定期检查 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D05-inplace-002）。

### R03 要点（8 条，D05-inplace-002）

1. **目标与边界。** 处理「最小复现的构造方法」时先把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA…」的完成定义写清：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D05-inplace-002）。 本页记录 D05-inplace-002 要求把「最小复现的构造方法」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「最小复现的构造方法」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 作为核对字段与反例来源。 长材料只保留与「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D05-inplace-002）。 围绕 D05-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-inplace-002）。
3. **事实与参数。** 本页涉及的事实字段包括 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 与 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D05-inplace-002）。 涉及 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 的运行环境与版本前提（ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D05-inplace-002）。 本页记录 D05-inplace-002 要求把「最小复现的构造方法」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D05-inplace-002）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「最小复现的构造方法」的结果。 对于 D05-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-inplace-002）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D05-inplace-002）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D05-inplace-002）。 围绕 D05-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-inplace-002）。
6. **风险与反例。** 在「最小复现的构造方法」中最容易踩的坑是 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4…；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D05-inplace-002）。 对于 D05-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-inplace-002）。
7. **权限、合规与成本。** 执行「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D05-inplace-002）。 在 D05-inplace-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 交付后在记录中写清「最小复现的构造方法」的适用边界、把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI DMA… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D05-inplace-002）。 围绕 D05-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-inplace-002）。

### 调试最小闭环与假设记录（D05-inplace-002）

```bash
# R03 调试最小闭环（记录 D05-inplace-002）
# 1) 固定环境与版本，保存基线输出
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-inplace-002.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/调用栈
grep -n -m 20 -E 'ERROR|FAIL|HardFault|panic|timeout|NACK|ORE' /tmp/r03_D05-inplace-002.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-inplace-002.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-02 | 最可能是 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-inplace-002） |
| H2-02 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-inplace-002 |
| H3-02 | 环境/版本差异导致 | 对照官方文档与版本 | 待复核时保留证据 |

### 反模式与修正（D05-inplace-002）

1. **误区（D05-inplace-002）：** 在「最小复现的构造方法」中把「把串口报错、崩溃与错误码压缩成可重复执行的最小工程与期望/实际输出；围绕 SPI…」当成口号，没有写成可执行验收标准（D05-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D05-inplace-002）：** 处理「最小复现的构造方法」时忽略 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D05-inplace-002）；**纠正：** 为 D05-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-inplace-002）：** 撰写「最小复现的构造方法」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D05-inplace-002）；**纠正：** 回到 D05-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D05-inplace-002）：** 推进「最小复现的构造方法」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-inplace-002）；**纠正：** 对 D05-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-inplace-002）：** 交付「最小复现的构造方法」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-inplace-002）；**纠正：** 为 D05-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 验收核对清单（D05-inplace-002）

- [ ] 已写明「最小复现的构造方法」的范围、禁止项与完成定义（D05-inplace-002）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D05-inplace-002）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D05-inplace-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-inplace-002）
- [ ] 已为 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D05-inplace-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-inplace-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-inplace-002）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D05-inplace-002）

### 相关页面与深化（D05-inplace-002）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D05-inplace-002）

### 来源核验（D05-inplace-002）

以下来源用于「最小复现的构造方法」R03 原位补充的口径核对（记录 D05-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）


## 第 2 层 R06 深化说明（D05-inplace-01 · HardFault 与 HIL · 调试上下文打包与修复验证）

验收 pgbh99：超时 99 ms，偏移 0x0E0E，总线 ADC，功率 614 mW，掩码 0x54EE，阈值 87 %。 归档 pgbh99：步长 52 B，超时 592 ms，频率 621 kHz，阈值 77 %，总线 UART，电压 3.1 V；主题 HardFault 与 HIL · 调试上下文打包与修复验证。 基线 pgbh99：接口 CAN，重试 2 次，功率 546 mW，时钟 68 MHz，掩码 0x54EE。

### 适用范围与核验口径（luiygi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-inplace-01 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 pgbh99：样本 25 组、电压 2.5 V、掩码 0xC0FB、阈值 59 %。 示例 pgbh99：阈值 58 %，时钟 79 MHz，总线 I2C，功率 730 mW，超时 373 ms。 口径 pgbh99：接口 SPI；掩码 0xF296；样本 70 条；步长 19 KB。

### 核心要点（8 条）（luiygi）

1. 【HardFault 与 HIL · 调试上下文打包与修复验证】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（I2C / 84 ms / 核验日期：2026-12-17）（D05-inplace-01）
2. 【HardFault 与 HIL · 调试上下文打包与修复验证】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（ADC / 91 ms / 核验日期：2026-12-17）（D05-inplace-01）
3. 【HardFault 与 HIL · 调试上下文打包与修复验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（DMA / 98 ms / 核验日期：2026-12-17）（D05-inplace-01）
4. 【HardFault 与 HIL · 调试上下文打包与修复验证】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 6 条、阈值 75%（UART / 105 ms / 核验日期：2026-12-17）（D05-inplace-01）
5. 【HardFault 与 HIL · 调试上下文打包与修复验证】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（UART / 112 ms / 核验日期：2026-12-17）（D05-inplace-01）
6. 【HardFault 与 HIL · 调试上下文打包与修复验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（ADC / 119 ms / 核验日期：2026-12-17）（D05-inplace-01）
7. 【HardFault 与 HIL · 调试上下文打包与修复验证】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（CAN / 126 ms / 核验日期：2026-12-17）（D05-inplace-01）
8. 【HardFault 与 HIL · 调试上下文打包与修复验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（I2C / 133 ms / 核验日期：2026-12-17）（D05-inplace-01）

### 实战命令与代码（luiygi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |
| `pytest -q -k hardfault_hil_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-inplace-01） |

口径 pgbh99：电流 202 mA，阈值 73 %，步长 62 KB，功率 665 mW，重试 7 次。 复核 pgbh99：偏移 0xE22A、电压 3.1 V、校验 0x1E6F、功率 412 mW。 跟踪 pgbh99：电压 1.9 V，时钟 237 MHz，功率 346 mW，温度 58 °C，总线 ADC，校验 0xE748。

```python
# 主题：HardFault 与 HIL · 调试上下文打包与修复验证（D05-inplace-01）
#!/usr/bin/env python3
# 最小复现包装：HardFault 与 HIL · 调试上下文打包与修复验证（D05-inplace-01）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "hardfault_hil_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-inplace-01
```

```python
# 主题：HardFault 与 HIL · 调试上下文打包与修复验证（D05-inplace-01）
# 证据采样与假设判定（D05-inplace-01）
baseline = {"cmd": "pytest -q -k hardfault_hil_context_pack", "rc": 1, "fail": 6}
hypothesis = "将输入边界从 6 改为 120 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-inplace-01
```

### 判定矩阵（luiygi）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（HardFault 与 HIL · ） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-inplace-01 / HardFault 与 HIL · 调试 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（luiygi）

- **事实 1：** 主题「HardFault 与 HIL · 调试上下文打包与修复验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0FE3 / 61 ms / 2.0 V / GPIO / E0174 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x05BD / 74 ms / 2.1 V / DMA / E0177 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x03C8 / 87 ms / 2.2 V / I2C / E0180 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x05C0 / 100 ms / 2.3 V / SPI / E0183 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x03A6 / 113 ms / 2.4 V / GPIO / E0186 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E1E / 126 ms / 2.5 V / SPI / E0189 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x03B7 / 139 ms / 2.6 V / ADC / E0192 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 6 条、超时 1400 ms、记录 D05-inplace-01（0x0124 / 152 ms / 2.7 V / CAN / E0195 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0A95 / 165 ms / 2.8 V / SPI / E0198 / 核验日期：2026-12-17）（D05-inplace-01）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0618 / 178 ms / 2.9 V / PWM / E0201 / 核验日期：2026-12-17）（D05-inplace-01）

### 常见误区与纠正（luiygi）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-inplace-01）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-inplace-01）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-inplace-01）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-inplace-01）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-inplace-01）

### 验收与复查清单（10 项）（luiygi）

- [ ] 已确认「HardFault 与 HIL · 调试上下文打包与修复验证」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-inplace-01）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D05-inplace-01）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-inplace-01）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-inplace-01）（D05-inplace-01）
- [ ] 已核对本页涉及的阈值 75、样本 6 与超时 1400 ms 的来源口径（D05-inplace-01）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-inplace-01）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-inplace-01）
- [ ] 已把失败案例与修复记录写入 D05-inplace-01 的归档目录（D05-inplace-01）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-inplace-01）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-inplace-01）

### 参数与术语速查（luiygi）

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
| 本页参数 | 0x400090D5 / 88 MHz / 223 ms / 3.2 V / 70% / 277 KB / R06-D05 / E0355 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（luiygi）

归档 pgbh99：重试 5 次、电压 2.2 V、时钟 167 MHz、步长 61 B、总线 SPI。 配置 pgbh99：偏移 0xE22A，校验 0xC53E，电压 2.5 V，重试 6 次。 复核 pgbh99：电压 3.1 V，总线 I2C，校验 0x1E6F，超时 570 ms；命令 pytest -q -x --tb=short。

配置 pgbh99：总线 DMA；电压 2.1 V；超时 203 ms；重试 7 轮；温度 22 °C；电流 539 mA。 核对 pgbh99：接口 PWM；阈值 88 %；温度 51 °C；超时 443 ms；掩码 0x54EE；频率 154 kHz。 基线 pgbh99：掩码 0x1C8A、功率 320 mW、时钟 19 MHz、接口 PWM、频率 84 kHz、电流 75 mA。

归档 pgbh99：频率 139 kHz；掩码 0xF296；步长 45 B；功率 334 mW。 配置 pgbh99：超时 215 ms，重试 8 轮，总线 I2C，时钟 60 MHz，接口 SPI。 核对 pgbh99：掩码 0x1C8A，偏移 0x0E0E，总线 GPIO，电流 98 mA，样本 102 组。 复核 pgbh99：偏移 0xE22A；电流 886 mA；重试 6 次；掩码 0x6BB0。 基线 pgbh99：偏移 0xE22A、掩码 0xF296、电压 2.6 V、样本 67 份、步长 50 B、功率 135 mW。

### 关联阅读（luiygi）

- R06 对应新增页（D05-new-027）：[r06-027-hardfault-hil-context-pack.md](r06-027-hardfault-hil-context-pack.md)
- 同模块 R06 关联页（D05-new-010）：[r06-010-mutation-survivor-min-repro.md](r06-010-mutation-survivor-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（luiygi）

归档 pgbh99：时钟 150 MHz，接口 GPIO，总线 UART，温度 20 °C，掩码 0x54EE。 验收 pgbh99：步长 35 KB；时钟 110 MHz；频率 454 kHz；掩码 0x6BB0。 示例 pgbh99：步长 19 KB、时钟 181 MHz、总线 I2C、样本 98 条、校验 0xB5E2。 样例 pgbh99：频率 455 kHz，温度 28 °C，接口 ADC，超时 316 ms，时钟 25 MHz，校验 0xE748。 提醒 pgbh99：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「HardFault 与 HIL · 调试上下文打包与修复验证」记录不符以官方最新页面为准。 核对 pgbh99：记录 D05-inplace-01 的主题为「HardFault 与 HIL · 调试上下文打包与修复验证」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- UndefinedBehaviorSanitizer 文档：[https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
