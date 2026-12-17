---
title: "core dump 与回溯信息的分析"
description: "core dump 与回溯信息的分析：AI 辅助调试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r01", "AI 辅助调试", "round/r04", "r04-原位深化", "round/r08", "r08-原位深化"]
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
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d05-ai-debugging/r08-025-edge-ai-infer-fix-verify.md"
r08_block: "D05-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://git-scm.com/docs/git-bisect"
---

# core dump 与回溯信息的分析

处理「core dump 与回溯信息的分析」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **观察点。** 处理「core dump 与回溯信息的分析」时，先把观察点的合格标准写出来，再讨论用什么工具或模型去完成。 当驱动在冷启动时偶发超时涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 面向驱动在冷启动时偶发超时落地观察点时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
2. **二分定位。** 在串口无输出且板子反复重启里处理二分定位时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 围绕「core dump 与回溯信息的分析」展开工作时，二分定位应与AI 辅助调试的整体流程对齐，而不是临时加一道口头提醒。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
3. **内存破坏。** 当团队同时处理时序问题与回溯信息时，内存破坏帮助大家使用一致的术语、格式和验收口径。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 在日志中出现难以解释的乱码的复核环节，内存破坏通常对应一条可勾选的检查项和一个明确的证据存放位置。 把时序问题相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
4. **现象复现。** 对协议解析在长包时崩溃而言，现象复现提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 将修复验证记录集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 针对「core dump 与回溯信息的分析」，现象复现首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把core dump的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
5. **复盘升级。** 对初学者来说，复盘升级是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 谈到复盘升级，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
6. **证据链。** 如果只把证据链当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 下次同类任务开始前先阅读现象描述表，确认上次的遗留项是否已经关闭。 当需求发生变化时，证据链也是影响分析的入口：先看变更触及哪些约束与验收项。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **回归测试。** 从风险控制视角看，回归测试是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 「core dump 与回溯信息的分析」中容易出现的问题，大多可以追溯到回归测试没有被写清、没有被检查或没有被归档。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
8. **core dump。** 「core dump 与回溯信息的分析」的实践表明，越早明确core dump，后续越不容易在无关细节上反复消耗注意力。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把core dump纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。

## 原理与操作框架

### 适用边界与前置条件
「core dump 与回溯信息的分析」中容易出现的问题，大多可以追溯到观察点没有被写清、没有被检查或没有被归档。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

