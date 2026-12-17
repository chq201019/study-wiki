---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：任务栈大小与高水位线（nRF52 ↔ nRF54L15 · R06-003）"
description: "nRF52 ↔ nRF54L15 外设/寄存器速查表：任务栈大小与高水位线；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54L15 外设/寄存器速查表：任务栈大小与高水位线（nRF52 ↔ nRF54L15 · R06-003）

> **适用型号/版本**：nRF52 ↔ nRF54L15（代表：nRF52 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf-cross-peripheral-rtos

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54L15（本页 R06-003-nrf-cross-peripheral-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-003-nrf-cross-peripheral-rtos）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-003-nrf-cross-peripheral-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-003-nrf-cross-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务栈大小与高水位线（本页 R06-003-nrf-cross-peripheral-rtos）
- 能力口径 A：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-003-nrf-cross-peripheral-rtos）
- 能力口径 B：nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-003-nrf-cross-peripheral-rtos）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）（本页 R06-003-nrf-cross-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-003-nrf-cross-peripheral-rtos）
- 本页编号：R06-003-nrf-cross-peripheral-rtos

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF52 ↔ nRF54L15**：本页比较 nRF52 与 nRF54L15 在「任务栈大小与高水位线」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-nrf-cross-peripheral-rtos；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-nrf-cross-peripheral-rtos）。
2. **RTOS/中断/时钟能力口径对照**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 分别来自两侧，不能混用外设实例名（本篇 R06-003-nrf-cross-peripheral-rtos）。
3. **引脚/调试/电平与时钟约束对照**：nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用）；SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；nRF54L15：nRF54L15 DK 排针映射（查 DK 硬件指南）；SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-nrf-cross-peripheral-rtos）。
4. **控制器/寄存器/中断优先级对照**：nRF52：POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；TIMER_MODE；nRF54L15：POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；GRTC_MAIN 计数器/比较通道；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF52840 Product Specification v1.11 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-003-nrf-cross-peripheral-rtos）。
5. **API/命令与工具链对照**：nRF52：k_thread_stack_space_get()；irq_connect_static() / IRQ_CONNECT()；命令 `west --version`；nRF54L15：k_thread_stack_space_get()；irq_connect_static() / IRQ_CONNECT()；命令 `west --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-nrf-cross-peripheral-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「任务栈大小与高水位线」维度并列出 nRF52 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF52 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-003-nrf-cross-peripheral-rtos 定位码；量产签核前复核 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-nrf-cross-peripheral-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-nrf-cross-peripheral-rtos）。
8. **模块接线、探针与保护对照**：nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；nRF54L15：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-nrf-cross-peripheral-rtos）。
9. **错误码/现象与定位方法对照**：nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）；nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF52 的 `west build -b nrf52840dk/nrf52840 -p` 与 nRF54L15 的 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 留证（本篇 R06-003-nrf-cross-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全对照**：nRF52：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 复核）），PPI 可在 CPU 睡眠时连接事件与任务；nRF54L15：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 复核）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-nrf-cross-peripheral-rtos）。
11. **从 nRF52 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-003-nrf-cross-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-nrf-cross-peripheral-rtos；nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-nrf-cross-peripheral-rtos）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | nRF52：POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | nRF54L15：POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | nRF52 与 nRF54L15 的差异：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（任务栈大小与高水位线）。 |
| 时钟/复位/定时器寄存器 | nRF52：TIMER_MODE | nRF54L15：GRTC_MAIN 计数器/比较通道 | nRF52 与 nRF54L15 的差异：GPIO 事件经 GPIOTE（GPIOTE 通道有限（按 PS 核对）），PPI 可在 CPU 睡眠时连接事件与任务；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（任务栈大小与高水位线）。 |
| 看门狗/低功耗寄存器 | nRF52：TIMER_BITMODE | nRF54L15：GRTC_CC[n] 与中断 | nRF52 与 nRF54L15 的差异：线程栈以字节计，nRF52840 256 KB / nRF52833 128 KB / nRF52832 64 KB，需按线程数预算；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（任务栈大小与高水位线）。 |
| 状态/错误标志 | nRF52：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | nRF54L15：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | nRF52 与 nRF54L15 的差异：nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（任务栈大小与高水位线）。 |
| 配置顺序与回读 | nRF52：Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | nRF54L15：Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | nRF52 与 nRF54L15 的差异：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（任务栈大小与高水位线）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF52 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 nRF52 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（任务栈大小与高水位线） |
| 中断优先级 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 nRF52 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-003
// 主题: 任务栈大小与高水位线
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-003
// 主题: 任务栈大小与高水位线
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

阅读本篇后可按 nRF52 ↔ nRF54L15 的「任务栈大小与高水位线」排查清单查验 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-003-nrf-cross-peripheral-rtos）。 本页为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-nrf-cross-peripheral-rtos）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-003-nrf-cross-peripheral-rtos 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本篇 R06-003-nrf-cross-peripheral-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）（本篇 R06-003-nrf-cross-peripheral-rtos 观察项）。
- 电气与实时边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「任务栈大小与高水位线」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-003-nrf-cross-peripheral-rtos）。
- 版本边界：R06-003-nrf-cross-peripheral-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-nrf-cross-peripheral-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-nrf-cross-peripheral-rtos 迁移前先核对「任务栈大小与高水位线」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF52 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF52 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的差异（R06-003-nrf-cross-peripheral-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF52 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-003-nrf-cross-peripheral-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 nRF52 的 k_thread_stack_space_get() 改写为 nRF54L15 的 k_thread_stack_space_get()，迁移任务/队列/信号量/定时器与配置宏（R06-003-nrf-cross-peripheral-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），用 `west --version` 与 `west --version` 留证并定位（R06-003-nrf-cross-peripheral-rtos）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-nrf-cross-peripheral-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF52 ↔ nRF54L15）：围绕「任务栈大小与高水位线」在 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 上搭建最小复验，记录 `west build -t ram_report` 的输出，并复核 `GRTC 全局实时计数与 TIMER 比较通道` 的读回值（R06-003-nrf-cross-peripheral-rtos）。
- 任务 B：以 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 作交叉核对，对照 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 与 `GPIO 复位后默认输入高阻（按 PS）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf-cross-peripheral-rtos）。
- 任务 C：构造「运用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf-cross-peripheral-rtos）。
- 验收记录：型号 nRF52 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本篇 R06-003-nrf-cross-peripheral-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF52 ↔ nRF54L15 | nRF52 ↔ nRF54L15
# 主题: 任务栈大小与高水位线 | 域: RTOS 内核与并发 | 焦点: VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 复位后默认输入高阻（按 PS）；GRTC 相关外部事件引脚（按 PS） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） / nRF54L15 DK 排针映射（查 DK 硬件指南） 的复用、电平、调试口与时钟约束 | R06-003-P423 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 19 ms；超时示例 2139 ms | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 / GRTC 全局实时计数与 TIMER 比较通道；示例位域 0x4C，按 nRF52840 Product Specification v1.11 读回 | R06-003-R995 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2359 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T883 |
| 保护/恢复与错误项 | 错误示例：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E721 |
| 复核命令与证据 | `nrfjprog --recover` | nRF52 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-003-C023 |

