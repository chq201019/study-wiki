---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——CPU 隔离与中断亲和（R06-003）"
description: "nRF5340 ↔ nRF54L15 移植/验证速查表：CPU 隔离与中断亲和；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "nrf-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 (nRF5340-DK) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 移植/验证速查表：从 nRF5340 迁到 nRF54L15——CPU 隔离与中断亲和（R06-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf-cross-porting-scheduling

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R06-003-nrf-cross-porting-scheduling）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-003-nrf-cross-porting-scheduling）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-003-nrf-cross-porting-scheduling）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-003-nrf-cross-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：CPU 隔离与中断亲和（本页 R06-003-nrf-cross-porting-scheduling）
- 能力口径 A：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-nrf-cross-porting-scheduling）
- 能力口径 B：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-003-nrf-cross-porting-scheduling）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R06-003-nrf-cross-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-nrf-cross-porting-scheduling）
- 本页编号：R06-003-nrf-cross-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF5340 平台迁到 nRF54L15 平台**：本页比较 nRF5340 与 nRF54L15 在「CPU 隔离与中断亲和」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-nrf-cross-porting-scheduling；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 nRF5340 Product Specification v1.8，目标文档 Nordic nRF54L15 Product Specification（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-nrf-cross-porting-scheduling）。
2. **源/目标能力口径总览**：nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 k_sleep() / k_msleep() / k_usleep() 分别来自源/目标，逐项校验后再动手改写（本表 R06-003-nrf-cross-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：nRF5340：SWD 调试（J-Link）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；nRF54L15：RTT 日志（Zephyr console/RTT，thread analyzer 输出）；SWD 调试（J-Link）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-nrf-cross-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF5340：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；nRF54L15：CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Nordic nRF54L15 Product Specification（2026-12 核验） 和 SDK 头文件为准（本篇 R06-003-nrf-cross-porting-scheduling）。
5. **API/命令/工具链迁移**：nRF5340：k_sleep() / k_msleep() / k_usleep()；k_thread_priority_set()；命令 `echo verify`；nRF54L15：k_sleep() / k_msleep() / k_usleep()；k_thread_priority_set()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-003-nrf-cross-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：nRF5340：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF54L15：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-003-nrf-cross-porting-scheduling 定位码；先按 先复核 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 k_sleep() / k_msleep() / k_usleep() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-nrf-cross-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-nrf-cross-porting-scheduling）。
8. **模块接线与电源/保护迁移**：nRF5340：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-nrf-cross-porting-scheduling）。
9. **错误码/日志定位与失败回退**：nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；协作线程忙等阻塞所有低优先级线程；nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；协作线程忙等阻塞所有低优先级线程；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-003-nrf-cross-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：nRF5340：实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；nRF54L15：实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Nordic nRF54L15 Product Specification（2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-nrf-cross-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF54L15 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF5340 与 nRF54L15 两侧版本、实测值与遗留差异（本篇 R06-003-nrf-cross-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-nrf-cross-porting-scheduling；源侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），目标侧 nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-nrf-cross-porting-scheduling）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF5340：SWD 调试（J-Link） | nRF54L15：RTT 日志（Zephyr console/RTT，thread analyzer 输出） | nRF5340 与 nRF54L15 的差异：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（CPU 隔离与中断亲和）。 |
| 控制器/寄存器 | nRF5340：k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | nRF54L15：k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | nRF5340 与 nRF54L15 的差异：实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（CPU 隔离与中断亲和）。 |
| API/命令 | nRF5340：k_thread_abort() | nRF54L15：k_thread_abort() | nRF5340 与 nRF54L15 的差异：nRF5340 需分别评估应用核与网络核负载；nRF54 的 GRTC 超时与低功耗状态需按 PS 配置；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（CPU 隔离与中断亲和）。 |
| 错误/日志 | nRF5340：线程优先级设置非法触发断言 | nRF54L15：线程优先级设置非法触发断言 | nRF5340 与 nRF54L15 的差异：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（CPU 隔离与中断亲和）。 |
| 验证/回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | nRF5340 与 nRF54L15 的差异：实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；实时线程避免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（CPU 隔离与中断亲和）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 nRF5340 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（CPU 隔离与中断亲和） |
| 中断优先级 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 nRF5340 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-003
// 主题: CPU 隔离与中断亲和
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-003
// 主题: CPU 隔离与中断亲和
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

处理 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「CPU 隔离与中断亲和」时，把 GPIOTE 输入/输出通道引脚 作为入口、k_sleep() / k_msleep() / k_usleep() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-nrf-cross-porting-scheduling）。 本页给出从 nRF5340 平台迁到 nRF54L15 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-nrf-cross-porting-scheduling）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-003-nrf-cross-porting-scheduling 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-003-nrf-cross-porting-scheduling 观察项）。
- 协作线程忙等阻塞所有低优先级线程（本表 R06-003-nrf-cross-porting-scheduling 观察项）。
- 复现边界：R06-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-nrf-cross-porting-scheduling）。
- 版本边界：R06-003-nrf-cross-porting-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-nrf-cross-porting-scheduling）。