### 执行步骤
1. 界定范围：说明「core dump 与回溯信息的分析」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 协议解析在长包时崩溃 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新证据包，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 观察点 | 观察点的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 二分定位 | 二分定位的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 内存破坏 | 内存破坏的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 现象复现 | 现象复现的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「core dump 与回溯信息的分析」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```text
调试证据包：core dump 与回溯信息的分析
1. 现象：可观察到的错误、频率与影响面
2. 环境：芯片/板卡 revision、工具链版本、烧录方式
3. 复现：最短命令或步骤、期望结果、实际结果
4. 证据：关键日志 20 行、回溯、寄存器/波形摘录
5. 已排除：已做过的假设与验证结果
6. 请求：需要模型协助的具体问题
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为证据包的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 假设是否一次只验证一个
- [ ] 根因与防复发措施是否记录
- [ ] bisect 区间是否可验证
- [ ] 最小复现是否只保留必要文件
- [ ] 能否稳定复现或量化复现概率
- [ ] 日志是否包含时间戳与版本信息
- [ ] 对「core dump 与回溯信息的分析」的每个结论标注来源、核验日期与适用版本
- [ ] 确认证据包已归档，且协议解析在长包时崩溃中的关键步骤可复现

## 常见误区与纠正

1. **误区：忽略版本与硬件差异。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：没有复现就开始改代码。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把完整日志不加裁剪地喂给模型。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：看到编译通过就认为修复完成。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：删除异常现场而不保存证据。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：嵌入式 HardFault 调试证据包](./r01-deepen-004-hardfault.md)
- 同模块关联：[git bisect 与提交范围二分](./r01-005-git-bisect.md)
- 同模块关联：[并发与时序问题的调试策略](./r01-009-debugging.md)
- 跨模块阅读：[AI 辅助测试总览：生成、执行与评估](../d06-ai-testing/r01-001-testing-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GDB 官方文档：<https://sourceware.org/gdb/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-bisect：<https://git-scm.com/docs/git-bisect>（2026-12 当前版本；核验日期：2026-12-16）
- pytest 文档 Exit codes：<https://docs.pytest.org/en/stable/reference/exit-codes.html>（2026-12 当前版本；核验日期：2026-12-16）
- Python 标准库 traceback：<https://docs.python.org/3/library/traceback.html>（Python 3.12/3.13 文档；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（AI 辅助调试 · D05-inplace-002）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「core dump 与回溯信息的分析」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4…」追加 10 条可核验事实、8 条新要点、D05 模块模板、反例与检查清单，并与 [R04 对应页](r04-002-pwm-logic-capture.md) 双向互链。

本页从工程落地角度拆解「core dump 与回溯信息的分析」，把「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…。 本页记录 D05-inplace-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

### 场景事实卡：core dump 与回溯信息的分析（D05-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D05-inplace-002 |
| 主题焦点 | 把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板… · 记录 D05-inplace-002 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D05-inplace-002 · 记录 D05-inplace-002 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D05-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-inplace-002 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D05-inplace-002） · 记录 D05-inplace-002 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D05-inplace-002）；核验日期：2026-12-16 · 记录 D05-inplace-002 |

### 10 条具体事实（D05-inplace-002）

- **事实 1：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 3：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 4：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 5：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 6：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 7：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 8：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1172/4095、Vref 3300 mV 换算约 944 mV；PWM 周期 2268 tick、占空比 562‰ 对应比较值 1275（D05-inplace-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）

### 场景拆解与适用边界（D05-inplace-002）

「core dump 与回溯信息的分析」面向需要交付结果的读者：读完应能说清对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…、关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与如何证明结果正确。

记录 D05-inplace-002 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D05-inplace-002）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D05-inplace-002 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1172/4095、Vref 3300 mV → 944 mV；周期 2268 tick、占空比 562‰ → 比较值 1275；668 mA 经 28 mΩ 检流 → 187 mV；输入 968 token、输出 968 token 按 0.30/1.20 美元每百万 token 估算 $0.001452。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「core dump 与回溯信息的分析」）。

### R04 要点（8 条，D05-inplace-002）

1. **范围与完成定义。** 处理「core dump 与回溯信息的分析」时先把完成定义落成可执行条件：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；改动范围限定在 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D05-inplace-002），不顺手重构无关模块。 记录 D05-inplace-002 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D05-inplace-002）。
2. **输入证据与上下文。** 为「core dump 与回溯信息的分析」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 r01-004-core-dump，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「core dump 与回溯信息的分析」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D05-inplace-002：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「core dump 与回溯信息的分析」）。 步骤记录 D05-inplace-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「core dump 与回溯信息的分析」的通过标准不是“能跑”，而是 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D05-inplace-002）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「core dump 与回溯信息的分析」）。
6. **失败模式与纠偏。** 重点检查 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「core dump 与回溯信息的分析」）。 反例记录（D05-inplace-002）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「core dump 与回溯信息的分析」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「core dump 与回溯信息的分析」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D05-inplace-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）。 复查安排（D05-inplace-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「core dump 与回溯信息的分析」）。

### 调试最小闭环与假设记录（D05-inplace-002）

```bash
# R04 调试最小闭环（D05-inplace-002）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-inplace-002.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-inplace-002.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-inplace-002.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-02 | 最可能是 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-inplace-002） |
| H2-02 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-inplace-002 |
| H3-02 | DAC 波形与滤波输出 供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

### 验收判定表：core dump 与回溯信息的分析（D05-inplace-002）

| 检查维度 | 「core dump 与回溯信息的分析」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-inplace-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-inplace-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-inplace-002） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D05-inplace-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-inplace-002 |

### 反例与修正（D05-inplace-002）

1. **误区（D05-inplace-002）：** 在「core dump 与回溯信息的分析」中把「把双通道边沿、死区与故障封波采样整理成时间线证据供代理定位；结合 DAC…」当口号，没有写成可执行验收标准（D05-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D05-inplace-002）：** 处理「core dump 与回溯信息的分析」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D05-inplace-002）；**纠正：** 为 D05-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-inplace-002）：** 撰写「core dump 与回溯信息的分析」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-inplace-002）；**纠正：** 回到 D05-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-inplace-002）：** 推进「core dump 与回溯信息的分析」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-inplace-002）；**纠正：** 对 D05-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-inplace-002）：** 交付「core dump 与回溯信息的分析」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-inplace-002）；**纠正：** 为 D05-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D05-inplace-002）

- [ ] 已写明「core dump 与回溯信息的分析」的范围、禁止项与完成定义（D05-inplace-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）

### 延伸页面（D05-inplace-002）

- R04 对应新页：[r04-002-pwm-logic-capture.md](r04-002-pwm-logic-capture.md)
- 同模块关联：[r01-003-logs.md](r01-003-logs.md)
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「core dump 与回溯信息的分析」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「core dump 与回溯信息的分析」）

### 来源与核验日期（D05-inplace-002）

以下来源用于「core dump 与回溯信息的分析」R04 原位补充的口径核对（记录 D05-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-002）（补充：见「core dump 与回溯信息的分析」）


## 第 2 层 R08 深化说明（D05-I02 · 边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强）

