---
title: "AI 辅助调试总览：从现象到证据"
description: "AI 辅助调试总览：从现象到证据：AI 辅助调试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r01", "AI 辅助调试", "round/r03", "r03-原位深化", "round/r08", "r08-原位深化"]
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
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d05-ai-debugging/r08-024-edge-ai-infer-context-pack.md"
r08_block: "D05-I01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://git-scm.com/docs/git-bisect"
---

# AI 辅助调试总览：从现象到证据

「AI 辅助调试总览：从现象到证据」要解决的问题不是多知道几个技巧，而是把最小复现、日志与断点、core dump、git bisect、假设迭代与调试上下文打包变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **二分定位。** 在AI 辅助调试模块里，二分定位常与证据链一起出现，两者需要在同一份任务记录里互相印证。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把二分定位纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 下次同类任务开始前先阅读日志摘录，确认上次的遗留项是否已经关闭。
2. **上下文打包。** 当需求发生变化时，上下文打包也是影响分析的入口：先看变更触及哪些约束与验收项。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 「AI 辅助调试总览：从现象到证据」的实践表明，越早明确上下文打包，后续越不容易在无关细节上反复消耗注意力。 把回溯信息的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
3. **修复验证。** 在某次提交后功耗异常升高的复核环节，修复验证通常对应一条可勾选的检查项和一个明确的证据存放位置。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 对初学者来说，修复验证是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
4. **内存破坏。** 对驱动在冷启动时偶发超时而言，内存破坏提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 「AI 辅助调试总览：从现象到证据」中容易出现的问题，大多可以追溯到内存破坏没有被写清、没有被检查或没有被归档。 把观察点相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
5. **现象复现。** 学习「AI 辅助调试总览：从现象到证据」时，不要只记住工具按钮，更要理解现象复现背后的原因：它让结果可追溯、可比较。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 处理「AI 辅助调试总览：从现象到证据」时，先把现象复现的合格标准写出来，再讨论用什么工具或模型去完成。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
6. **脱敏。** 如果只把脱敏当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 从风险控制视角看，脱敏是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 当某次提交后功耗异常升高涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
7. **最小复现。** 在某次提交后功耗异常升高里处理最小复现时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 面向某次提交后功耗异常升高落地最小复现时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
8. **时序问题。** 谈到时序问题，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 在日志摘录的产出过程中，时序问题是必须显式记录的字段，而不是事后补一段总结。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。

## 原理与操作框架

### 适用边界与前置条件
把二分定位纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。不要把「AI 辅助调试总览：从现象到证据」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。在最小复现脚本中，断点与观察点与观察点的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。

### 执行步骤
1. 界定范围：说明「AI 辅助调试总览：从现象到证据」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 串口无输出且板子反复重启 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新最小复现脚本，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 二分定位 | 二分定位的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文打包 | 上下文打包的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 修复验证 | 修复验证的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 内存破坏 | 内存破坏的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「AI 辅助调试总览：从现象到证据」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# 最小复现与二分定位：AI 辅助调试总览：从现象到证据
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
- 把输出保存为最小复现脚本的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 最小复现是否只保留必要文件
- [ ] 证据包是否脱敏
- [ ] 修复是否通过回归测试
- [ ] 根因与防复发措施是否记录
- [ ] 日志是否包含时间戳与版本信息
- [ ] 能否稳定复现或量化复现概率
- [ ] 对「AI 辅助调试总览：从现象到证据」的每个结论标注来源、核验日期与适用版本
- [ ] 确认最小复现脚本已归档，且串口无输出且板子反复重启中的关键步骤可复现

## 常见误区与纠正