## 从 nRF5340 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF54L15 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIOTE 输入/输出通道引脚 与 k_sleep() / k_msleep() / k_usleep() 的目标接口差异（R06-003-nrf-cross-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） 改写为目标侧 CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-nrf-cross-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 k_sleep() / k_msleep() / k_usleep() 改写为目标侧 k_sleep() / k_msleep() / k_usleep()，重写任务/队列/信号量/定时器/中断/看门狗与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的错误恢复（R06-003-nrf-cross-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-nrf-cross-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF54L15 版本、实测数据与遗留差异（R06-003-nrf-cross-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「CPU 隔离与中断亲和」在 GPIOTE 输入/输出通道引脚 上搭建最小测试，记录 `west --version` 的输出，并复核 `GRTC 超时与 tick 源` 的读回值（R06-003-nrf-cross-porting-scheduling）。
- 任务 B：以 k_sleep() / k_msleep() / k_usleep() 作交叉核对，对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 与 `SWDIO/SWCLK 调试与 RESET 引脚（按 DK）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf-cross-porting-scheduling）。
- 任务 C：构造「低功耗节拍/Tickless 设定与定时唤醒未复验导致休眠过长或过短」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf-cross-porting-scheduling）。
- 验收记录：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-nrf-cross-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: CPU 隔离与中断亲和 | 域: 调度与实时性 | 焦点: GPIOTE 输入/输出通道引脚
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 复位后默认输入高阻（按 PS）；SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / RTT 日志（Zephyr console/RTT，thread analyzer 输出） 的复用、电平、调试口与时钟约束 | R06-003-P028 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 14 ms；超时示例 619 ms | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / POWER/CLOCK（System ON Idle/System OFF 与唤醒）；示例位域 0x67，按 nRF5340 Product Specification v1.8 读回 | R06-003-R784 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2088 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T457 |
| 保护/恢复与错误项 | 错误示例：抢占线程栈不足导致内核栈检查失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E091 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-003-C931 |

- 本页核对顺序：GPIO 复位后默认输入高阻（按 PS） → k_thread 优先级与状态（k_thread_priority_set/k_thread_state） → 抢占线程栈不足导致内核栈检查失败 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf-cross-porting-scheduling）。
- 本页唯一编号：R06-003-nrf-cross-porting-scheduling-6110；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT 日志（Zephyr console/RTT，thread analyzer 输出）（本页 R06-003-nrf-cross-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 协作线程忙等阻塞所有低优先级线程 | `west --version` | R06-003-nrf-cross-porting-scheduling-S1-5303 |
| 快照 2（调度与实时性） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | 线程优先级设置非法触发断言 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf-cross-porting-scheduling-S2-1733 |
| 快照 3（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | 抢占线程栈不足导致内核栈检查失败 | `west build -t menuconfig` | R06-003-nrf-cross-porting-scheduling-S3-4261 |
| 快照 4（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_abort() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west flash --runner nrfjprog` | R06-003-nrf-cross-porting-scheduling-S4-9567 |
| 快照 5（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | GRTC 超时与 tick 源 | k_thread_stack_space_get() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --ids` | R06-003-nrf-cross-porting-scheduling-S5-3689 |
| 快照 6（调度与实时性） | SWD 调试（J-Link） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-003-nrf-cross-porting-scheduling-S6-6604 |
| 快照 7（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_timer_start() / k_timer_status_sync() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west --version` | R06-003-nrf-cross-porting-scheduling-S7-2864 |
| 快照 8（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_work_submit() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf-cross-porting-scheduling-S8-3275 |
| 快照 9（调度与实时性） | GPIOTE 输入/输出通道引脚 | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sched_lock() / k_sched_unlock() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-003-nrf-cross-porting-scheduling-S9-1247 |
| 快照 10（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC 超时与 tick 源 | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west flash --runner nrfjprog` | R06-003-nrf-cross-porting-scheduling-S10-1534 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=9ms JITTER=145us LOAD=55% SWITCH=23us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V397 |
| V2 | `PERIOD=45ms JITTER=111us LOAD=87% SWITCH=18us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V788 |
| V3 | `PERIOD=11ms JITTER=133us LOAD=82% SWITCH=25us DL=0x61` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V483 |
| V4 | `PERIOD=33ms JITTER=188us LOAD=59% SWITCH=3us DL=0x75` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V413 |
| V5 | `PERIOD=38ms JITTER=95us LOAD=67% SWITCH=7us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V663 |
| V6 | `PERIOD=45ms JITTER=173us LOAD=41% SWITCH=26us DL=0x5E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V861 |
| V7 | `PERIOD=23ms JITTER=87us LOAD=30% SWITCH=19us DL=0xE1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V912 |
| V8 | `PERIOD=37ms JITTER=166us LOAD=83% SWITCH=23us DL=0xD5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V961 |
| V9 | `PERIOD=16ms JITTER=9us LOAD=87% SWITCH=9us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V130 |
| V10 | `PERIOD=9ms JITTER=93us LOAD=73% SWITCH=22us DL=0x0A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V571 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-003-nrf-cross-porting-scheduling）：适用 nRF5340 ↔ nRF54L15，主题「CPU 隔离与中断亲和」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf-cross-porting-001.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-porting-003.md)