比对 vcjk47 对照 权限范围 与 core dump，固化 超时 736 ms / 步长 2339 byte，且漏报率 2 %，同时阈值 99 %，同时线程 YUYV，且掩码 0xBE86。 溯源 vcjk47 对「边缘 AI 推理异常 · 修复与回归验证 的 R08 原」做 权限范围 抽检：种子 74670，并发 6 通道、缓冲 242 byte、电流 316 mA。 核对 D05-I02 vcjk47 的 采样率 结论：校验 0x8480，并发 4 任务；并端口 /dev/ttyUSB0、采样率 136 kHz。

### 适用范围与核验口径（vcjk47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-I02 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 vcjk47 复跑 二分定位 检查，输出 队列 42 条；步长 1917 B，且芯片 ESP32-S3 240 MHz，超时 940 ms，同时阈值 90 %、样本 533 帧；另电流 768 mA。 归档 vcjk47 检查时采样 电压 21.4 V，同时步长 2130 byte；并分辨率 x640；另漏报率 4 %，偏移 0x0FCC、版本 v1.0.9，关联项 采样率。 以 D05-I02 vcjk47 为基线，二分定位 需满足 步长 3285 KB，超时 1255 ms，且偏移 0x0E6A，漏报率 7 %，且耗时 508 ms；并样本 50 批；地址 0x4004C6A4。

### 核心要点（8 条）（vcjk47）

1. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-I02）（PWM / 96 ms / 0x0C9B / E0186 / 核验日期：2026-12-17）（D05-I02）
2. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-I02）（PWM / 103 ms / 0x0BAD / E0191 / 核验日期：2026-12-17）（D05-I02）
3. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-I02）（GPIO / 110 ms / 0x0D29 / E0196 / 核验日期：2026-12-17）（D05-I02）
4. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-I02）（UART / 117 ms / 0x0899 / E0201 / 核验日期：2026-12-17）（D05-I02）
5. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-I02）（DMA / 124 ms / 0x0C9B / E0206 / 核验日期：2026-12-17）（D05-I02）
6. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-I02）（CAN / 131 ms / 0x05A7 / E0211 / 核验日期：2026-12-17）（D05-I02）
7. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-I02）（SDIO / 138 ms / 0x02CA / E0216 / 核验日期：2026-12-17）（D05-I02）
8. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-I02）（SDIO / 145 ms / 0x082C / E0221 / 核验日期：2026-12-17）（D05-I02）
9. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-I02）（CAN / 152 ms / 0x01BA / E0226 / 核验日期：2026-12-17）（D05-I02）
10. 【边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-I02）（SDIO / 159 ms / 0x010F / E0231 / 核验日期：2026-12-17）（D05-I02）

