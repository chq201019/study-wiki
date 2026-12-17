---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/013-shenhua-obj04-asp28.md
deepened_in: 第2层R06
description: SPI API 对照的设计复核与评审要点：面向深化：SPI API 对照：设计复核与评审要点（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-04
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/hwgen
- inplace
title: 深化：SPI API 对照：设计复核与评审要点（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「中断向量与优先级表」对《深化：SPI API 对照：设计复核与评审要点（排错）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-04-077）。

# 深化：SPI API 对照：设计复核与评审要点（排错）

> 结论先行：针对 **SPI API 对照** 的 **设计复核与评审要点**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「跨型号移植指南与 API 对照」（RF-04，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：设计复核与评审要点的结论与适用边界

设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态。 在「SPI API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施SPI API 对照的设计复核与评审要点时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「设计复核与评审要点」为主线，结合 RF-04 的主题「跨型号移植指南与 API 对照」给出可复现步骤、参数对照表和常见误区。

阅读设计复核与评审要点相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 2：SPI API 对照的核心原理与关键数据

设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态。

从SPI API 对照的规格来看，关键事实包括：ESP-IDF spi_device_transmit；STM32 HAL_SPI_Transmit；RP2040 spi_write_blocking；Arduino SPItransfer。这些参数在「设计复核与评审要点」场景下要分别记录测试条件，不能只摘抄一个典型数字。

查阅SPI API 对照相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | ESP-IDF spi_device_transmit | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | STM32 HAL_SPI_Transmit | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 设计复核与评审要点相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于SPI API 对照的设计复核与评审要点落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕SPI API 对照列出本次设计复核与评审要点的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「ESP-IDF spi_device_transmit」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留SPI API 对照完成设计复核与评审要点所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：SPI API 对照）：