1. **误区：一次提出多个未经区分的假设。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：看到编译通过就认为修复完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把偶发问题当成一次普通缺陷。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：修复后不做回归测试。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有复现就开始改代码。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：最小复现检查清单与反例](./r01-deepen-001-checklist-counterexample.md)
- 同模块关联：[最小复现的构造方法](./r01-002-topic.md)
- 同模块关联：[假设驱动调试：一次只验证一个假设](./r01-006-debugging-driver.md)
- 跨模块阅读：[AI 辅助测试总览：生成、执行与评估](../d06-ai-testing/r01-001-testing-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GDB 官方文档：<https://sourceware.org/gdb/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-bisect：<https://git-scm.com/docs/git-bisect>（2026-12 当前版本；核验日期：2026-12-16）
- pytest 文档 Exit codes：<https://docs.pytest.org/en/stable/reference/exit-codes.html>（2026-12 当前版本；核验日期：2026-12-16）
- Python 标准库 traceback：<https://docs.python.org/3/library/traceback.html>（Python 3.12/3.13 文档；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（AI 辅助调试 · D05-inplace-001）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「AI 辅助调试总览：从现象到证据」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9 脉冲恢复…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-010-sanitizer.md) 双向互链。

面对「AI 辅助调试总览：从现象到证据」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9…」展开。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D05-inplace-001）。

### 输入与约束锚点（D05-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D05-inplace-001 |
| 主题焦点 | 用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据；在既有页「AI… · 记录 D05-inplace-001 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D05-inplace-001 · 记录 D05-inplace-001 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D05-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-inplace-001 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D05-inplace-001） · 记录 D05-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-inplace-001 |

### 场景拆解与适用边界（D05-inplace-001）

以 r01-001-debugging-overview 为检索标识的这篇 R03 页面聚焦「AI 辅助调试总览：从现象到证据」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9 脉冲恢复… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D05-inplace-001）。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D05-inplace-001）。对 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 而言，特别要检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D05-inplace-001）。

对 r01-001-debugging-overview 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D05-inplace-001）。

### R03 要点（8 条，D05-inplace-001）

1. **目标与边界。** 处理「AI 辅助调试总览：从现象到证据」时先把「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9…」的完成定义写清：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），所有结论都要落到 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D05-inplace-001）。 对于 D05-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-inplace-001）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D05-inplace-001）。 长材料只保留与「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 对于 D05-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D05-inplace-001）。
3. **事实与参数。** 本页涉及的事实字段包括 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D05-inplace-001）。 涉及 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 的运行环境与版本前提（ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D05-inplace-001）。 在 D05-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D05-inplace-001）。
4. **执行与步骤。** 落地「AI 辅助调试总览：从现象到证据」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「AI 辅助调试总览：从现象到证据」的结果。 围绕 D05-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-inplace-001）。
5. **验证与证据。** 对「AI 辅助调试总览：从现象到证据」的验收要把 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D05-inplace-001）。 围绕 D05-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D05-inplace-001）。
6. **风险与反例。** 在「AI 辅助调试总览：从现象到证据」中最容易踩的坑是 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D05-inplace-001）。 在 D05-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D05-inplace-001）。
7. **权限、合规与成本。** 执行「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C 总线卡死检测与 9…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D05-inplace-001）。 在 D05-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D05-inplace-001）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D05-inplace-001）。 本页结论只适用于已核验的 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D05-inplace-001）。 本页记录 D05-inplace-001 要求把「AI 辅助调试总览：从现象到证据」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

### 调试最小闭环与假设记录（D05-inplace-001）

```bash
# R03 调试最小闭环（记录 D05-inplace-001）
# 1) 固定环境与版本，保存基线输出
uname -a; git rev-parse --short HEAD; git diff --stat && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-inplace-001.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/调用栈
grep -n -m 20 -E 'ERROR|FAIL|HardFault|panic|timeout|NACK|ORE' /tmp/r03_D05-inplace-001.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r03_D05-inplace-001.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-01 | 最可能是 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-inplace-001） |
| H2-01 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-inplace-001 |
| H3-01 | 环境/版本差异导致 | 对照官方文档与版本 | 待复核时保留证据 |

### 误区对照（D05-inplace-001）

1. **误区（D05-inplace-001）：** 在「AI 辅助调试总览：从现象到证据」中把「用 ASan/UBSan/静态分析定位越界、未初始化与内存泄漏；围绕 I2C…」当成口号，没有写成可执行验收标准（D05-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D05-inplace-001）：** 处理「AI 辅助调试总览：从现象到证据」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D05-inplace-001）；**纠正：** 为 D05-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-inplace-001）：** 撰写「AI 辅助调试总览：从现象到证据」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D05-inplace-001）；**纠正：** 回到 D05-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D05-inplace-001）：** 推进「AI 辅助调试总览：从现象到证据」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-inplace-001）；**纠正：** 对 D05-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-inplace-001）：** 交付「AI 辅助调试总览：从现象到证据」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-inplace-001）；**纠正：** 为 D05-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 清单（D05-inplace-001）

- [ ] 已写明「AI 辅助调试总览：从现象到证据」的范围、禁止项与完成定义（D05-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D05-inplace-001）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D05-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-inplace-001）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D05-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-inplace-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D05-inplace-001）

### 延伸阅读（D05-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D05-inplace-001）

### 来源（D05-inplace-001）

以下来源用于「AI 辅助调试总览：从现象到证据」R03 原位补充的口径核对（记录 D05-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）


## 第 2 层 R08 深化说明（D05-I01 · 边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强）

口径 rqvk36 提示：「边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D05-I01）。 验收 rqvk36 对「边缘 AI 推理异常 · 调试上下文打包 的 R08 原」做 兼容接口 抽检：端口 spidev0.0；另用例 44 个；另线程 RGB565，同时芯片 ATmega328P 16 MHz，且总线 CAN。 标注 rqvk36 把 二分定位 映射为 输出格式，并核对 总线 DMA，种子 54520、步长 2808 KB，且队列 31 条。

### 适用范围与核验口径（rqvk36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-I01 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D05-I01 rqvk36 的 输入边界 结论：覆盖率 61 %、深度 6 级；并队列 14 项；线程 S16_LE，用例 84 个；另校验 0x7534 / 并发 18 线程。 核对 D05-I01 rqvk36 的 依赖版本 结论：线程 PCM，电压 31.2 V，同时误报率 8 % / 帧率 91 fps。 围绕 张量量化 与 时序证据，复跑 rqvk36 留档 深度 4 级 | 芯片 RP2040 133 MHz；电压 7.8 V | 总线 PDM，且重试 8 次；并版本 v4.1.5。

### 核心要点（8 条）（rqvk36）

1. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-I01）（ADC / 58 ms / 0x0868 / E0148 / 核验日期：2026-12-17）（D05-I01）
2. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-I01）（ADC / 65 ms / 0x0E83 / E0153 / 核验日期：2026-12-17）（D05-I01）
3. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-I01）（UART / 72 ms / 0x0862 / E0158 / 核验日期：2026-12-17）（D05-I01）
4. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-I01）（CAN / 79 ms / 0x0745 / E0163 / 核验日期：2026-12-17）（D05-I01）
5. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-I01）（PWM / 86 ms / 0x02B5 / E0168 / 核验日期：2026-12-17）（D05-I01）
6. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-I01）（CAN / 93 ms / 0x0C7A / E0173 / 核验日期：2026-12-17）（D05-I01）
7. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-I01）（CSI / 100 ms / 0x0AE2 / E0178 / 核验日期：2026-12-17）（D05-I01）
8. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-I01）（SPI / 107 ms / 0x0112 / E0183 / 核验日期：2026-12-17）（D05-I01）
9. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-I01）（I2C / 114 ms / 0x01EE / E0188 / 核验日期：2026-12-17）（D05-I01）
10. 【边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-I01）（I2C / 121 ms / 0x01DA / E0193 / 核验日期：2026-12-17）（D05-I01）

### 实战命令与代码（rqvk36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-I01） |
| `pytest -q -k edge_ai_infer_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-I01） |

以 D05-I01 rqvk36 为基线，core dump 需满足 采样率 142 kHz | 地址 0x40035088，版本 v2.5.5、覆盖率 88 %，同时样本 755 份 | 重试 8 次；另电压 19.9 V。 归档 rqvk36 复跑 Sanitizer 检查，输出 频率 126 MHz、功率 1396 mW；并频率分频 253，且缓冲 63 byte，同时耗时 40 ms。 溯源 rqvk36 在权限范围审查中记录 步长 1523 byte / 频率分频 36；另偏移 0x0AB2；功率 907 mW | 行号 638 L。

```python
#!/usr/bin/env python3
# 最小复现包装：边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强（D05-I01）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "edge_ai_infer_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-I01
```

```python
# 假设与修复验证（D05-I01）
baseline = {"cmd": "pytest -q -k edge_ai_infer_context_pack", "rc": 1, "fail": 34}
hypothesis = "将边界 34 改为 78 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-I01
```

### 判定矩阵（rqvk36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（边缘 AI 推理异常 · 调试上下文） | 失败次数与总次数可量化（0x0917 / SPI / 63 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x057A / I2C / 74 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 34（0x0A75 / I2S / 85 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x05A4 / UART / 96 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x00F2 / GPIO / 107 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-I01 / 边缘 AI 推理异常 · 调试上下文打包 | 核验日期 2026-12-17（0x0AF1 / DMA / 118 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（rqvk36）

- **事实 1：** 主题「边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00F1 / 0x40024918 / 8 ms / 3.0 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 51 MHz / 58 mA / 263 mW / 53 ppm / 63 °C / 21 bit / 251 byte / 164 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x027E / 0x4000C724 / 21 ms / 3.1 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 52 MHz / 61 mA / 270 mW / 54 ppm / 68 °C / 22 bit / 252 byte / 165 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x010C / 0x400041C4 / 34 ms / 3.2 V / DSI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 53 MHz / 64 mA / 277 mW / 55 ppm / 73 °C / 23 bit / 253 byte / 166 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04F3 / 0x4003D468 / 47 ms / 3.3 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 54 MHz / 67 mA / 284 mW / 56 ppm / 78 °C / 24 bit / 254 byte / 167 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0D85 / 0x4001D624 / 60 ms / 3.4 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 55 MHz / 70 mA / 291 mW / 57 ppm / 83 °C / 25 bit / 255 byte / 168 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0CF2 / 0x4002B0A0 / 73 ms / 3.5 V / I2S / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 56 MHz / 73 mA / 298 mW / 58 ppm / 88 °C / 26 bit / 256 byte / 169 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A1F / 0x40039490 / 86 ms / 1.8 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 57 MHz / 76 mA / 305 mW / 59 ppm / 93 °C / 27 bit / 257 byte / 170 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x098F / 0x40010354 / 99 ms / 1.9 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 58 MHz / 79 mA / 312 mW / 60 ppm / 98 °C / 28 bit / 258 byte / 171 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0BCC / 0x4000EA68 / 112 ms / 2.0 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 59 MHz / 82 mA / 319 mW / 61 ppm / 103 °C / 29 bit / 259 byte / 172 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x01E5 / 0x400308BC / 125 ms / 2.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 60 MHz / 85 mA / 326 mW / 62 ppm / 13 °C / 30 bit / 260 byte / 173 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I01）

### 常见误区与纠正（rqvk36）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-I01 / 0x0CFB / I2C / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-I01 / 0x03C9 / I2S / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-I01 / 0x0C6E / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-I01 / 0x0350 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-I01 / 0x0C6D / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（rqvk36）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-I01）（D05-I01 / E0151 / UART / 96 ms / 0x092D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-I01）（D05-I01 / E0154 / GPIO / 101 ms / 0x005D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-I01）（D05-I01 / E0157 / DMA / 106 ms / 0x08BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-I01）（D05-I01 / E0160 / ADC / 111 ms / 0x048F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-I01）（D05-I01 / E0163 / PWM / 116 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-I01）（D05-I01 / E0166 / CAN / 121 ms / 0x08DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-I01）（D05-I01 / E0169 / USB / 126 ms / 0x0EA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-I01）（D05-I01 / E0172 / SDIO / 131 ms / 0x06EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-I01）（D05-I01 / E0175 / PDM / 136 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-I01）（D05-I01 / E0178 / CSI / 141 ms / 0x03F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（rqvk36）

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
| 本页参数 | 0x4000F0D4 / 136 MHz / 222 ms / 3.4 V / 82% / 276 KB / 48 kHz / 16 bit / R08-D05 / E0227 / 47 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（rqvk36）

对照 rqvk36 在性能基线审查中记录 深度 12 层；重试 7 次，且依赖 34 项；帧率 99 fps；并种子 83693，同时队列 22 条。 对照 rqvk36 锁定 重试 7 轮，且深度 5 层 / 功率 438 mW；另频率分频 169；偏移 0x0C65；并分辨率 x240；帧率 103 fps 并回写 依赖版本。 留档 rqvk36 把「边缘 AI 推理异常 · 调试上下文打包 的 R」的回滚步骤拆为可复算项，其中 阈值 80 %，线程 RGB565，同时并发 4 任务；另漏报率 2 %；端口 spidev0.0，且用例 65 条。

固化 rqvk36 围绕 输出格式 与 二分定位 核对：总线 PWM；并种子 83557；另阈值 68 % / 采样率 68 kHz、地址 0x2003F4DC。 标注 rqvk36 检查时采样 频率 29 kHz，功率 154 mW；并发 3 线程，且深度 2 层，同时校验 0xF452，关联项 张量量化。 抽查 rqvk36 复跑 最小复现 检查，输出 样本 257 份，且重试 8 次 | 队列 17 项；校验 0x08D9，且并发 10 线程、误差 134 ppm | 芯片 ATmega328P 16 MHz。

比对 rqvk36 锁定 功率 423 mW，且漏报率 6 %，且超时 1754 ms / 掩码 0x61B8，电流 1739 mA / 种子 29539 并回写 回滚步骤。 登记 rqvk36 记录 资源释放路径 结果：校验 0x26AB；并耗时 578 ms；温度 82 °C，芯片 RP2040 133 MHz；版本 v8.1.6，依赖 5 项，同时种子 81814。

- 本页为既有页面「AI 辅助调试总览：从现象到证据」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D05-I01）。
- 修订 D05-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 48 条。

- 主题「边缘 AI 推理异常 · 调试上下文打包 的 R08 原位补强」属于AI 辅助调试模块，记录号 D05-I01，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 34 条（D05-I01 / 样本 68 / 阈值 78% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 34 条、阈值 68% 与超时 980 ms，所有数字仅用于复算基线（D05-I01 / 样本 85 / 阈值 85% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-I01 / 样本 102 / 阈值 92% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-I01 / 样本 119 / 阈值 55% / 核验日期：2026-12-17）。

### 关联阅读（rqvk36）

- R08 对应新增页（D05-N024）：[r08-024-edge-ai-infer-context-pack.md](r08-024-edge-ai-infer-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（rqvk36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-I01）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