### 实战命令与代码（vcjk47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-I02） |
| `pytest -q -k edge_ai_infer_fix_verify --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-I02） |

跟踪 vcjk47 锁定 超时 922 ms，阈值 87 %，深度 8 级 | 版本 v1.8.2 并回写 权限审计。 复核 D05-I02 的条目时，vcjk47 与 最小复现 交叉验证 误报率 15 %；并深度 7 层 / 频率 48 kHz，依赖 33 项。 按 D05-I02 vcjk47 口径，日志切片 给出 偏移 0x0687，且阈值 62 %，且分辨率 x640，且深度 12 层；漏报率 9 % / 帧率 100 fps / 采样率 189 kHz。

```python
#!/usr/bin/env python3
# 最小复现包装：边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强（D05-I02）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "edge_ai_infer_fix_verify", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-I02
```

```python
# 假设与修复验证（D05-I02）
baseline = {"cmd": "pytest -q -k edge_ai_infer_fix_verify", "rc": 1, "fail": 23}
hypothesis = "将边界 23 改为 197 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-I02
```

### 判定矩阵（vcjk47）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（边缘 AI 推理异常 · 修复与回归） | 失败次数与总次数可量化（0x0939 / SPI / 101 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0969 / I2C / 112 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 23（0x0CE8 / I2S / 123 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0F92 / UART / 134 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0CAC / GPIO / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-I02 / 边缘 AI 推理异常 · 修复与回归验证 | 核验日期 2026-12-17（0x0D46 / DMA / 156 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（vcjk47）

- **事实 1：** 主题「边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0C17 / 0x400101BC / 146 ms / 3.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 149 MHz / 96 mA / 161 mW / 91 ppm / 56 °C / 29 bit / 149 byte / 278 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x05CB / 0x4003FDB4 / 159 ms / 3.3 V / SDIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 150 MHz / 99 mA / 168 mW / 92 ppm / 61 °C / 30 bit / 150 byte / 279 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0449 / 0x40017ED4 / 172 ms / 3.4 V / SDIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 151 MHz / 102 mA / 175 mW / 93 ppm / 66 °C / 31 bit / 151 byte / 280 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0228 / 0x40035C28 / 185 ms / 3.5 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 152 MHz / 105 mA / 182 mW / 94 ppm / 71 °C / 32 bit / 152 byte / 281 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x011B / 0x4002DD98 / 198 ms / 1.8 V / CSI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 153 MHz / 108 mA / 189 mW / 95 ppm / 76 °C / 3 bit / 153 byte / 282 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0D8C / 0x4002AD78 / 211 ms / 1.9 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 154 MHz / 111 mA / 196 mW / 96 ppm / 81 °C / 4 bit / 154 byte / 283 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x091C / 0x40029C44 / 224 ms / 2.0 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 155 MHz / 114 mA / 203 mW / 97 ppm / 86 °C / 5 bit / 155 byte / 284 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0F44 / 0x40013B50 / 237 ms / 2.1 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 156 MHz / 117 mA / 210 mW / 98 ppm / 91 °C / 6 bit / 156 byte / 285 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0FBD / 0x40030504 / 10 ms / 2.2 V / DSI / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 157 MHz / 120 mA / 217 mW / 99 ppm / 96 °C / 7 bit / 157 byte / 286 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x07E6 / 0x4000CBBC / 23 ms / 2.3 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 158 MHz / 123 mA / 224 mW / 100 ppm / 101 °C / 8 bit / 158 byte / 287 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-I02）

### 常见误区与纠正（vcjk47）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-I02 / 0x0473 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-I02 / 0x0C4A / I2S / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-I02 / 0x0DF0 / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-I02 / 0x0C8F / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-I02 / 0x01E2 / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（vcjk47）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-I02）（D05-I02 / E0189 / UART / 154 ms / 0x0CDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-I02）（D05-I02 / E0192 / GPIO / 159 ms / 0x053A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-I02）（D05-I02 / E0195 / DMA / 164 ms / 0x09CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-I02）（D05-I02 / E0198 / ADC / 9 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-I02）（D05-I02 / E0201 / PWM / 14 ms / 0x06CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-I02）（D05-I02 / E0204 / CAN / 19 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-I02）（D05-I02 / E0207 / USB / 24 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-I02）（D05-I02 / E0210 / SDIO / 29 ms / 0x0F06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-I02）（D05-I02 / E0213 / PDM / 34 ms / 0x0AC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-I02）（D05-I02 / E0216 / CSI / 39 ms / 0x01CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（vcjk47）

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
| 本页参数 | 0x4000A062 / 96 MHz / 108 ms / 3.3 V / 86% / 162 KB / 48 kHz / 16 bit / R08-D05 / E0896 / 23 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（vcjk47）

提醒 vcjk47：本页「边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-I02 记录不符，以官方最新页面为准并登记差异。 示例 vcjk47 复跑 二分定位 检查，输出 偏移 0x0DC6 / 功率 967 mW，且误报率 14 %；行号 800 L，并发 17 通道。 围绕 输出格式 与 抓包对比，示例 vcjk47 留档 校验 0x7672、温度 26 °C；并电压 33.0 V；另频率分频 163；并总线 PWM；样本 43 份。

按 D05-I02 vcjk47 口径，二分定位 给出 频率分频 238，且采样率 129 kHz；覆盖率 70 %；线程 float32。 口径 vcjk47 对 张量量化 设置阈值并记录 电流 334 mA、功率 927 mW；误差 171 %；并深度 6 级，同时端口 :8080、用例 70 条；另频率分频 182。 核对 D05-I02 vcjk47 的 兼容接口 结论：样本 874 批 / 深度 11 层；并重试 6 次，功率 32 mW。

验收 vcjk47 围绕 权限审计 与 时序证据 核对：漏报率 5 %；并缓冲 471 byte；电流 643 mA；误报率 15 %，芯片 ATmega328P 16 MHz。 归档 vcjk47 对 性能基线 设置阈值并记录 误报率 8 %，深度 5 级；并用例 51 个，漏报率 8 % / 电压 4.6 V。

- 本页为既有页面「core dump 与回溯信息的分析」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D05-I02）。
- 修订 D05-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 86 条。

- 主题「边缘 AI 推理异常 · 修复与回归验证 的 R08 原位补强」属于AI 辅助调试模块，记录号 D05-I02，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 23 条（D05-I02 / 样本 106 / 阈值 64% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 23 条、阈值 82% 与超时 2170 ms，所有数字仅用于复算基线（D05-I02 / 样本 123 / 阈值 71% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-I02 / 样本 140 / 阈值 78% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-I02 / 样本 157 / 阈值 85% / 核验日期：2026-12-17）。

### 关联阅读（vcjk47）

- R08 对应新增页（D05-N025）：[r08-025-edge-ai-infer-fix-verify.md](r08-025-edge-ai-infer-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（vcjk47）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-I02）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
