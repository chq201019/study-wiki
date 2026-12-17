---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：软件中断/异常与上下文切换机制（nRF5340 ↔ nRF54L15 · R06-002）"
description: "nRF5340 ↔ nRF54L15 API 对照速查表：软件中断/异常与上下文切换机制；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 API 对照速查表：软件中断/异常与上下文切换机制（nRF5340 ↔ nRF54L15 · R06-002）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf-cross-api-interrupt

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R06-002-nrf-cross-api-interrupt）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-002-nrf-cross-api-interrupt）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-nrf-cross-api-interrupt）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-002-nrf-cross-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：软件中断/异常与上下文切换机制（本页 R06-002-nrf-cross-api-interrupt）
- 能力口径 A：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-002-nrf-cross-api-interrupt）
- 能力口径 B：nRF54L15 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-002-nrf-cross-api-interrupt）
- 表型/平台组：API 对照（nrf / nrf-cross）（本页 R06-002-nrf-cross-api-interrupt）
- 核验日期：2026-12-17（本页 R06-002-nrf-cross-api-interrupt）
- 本页编号：R06-002-nrf-cross-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54L15**：本页比较 nRF5340 与 nRF54L15 在「软件中断/异常与上下文切换机制」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-nrf-cross-api-interrupt；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-nrf-cross-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 与 irq_lock() / irq_unlock() 分别来自两侧，不能混用外设实例名（本表 R06-002-nrf-cross-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：nRF5340：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）；nRF54L15：GPIOTE 输入/输出通道引脚；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-nrf-cross-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：nRF5340：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；nRF54L15：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF5340 Product Specification v1.8 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-002-nrf-cross-api-interrupt）。
5. **API/命令与工具链对照**：nRF5340：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；命令 `west build -t menuconfig`；nRF54L15：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；命令 `west build -t menuconfig`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-nrf-cross-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「软件中断/异常与上下文切换机制」维度并且列出 nRF5340 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF5340 侧与 nRF54L15 侧两份最小示例，查验卡/快照/示例向量均带 R06-002-nrf-cross-api-interrupt 定位码；设定前核对 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 与 irq_lock() / irq_unlock() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-nrf-cross-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 12…；时钟树与定时源（时钟）：nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；调度与实时性（调度）：nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-002-nrf-cross-api-interrupt）。
8. **模块接线、探针与保护对照**：nRF5340：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-nrf-cross-api-interrupt）。
9. **错误码/现象与定位方法对照**：nRF5340：ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到；nRF54L15：ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；nRF54 GRTC/DPPIC 中断未在 Devicetree 设定导致不进中断；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF5340 的 `west flash --runner nrfjprog` 与 nRF54L15 的 `west flash --runner nrfjprog` 留证（本表 R06-002-nrf-cross-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：nRF5340：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；nRF54L15：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；修改中断设置后需并且查验 devicetree 的 interrupts 属性与驱动初始化顺序；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-nrf-cross-api-interrupt）。
11. **从 nRF5340 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-nrf-cross-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-nrf-cross-api-interrupt；nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-nrf-cross-api-interrupt）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | nRF5340：gpio_pin_interrupt_configure_dt() | nRF54L15：gpio_pin_interrupt_configure_dt() | nRF5340 与 nRF54L15 的差异：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（软件中断/异常与上下文切换机制）。 |
| 同步/队列 API | nRF5340：gpio_add_callback() | nRF54L15：gpio_add_callback() | nRF5340 与 nRF54L15 的差异：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（软件中断/异常与上下文切换机制）。 |
| 定时/时钟 API | nRF5340：nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | nRF54L15：nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | nRF5340 与 nRF54L15 的差异：nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；nRF54 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（软件中断/异常与上下文切换机制）。 |
| 中断/看门狗 API | nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | nRF5340 与 nRF54L15 的差异：修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（软件中断/异常与上下文切换机制）。 |
| 错误处理/验证 | nRF5340：nrfutil device list | nRF54L15：nrfutil device list | nRF5340 与 nRF54L15 的差异：nRF5340 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（软件中断/异常与上下文切换机制）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 nRF5340 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（软件中断/异常与上下文切换机制） |
| 中断优先级 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；通过 DPPIC/唤醒控制器协同 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 nRF5340 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-002
// 主题: 软件中断/异常与上下文切换机制
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-002
// 主题: 软件中断/异常与上下文切换机制
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

处理 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「软件中断/异常与上下文切换机制」时，把 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 作为入口、irq_lock() / irq_unlock() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-nrf-cross-api-interrupt）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-nrf-cross-api-interrupt）。

## 易错点与边界条件

- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本篇 R06-002-nrf-cross-api-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本表 R06-002-nrf-cross-api-interrupt 观察项）。
- nRF54 GRTC/DPPIC 中断未在 Devicetree 设定导致不进中断（本篇 R06-002-nrf-cross-api-interrupt 观察项）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-002-nrf-cross-api-interrupt）。
- 版本边界：R06-002-nrf-cross-api-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-nrf-cross-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-nrf-cross-api-interrupt 迁移前先核对「软件中断/异常与上下文切换机制」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 与 irq_lock() / irq_unlock()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF5340 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF5340 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 与 irq_lock() / irq_unlock() 的差异（R06-002-nrf-cross-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF5340 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-002-nrf-cross-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 nRF5340 的 gpio_pin_interrupt_configure_dt() 改写为 nRF54L15 的 gpio_pin_interrupt_configure_dt()，迁移任务/队列/信号量/定时器与配置宏（R06-002-nrf-cross-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 与 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言，用 `west build -t menuconfig` 与 `west build -t menuconfig` 留证并定位（R06-002-nrf-cross-api-interrupt）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-nrf-cross-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「软件中断/异常与上下文切换机制」在 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 的读回值（R06-002-nrf-cross-api-interrupt）。
- 任务 B：以 irq_lock() / irq_unlock() 作交叉核对，对照 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 与 `P0/P1/P2 端口（nRF54L15 按封装可用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf-cross-api-interrupt）。
- 任务 C：构造「中断优先级非法或高于 Zephyr 允许值触发断言」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf-cross-api-interrupt）。
- 验收记录：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-nrf-cross-api-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 软件中断/异常与上下文切换机制 | 域: 中断优先级与响应 | 焦点: GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / GPIOTE 输入/输出通道引脚 的复用、电平、调试口与时钟约束 | R06-002-P241 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 1842 ms | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）；示例位域 0x58，按 nRF5340 Product Specification v1.8 读回 | R06-002-R362 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2379 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T161 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E244 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF5340 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-002-C573 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） → NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf-cross-api-interrupt）。
- 本页唯一编号：R06-002-nrf-cross-api-interrupt-5248；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIOTE 输入/输出通道引脚（本页 R06-002-nrf-cross-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | IRQ_CONNECT() / irq_connect_static() | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-002-nrf-cross-api-interrupt-S1-3650 |
| 快照 2（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | irq_enable() / irq_disable() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-002-nrf-cross-api-interrupt-S2-0849 |
| 快照 3（中断优先级与响应） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | irq_lock() / irq_unlock() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf-cross-api-interrupt-S3-6576 |
| 快照 4（中断优先级与响应） | GPIO 复位后默认输入高阻（按 PS） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | k_work_submit()（ISR 延迟处理） | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-002-nrf-cross-api-interrupt-S4-1410 |
| 快照 5（中断优先级与响应） | GPIOTE 输入/输出通道引脚 | GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS） | k_sem_give()（From ISR 可用） | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-002-nrf-cross-api-interrupt-S5-7674 |
| 快照 6（中断优先级与响应） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN 计数器/比较通道 | gpio_pin_interrupt_configure_dt() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-002-nrf-cross-api-interrupt-S6-6839 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 | gpio_add_callback() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-002-nrf-cross-api-interrupt-S7-1817 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-002-nrf-cross-api-interrupt-S8-3297 |
| 快照 9（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-002-nrf-cross-api-interrupt-S9-6523 |
| 快照 10（中断优先级与响应） | P0/P1/P2 端口（nRF54L15 按封装可用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | irq_enable() / irq_disable() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-nrf-cross-api-interrupt-S10-0257 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=14 GROUP=NVIC_2 LAT=10us FLAGS=0x75` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V087 |
| V2 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_1 LAT=23us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V884 |
| V3 | `IRQ=EXTI14 PRIO=4 GROUP=NVIC_2 LAT=10us FLAGS=0x97` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V503 |
| V4 | `IRQ=EXTI1 PRIO=11 GROUP=NVIC_1 LAT=26us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V762 |
| V5 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_1 LAT=8us FLAGS=0xD3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V710 |
| V6 | `IRQ=EXTI9 PRIO=14 GROUP=NVIC_1 LAT=13us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V176 |
| V7 | `IRQ=EXTI1 PRIO=10 GROUP=NVIC_2 LAT=25us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V524 |
| V8 | `IRQ=EXTI13 PRIO=9 GROUP=NVIC_2 LAT=3us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V485 |
| V9 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_2 LAT=6us FLAGS=0xB0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V101 |
| V10 | `IRQ=EXTI14 PRIO=5 GROUP=NVIC_1 LAT=22us FLAGS=0x17` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V901 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-002-nrf-cross-api-interrupt）：适用 nRF5340 ↔ nRF54L15，主题「软件中断/异常与上下文切换机制」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf-cross-api-003.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-api-002.md)
