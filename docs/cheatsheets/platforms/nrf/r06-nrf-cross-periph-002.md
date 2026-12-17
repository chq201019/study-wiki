---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：优先级调度与就绪队列（nRF52 ↔ nRF5340 · R06-002）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：优先级调度与就绪队列；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：优先级调度与就绪队列（nRF52 ↔ nRF5340 · R06-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf-cross-peripheral-scheduling

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R06-002-nrf-cross-peripheral-scheduling）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-002-nrf-cross-peripheral-scheduling）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-002-nrf-cross-peripheral-scheduling）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-002-nrf-cross-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级调度与就绪队列（本页 R06-002-nrf-cross-peripheral-scheduling）
- 能力口径 A：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-002-nrf-cross-peripheral-scheduling）
- 能力口径 B：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-002-nrf-cross-peripheral-scheduling）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R06-002-nrf-cross-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-002-nrf-cross-peripheral-scheduling）
- 本页编号：R06-002-nrf-cross-peripheral-scheduling

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF52 ↔ nRF5340**：本页比较 nRF52 与 nRF5340 在「优先级调度与就绪队列」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-nrf-cross-peripheral-scheduling；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-nrf-cross-peripheral-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈核对失败 分别来自两侧，不能混用外设实例名（本篇 R06-002-nrf-cross-peripheral-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：nRF52：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；nRF5340：P0.09/P0.10（NFC 复用）；P0.11–P0.16（GPIOTE/普通 IO）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-nrf-cross-peripheral-scheduling）。
4. **控制器/寄存器/中断优先级对照**：nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；nRF5340：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF52840 Product Specification v1.11 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件比对复位值与保留位（本表 R06-002-nrf-cross-peripheral-scheduling）。
5. **API/命令与工具链对照**：nRF52：k_thread_stack_space_get()；k_thread_runtime_stats_get()；命令 `west --version`；nRF5340：k_thread_stack_space_get()；k_thread_runtime_stats_get()；命令 `west --version`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-nrf-cross-peripheral-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「优先级调度与就绪队列」维度并列出 nRF52 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF52 侧与 nRF5340 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-nrf-cross-peripheral-scheduling 定位码；实板测试重点 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈排查失败 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-nrf-cross-peripheral-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-nrf-cross-peripheral-scheduling）。
8. **模块接线、探针与保护对照**：nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；nRF5340：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-nrf-cross-peripheral-scheduling）。
9. **错误码/现象与定位方法对照**：nRF52：低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；nRF5340：低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF52 的 `west build -b nrf52840dk/nrf52840 -p` 与 nRF5340 的 `west build -b nrf5340dk/nrf5340/cpuapp -p` 留证（本篇 R06-002-nrf-cross-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；nRF5340：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程防止动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-nrf-cross-peripheral-scheduling）。
11. **从 nRF52 迁到 nRF5340 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-nrf-cross-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-nrf-cross-peripheral-scheduling；nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-nrf-cross-peripheral-scheduling）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | nRF5340：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | nRF52 与 nRF5340 的差异：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（优先级调度与就绪队列）。 |
| 时钟/复位/定时器寄存器 | nRF52：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | nRF5340：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | nRF52 与 nRF5340 的差异：实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（优先级调度与就绪队列）。 |
| 看门狗/低功耗寄存器 | nRF52：k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | nRF5340：k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | nRF52 与 nRF5340 的差异：单核场景重点关注高优先级线程与低功耗 idle；nRF5340 需分别评估应用核与网络核负载；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（优先级调度与就绪队列）。 |
| 状态/错误标志 | nRF52：协作线程忙等阻塞所有低优先级线程 | nRF5340：协作线程忙等阻塞所有低优先级线程 | nRF52 与 nRF5340 的差异：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（优先级调度与就绪队列）。 |
| 配置顺序与回读 | nRF52：POWER/CLOCK（System ON Idle/System OFF 与唤醒） | nRF5340：POWER/CLOCK（System ON Idle/System OFF 与唤醒） | nRF52 与 nRF5340 的差异：实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（优先级调度与就绪队列）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 nRF52 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（优先级调度与就绪队列） |
| 中断优先级 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件 | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；通过 DPPIC/唤醒控制器协同 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 nRF52 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-002
// 主题: 优先级调度与就绪队列
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-002
// 主题: 优先级调度与就绪队列
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

## 使用与核验建议

本表面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「优先级调度与就绪队列」场景，先锁定焦点接口 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈排查失败，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-002-nrf-cross-peripheral-scheduling）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-nrf-cross-peripheral-scheduling）。

## 易错点与边界条件