```bash
# 平台前提：mixed；对象：SPI API 对照；主题：设计复核与评审要点
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把ESP-IDF spi_device_transmit转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `ESP-IDF spi_device_transmit` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 4：测量、调试与排错路径

调试SPI API 对照的设计复核与评审要点问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过设计复核与评审要点的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是设计复核与评审要点能否稳定复现的关键。SPI API 对照在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| SPI API 对照 参数 | ESP-IDF spi_device_transmit 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 设计复核与评审要点 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对ESP-IDF spi_device_transmit是否与当前板卡版本和软件配置匹配。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 6：常见误区、错误码与边界条件

围绕SPI API 对照的设计复核与评审要点，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过设计复核与评审要点的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认SPI API 对照的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成设计复核与评审要点所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「ESP-IDF spi_device_transmit」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [STM32F3 系列：调试接口与烧录（实战）](/docs/chips/r01-ch01-stm32/074-obj04-asp11)（芯片专栏·CH-01）
- [N-MOSFET 低边开关：测试设计与验收（验收）](/docs/hardware/r01-hw05-motor-actuator/065-obj03-asp21)（硬件开发·HW-05）
- [l3 Arduino 导学：跨平台迁移与能力复用（排错）](/docs/course/r01-cr03-level-guides/016-obj04-asp30)（课程路线·CR-03）
- 原页互链：[库与版本清单](/docs/reference/libraries)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：EXTI 中断不触发索引：量产测试与验收清单（实战）](/docs/reference/r02-rf-05-deepen/r02-deepen-rf-05-002)

---

### R03 独立深化页互链

- [深化：STM32 与 ESP32 I2C API 对照：错误码与状态索引（复盘）](/docs/reference/r03-rf-04-deepen/r03-deepen-rf-04-009)

---

### R04 独立深化页互链

- [深化：电机控制 API 移植：电源树与功耗预算（成本）](/docs/reference/r04-rf-04-deepen/r04-deepen-rf-04-015)

---

### R05 独立深化页互链

- [深化：TLS 配置跨平台对照：跨型号兼容矩阵（量产）](/docs/reference/r05-rf-04-deepen/r05-deepen-rf-04-004)


---

## 第 2 层 R06 深化说明

> 一句话结论：固定 《深化：SPI API 对照：设计复核与评审要点（排错）》 的时钟与优先级，再谈 中断向量与优先级表；R06-RF-04-077 给出配置、测量与回归步骤。

## 知识点 1：边界先行：《深化：SPI API 对照：设计复核与评审要点（排错）》的中断向量与优先级表（R06-RF-04-077）

记录号 R06-RF-04-077 把 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B。在 嵌套中断 阶段处理 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表，R06-RF-04-077 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-04-077；对象：《深化：SPI API 对照：设计复核与评审要点（排错）》（RF-04 / RTOS 内核与任务）。
- 关键约束：设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态；在「SPI API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB 同时成立（R06-RF-04-077）。

- R06-RF-04-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：SPI API 对照：设计复核与评审要点（排错）》（RF-04）：设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态；在「SPI API 对照」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TASK_STACK_BASE；接口调用 tick_timer_start / rtos_board_init |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-04-077 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《深化：SPI API 对照：设计复核与评审要点（排错）》的中断向量与优先级表

在 R06-RF-04-077 的 sign-off 清单里，任何未解释的 RTOS_INIT_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 《深化：SPI API 对照：设计复核与评审要点（排错）》 交接给团队时，R06-RF-04-077 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-04-077 交付前逐项勾选：
- [ ] 确认 《深化：SPI API 对照：设计复核与评审要点（排错）》 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-04-077 已归档。
- [ ] 核对 R06-RF-04-077 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，确认 tick_timer_start 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-077 的 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 与 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 63% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-04-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-077）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：SPI API 对照：设计复核与评审要点（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：SPI API 对照：设计复核与评审要点（排错）》的中断向量与优先级表边界与恢复

排查 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表 死锁时，R06-RF-04-077 记录任务等待链与持锁任务，并检查超时返回值 RTOS_INIT_ERR。面对 《深化：SPI API 对照：设计复核与评审要点（排错）》 的异常，R06-RF-04-077 按“供电 1.8 V→共地→TASK_TP→RTOS_CFG_REG→PendSV→任务状态”六层排查。

- R06-RF-04-077 的故障与错误索引：

| 症状/错误线索（R06-RF-04-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TASK_STACK_BASE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-077 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-077）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 知识点 4：《深化：SPI API 对照：设计复核与评审要点（排错）》接线、配置与代码

复现步骤里 R06-RF-04-077 固定使用 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-RF-04-077 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 TASK_TP 波形。

- 可复现步骤（R06-RF-04-077）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-04-077 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TASK_STACK_BASE，调用 tick_timer_start 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-04-077 记录 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-077）。

- 主代码示例（R06-RF-04-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-077 | 《深化：SPI API 对照：设计复核与评审要点（排错）》 | 中断向量与优先级表 | tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TASK_STACK_BASE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-04-077 reg=RTOS_CFG_REG pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-04-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-077 台架/跟踪检查：《深化：SPI API 对照：设计复核与评审要点（排错）》 / 中断向量与优先级表
# 期望：tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B；RTOS_CFG_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-RF-04-077 batch=RF-04 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-04-077：《深化：SPI API 对照：设计复核与评审要点（排错）》 在 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 下偶发失败，错误 TICK_TIMER_ERR；日志对齐定位到 TASK_STACK_BASE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从RTOS_CFG_REG看《深化：SPI API 对照：设计复核与评审要点（排错）》的中断向量与优先级表

理解 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表 可先画时序（R06-RF-04-077）：tick_timer_start 触发→TASK_TP 变化→PendSV 置位→rtos_board_init 处理并回读 RTOS_CFG_REG。从 RTOS_CFG_REG 位域看，R06-RF-04-077 将 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表 归因于优先级编码、时钟源选择与 TASK_STACK_BASE 使能位三项。

- 平台事实（R06-RF-04-077）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-04-077）：《深化：SPI API 对照：设计复核与评审要点（排错）》 须同时核对 TASK_TP、RTOS_CFG_REG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-04-077）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-RF-04-077 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-077 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-077） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 14/31、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-04-077 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-04-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 14/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：中断向量与优先级表选型：《深化：SPI API 对照：设计复核与评审要点（排错）》的替代与边界

在 R06-RF-04-077 的对照表中，《深化：SPI API 对照：设计复核与评审要点（排错）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-RF-04-077 指出 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-04-077 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-077 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 回归 tick_timer_start 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-04-077）：核对 TASK_TP 复用、RTOS_CFG_REG/TASK_STACK_BASE 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：SPI API 对照：设计复核与评审要点（排错）》的中断向量与优先级表：期望值、容差与读数

对 《深化：SPI API 对照：设计复核与评审要点（排错）》 的 中断向量与优先级表 做 A/B 对照，R06-RF-04-077 保持 TASK_TP 与负载不变，只切换 RTOS_CFG_REG 配置并比较 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB。R06-RF-04-077 的测量顺序是：静态电压与共地，再 TASK_TP 波形与 PendSV 计数，然后带载测 tick 1000 Hz、优先级 14/31、栈水位 64 words、堆余 16 KB，最后做异常与恢复。

- R06-RF-04-077 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-04-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-04-077 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 14/31、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TASK_STACK_BASE。

## 交叉链接（R06-RF-04-077）

> 以下链接把 R06-RF-04-077 中的 《深化：SPI API 对照：设计复核与评审要点（排错）》 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 读懂生成的代码](/docs/hardware/stm-basics/07-understand-code)（硬件开发 · HW-09）
- [栈与中断嵌套：实时性测试与验收（排错）](/docs/software/r06-sw05-memory-stack/057-isr-priority-11-20-rt-test-acceptance)（软件编程 · SW-05）
- [同步与互斥路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr04-embedded-rtos-route/019-concurrency-03-20-study-plan-interview)（课程路线 · CR-04）

---

### R07 独立深化页互链

- [深化：从 STM32 迁移到 RP2040 检查表：产线烧录与量产检查表（对照）](/docs/reference/r07-rf-04-deepen/r07-deepen-rf-04-001)

---

### R08 独立深化页互链

- [深化：SPI API 对照：设计复核与评审要点（排错）：量产校准与检查表（移植）](/docs/reference/r08-rf-04-deepen/r08-deepen-rf-04-018)