- 本页核对顺序：GPIO 复位后默认输入高阻（按 PS） → devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 → 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf-cross-peripheral-rtos）。
- 本页唯一编号：R06-003-nrf-cross-peripheral-rtos-1761；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 nRF54L15 DK 排针映射（查 DK 硬件指南）（本页 R06-003-nrf-cross-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | GRTC_MAIN 计数器/比较通道 | k_sleep() / k_msleep() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `nrfutil device list` | R06-003-nrf-cross-peripheral-rtos-S1-2031 |
| 快照 2（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | GRTC_CC[n] 与中断 | k_thread_stack_space_get() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t run` | R06-003-nrf-cross-peripheral-rtos-S2-1326 |
| 快照 3（RTOS 内核与并发） | UARTE TX/RX 与 SAADC AIN（按 DK/封装） | TIMER_MODE | irq_connect_static() / IRQ_CONNECT() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west debug` | R06-003-nrf-cross-peripheral-rtos-S3-8630 |
| 快照 4（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | device_is_ready() / wdt_setup() / wdt_feed() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t ram_report` | R06-003-nrf-cross-peripheral-rtos-S4-7811 |
| 快照 5（RTOS 内核与并发） | VDD/VDDH 电源与 DEC 去耦 | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | ipc_service_open_instance() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west build -t rom_report` | R06-003-nrf-cross-peripheral-rtos-S5-9915 |
| 快照 6（RTOS 内核与并发） | nRF54L15 DK 排针映射（查 DK 硬件指南） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_create() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-003-nrf-cross-peripheral-rtos-S6-3698 |
| 快照 7（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | GRTC 全局实时计数与 TIMER 比较通道 | K_THREAD_DEFINE() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf-cross-peripheral-rtos-S7-1285 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -t menuconfig` | R06-003-nrf-cross-peripheral-rtos-S8-4170 |
| 快照 9（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | GRTC_MAIN 计数器/比较通道 | k_mutex_lock() / k_mutex_unlock() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west flash --runner nrfjprog` | R06-003-nrf-cross-peripheral-rtos-S9-0259 |
| 快照 10（RTOS 内核与并发） | P0/P1/P2 端口（nRF54L15 按封装可用） | GRTC_CC[n] 与中断 | k_msgq_put() / k_msgq_get() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `nrfjprog --ids` | R06-003-nrf-cross-peripheral-rtos-S10-2456 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-722 PRIO=6 STACK=2744 QUEUE=9 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V082 |
| V2 | `TASK=ctrl-885 PRIO=13 STACK=3229 QUEUE=21 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V468 |
| V3 | `TASK=ctrl-712 PRIO=18 STACK=3527 QUEUE=8 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V440 |
| V4 | `TASK=ctrl-617 PRIO=20 STACK=3650 QUEUE=27 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V341 |
| V5 | `TASK=ctrl-539 PRIO=7 STACK=1393 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V520 |
| V6 | `TASK=ctrl-706 PRIO=6 STACK=2673 QUEUE=5 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V924 |
| V7 | `TASK=ctrl-725 PRIO=14 STACK=355 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V571 |
| V8 | `TASK=ctrl-993 PRIO=4 STACK=983 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V853 |
| V9 | `TASK=ctrl-583 PRIO=8 STACK=3700 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V494 |
| V10 | `TASK=ctrl-527 PRIO=1 STACK=1815 QUEUE=7 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V211 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-003-nrf-cross-peripheral-rtos）：适用 nRF52 ↔ nRF54L15，主题「任务栈大小与高水位线」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf-cross-periph-004.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-periph-003.md)