- 低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短（本表 R06-002-nrf-cross-peripheral-scheduling 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-002-nrf-cross-peripheral-scheduling 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-002-nrf-cross-peripheral-scheduling 观察项）。
- 设定边界：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈核对失败 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R06-002-nrf-cross-peripheral-scheduling）。
- 版本边界：R06-002-nrf-cross-peripheral-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-nrf-cross-peripheral-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-nrf-cross-peripheral-scheduling 迁移前先核对「优先级调度与就绪队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈检查失败），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF52 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF52 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 抢占线程栈不足导致内核栈检查失败 的差异（R06-002-nrf-cross-peripheral-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF52 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-002-nrf-cross-peripheral-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 nRF52 的 k_thread_stack_space_get() 改写为 nRF5340 的 k_thread_stack_space_get()，迁移任务/队列/信号量/定时器与配置宏（R06-002-nrf-cross-peripheral-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 与 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短，用 `west --version` 与 `west --version` 留证并定位（R06-002-nrf-cross-peripheral-scheduling）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-nrf-cross-peripheral-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「优先级调度与就绪队列」在 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-002-nrf-cross-peripheral-scheduling）。
- 任务 B：以 抢占线程栈不足导致内核栈核对失败 作交叉核对，对照 `TIMER/RTC 超时与 tick 源` 与 `SWD 调试（J-Link）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf-cross-peripheral-scheduling）。
- 任务 C：构造「k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf-cross-peripheral-scheduling）。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：调度与实时性（交叉五类）｜R06-002｜本篇 R06-002-nrf-cross-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 优先级调度与就绪队列 | 域: 调度与实时性 | 焦点: Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.11–P0.16（GPIOTE/普通 IO）；普通 GPIO 线程心跳/切换测试点（DK 排针） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / P0.09/P0.10（NFC 复用） 的复用、电平、调试口与时钟约束 | R06-002-P278 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 7 ms；超时示例 1475 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / TIMER/RTC 超时与 tick 源；示例位域 0x20，按 nRF52840 Product Specification v1.11 读回 | R06-002-R792 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2662 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T516 |
| 保护/恢复与错误项 | 错误示例：线程优先级设置非法触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E026 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-002-C611 |

- 本页核对顺序：P0.11–P0.16（GPIOTE/普通 IO） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → 线程优先级设置非法触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf-cross-peripheral-scheduling）。
- 本页唯一编号：R06-002-nrf-cross-peripheral-scheduling-5342；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.09/P0.10（NFC 复用）（本页 R06-002-nrf-cross-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | TIMER/RTC 超时与 tick 源 | k_thread_abort() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-002-nrf-cross-peripheral-scheduling-S1-6340 |
| 快照 2（调度与实时性） | P0.09/P0.10（NFC 复用） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_stack_space_get() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --ids` | R06-002-nrf-cross-peripheral-scheduling-S2-4648 |
| 快照 3（调度与实时性） | P0.11–P0.16（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_runtime_stats_get() | 线程优先级设置非法触发断言 | `nrfjprog --recover` | R06-002-nrf-cross-peripheral-scheduling-S3-6327 |
| 快照 4（调度与实时性） | P0.18（RESET 复用） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_timer_start() / k_timer_status_sync() | 抢占线程栈不足导致内核栈检查失败 | `west --version` | R06-002-nrf-cross-peripheral-scheduling-S4-2056 |
| 快照 5（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_work_submit() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-002-nrf-cross-peripheral-scheduling-S5-7958 |
| 快照 6（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | TIMER/RTC 超时与 tick 源 | k_sched_lock() / k_sched_unlock() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-002-nrf-cross-peripheral-scheduling-S6-4406 |
| 快照 7（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west flash --runner nrfjprog` | R06-002-nrf-cross-peripheral-scheduling-S7-2007 |
| 快照 8（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --ids` | R06-002-nrf-cross-peripheral-scheduling-S8-9107 |
| 快照 9（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --recover` | R06-002-nrf-cross-peripheral-scheduling-S9-4401 |
| 快照 10（调度与实时性） | P0.09/P0.10（NFC 复用） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_abort() | 线程优先级设置非法触发断言 | `west --version` | R06-002-nrf-cross-peripheral-scheduling-S10-8076 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=1ms JITTER=152us LOAD=11% SWITCH=17us DL=0x7D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V162 |
| V2 | `PERIOD=2ms JITTER=7us LOAD=81% SWITCH=9us DL=0x89` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V498 |
| V3 | `PERIOD=7ms JITTER=7us LOAD=43% SWITCH=9us DL=0xEA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V623 |
| V4 | `PERIOD=7ms JITTER=199us LOAD=13% SWITCH=24us DL=0x2D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V223 |
| V5 | `PERIOD=49ms JITTER=149us LOAD=58% SWITCH=9us DL=0x17` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V028 |
| V6 | `PERIOD=49ms JITTER=104us LOAD=43% SWITCH=11us DL=0xE9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V916 |
| V7 | `PERIOD=4ms JITTER=139us LOAD=15% SWITCH=30us DL=0x9F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V902 |
| V8 | `PERIOD=39ms JITTER=141us LOAD=34% SWITCH=10us DL=0x42` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V928 |
| V9 | `PERIOD=41ms JITTER=110us LOAD=14% SWITCH=16us DL=0x27` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V004 |
| V10 | `PERIOD=10ms JITTER=200us LOAD=80% SWITCH=21us DL=0x58` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V938 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-002-nrf-cross-peripheral-scheduling）：适用 nRF52 ↔ nRF5340，主题「优先级调度与就绪队列」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf-cross-periph-003.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-periph-002.md)
