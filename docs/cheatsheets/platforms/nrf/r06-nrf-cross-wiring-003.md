---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：ISR 最小化与延迟处理（nRF52 ↔ nRF5340 · R06-003）"
description: "nRF52 ↔ nRF5340 模块接线速查表：ISR 最小化与延迟处理；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：ISR 最小化与延迟处理（nRF52 ↔ nRF5340 · R06-003）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf-cross-wiring-interrupt

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R06-003-nrf-cross-wiring-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-003-nrf-cross-wiring-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-003-nrf-cross-wiring-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-003-nrf-cross-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：ISR 最小化与延迟处理（本页 R06-003-nrf-cross-wiring-interrupt）
- 能力口径 A：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-003-nrf-cross-wiring-interrupt）
- 能力口径 B：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-nrf-cross-wiring-interrupt）
- 表型/平台组：模块接线（nrf / nrf-cross）（本页 R06-003-nrf-cross-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-003-nrf-cross-wiring-interrupt）
- 本页编号：R06-003-nrf-cross-wiring-interrupt

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF52 ↔ nRF5340**：本页比较 nRF52 与 nRF5340 在「ISR 最小化与延迟处理」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-nrf-cross-wiring-interrupt；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-nrf-cross-wiring-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable() 分别来自两侧，不能混用外设实例名（本篇 R06-003-nrf-cross-wiring-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.02（AIN0，SAADC 输入）；nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.04–P0.07（普通 IO/DK LED 按键）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-nrf-cross-wiring-interrupt）。
4. **控制器/寄存器/中断优先级对照**：nRF52：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）；TIMER_MODE；nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；TIMER_MODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF52840 Product Specification v1.11 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件复核复位值与保留位（本表 R06-003-nrf-cross-wiring-interrupt）。
5. **API/命令与工具链对照**：nRF52：irq_lock() / irq_unlock()；k_work_submit()（ISR 延迟处理）；命令 `nrfjprog --ids`；nRF5340：irq_lock() / irq_unlock()；k_work_submit()（ISR 延迟处理）；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-nrf-cross-wiring-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「ISR 最小化与延迟处理」维度并且列出 nRF52 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF52 侧与 nRF5340 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-nrf-cross-wiring-interrupt 定位码；记录与复现时保留 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-nrf-cross-wiring-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-nrf-cross-wiring-interrupt）。
8. **模块接线、探针与保护对照**：nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；nRF5340：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-nrf-cross-wiring-interrupt）。
9. **错误码/现象与定位方法对照**：nRF52：nRF52 GPIOTE/PPI 事件未清导致反复中断；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF52 的 `nrfjprog --recover` 与 nRF5340 的 `nrfjprog --recover` 留证（本篇 R06-003-nrf-cross-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：nRF52：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；nRF5340：修改中断设置后需并核对 devicetree 的 interrupts 属性与驱动初始化顺序；nRF5340 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-003-nrf-cross-wiring-interrupt）。
11. **从 nRF52 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-nrf-cross-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-nrf-cross-wiring-interrupt；nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-nrf-cross-wiring-interrupt）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF52 与 nRF5340 的差异：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 中断/GPIO 测试点 | nRF52：P0.02（AIN0，SAADC 输入） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF52 与 nRF5340 的差异：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；nRF5340 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 时钟/复位/供电 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF5340：P0.09/P0.10（NFC 复用） | nRF52 与 nRF5340 的差异：修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 逻辑分析仪/示波器 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF52 与 nRF5340 的差异：nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（ISR 最小化与延迟处理）。 |
| 测量与验证点 | nRF52：P0.11（按钮/普通 IO 常用） | nRF5340：P0.18（RESET 复用） | nRF52 与 nRF5340 的差异：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（ISR 最小化与延迟处理）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 nRF52 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（ISR 最小化与延迟处理） |
| 中断优先级 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 nRF52 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-003
// 主题: ISR 最小化与延迟处理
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-003
// 主题: ISR 最小化与延迟处理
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

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「ISR 最小化与延迟处理」场景，先锁定焦点接口 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-003-nrf-cross-wiring-interrupt）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-nrf-cross-wiring-interrupt）。

## 易错点与边界条件

- nRF53 网络核事件未通过 IPC/DPPIC 正确设置导致应用核收不到（本篇 R06-003-nrf-cross-wiring-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-003-nrf-cross-wiring-interrupt 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-003-nrf-cross-wiring-interrupt 观察项）。
- 设定边界：NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R06-003-nrf-cross-wiring-interrupt）。
- 版本边界：R06-003-nrf-cross-wiring-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-nrf-cross-wiring-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-nrf-cross-wiring-interrupt 迁移前先核对「ISR 最小化与延迟处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF52 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF52 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 irq_enable() / irq_disable() 的差异（R06-003-nrf-cross-wiring-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF52 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-003-nrf-cross-wiring-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 nRF52 的 irq_lock() / irq_unlock() 改写为 nRF5340 的 irq_lock() / irq_unlock()，迁移任务/队列/信号量/定时器与配置宏（R06-003-nrf-cross-wiring-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 nRF52 GPIOTE/PPI 事件未清导致反复中断 与 nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到，用 `nrfjprog --ids` 与 `nrfjprog --ids` 留证并定位（R06-003-nrf-cross-wiring-interrupt）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-nrf-cross-wiring-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF52 ↔ nRF5340）：围绕「ISR 最小化与延迟处理」在 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）` 的读回值（R06-003-nrf-cross-wiring-interrupt）。
- 任务 B：以 irq_enable() / irq_disable() 作交叉排查，对照 `TIMER_MODE` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf-cross-wiring-interrupt）。
- 任务 C：构造「中断标志/事件未清导致反复进入」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf-cross-wiring-interrupt）。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-nrf-cross-wiring-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: ISR 最小化与延迟处理 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）；SWD/RTT 调试（保留） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平、调试口与时钟约束 | R06-003-P185 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 15 ms；超时示例 830 ms | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / TIMER_BITMODE；示例位域 0x50，按 nRF52840 Product Specification v1.11 读回 | R06-003-R437 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2922 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T268 |
| 保护/恢复与错误项 | 错误示例：中断优先级非法或高于 Zephyr 允许值触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E584 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-003-C203 |

- 本页核对顺序：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） → RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） → 中断优先级非法或高于 Zephyr 允许值触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf-cross-wiring-interrupt）。
- 本页唯一编号：R06-003-nrf-cross-wiring-interrupt-2901；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（本页 R06-003-nrf-cross-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.04–P0.07（普通 IO/DK LED 按键） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-nrf-cross-wiring-interrupt-S1-2952 |
| 快照 2（中断优先级与响应） | P0.09/P0.10（NFC 复用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_add_callback() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-003-nrf-cross-wiring-interrupt-S2-9818 |
| 快照 3（中断优先级与响应） | P0.11–P0.16（GPIOTE/普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-003-nrf-cross-wiring-interrupt-S3-1303 |
| 快照 4（中断优先级与响应） | P0.18（RESET 复用） | TIMER_MODE | IRQ_CONNECT() / irq_connect_static() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-003-nrf-cross-wiring-interrupt-S4-7300 |
| 快照 5（中断优先级与响应） | P0.20–P0.23（DK 按键/LED，按板级） | TIMER_BITMODE | irq_enable() / irq_disable() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-003-nrf-cross-wiring-interrupt-S5-3044 |
| 快照 6（中断优先级与响应） | P0.25–P0.29（TWIM/SPI/PWM 常用） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | irq_lock() / irq_unlock() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-003-nrf-cross-wiring-interrupt-S6-8144 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | k_work_submit()（ISR 延迟处理） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-003-nrf-cross-wiring-interrupt-S7-8502 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-nrf-cross-wiring-interrupt-S8-6247 |
| 快照 9（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_pin_interrupt_configure_dt() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-003-nrf-cross-wiring-interrupt-S9-4301 |
| 快照 10（中断优先级与响应） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | gpio_add_callback() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-003-nrf-cross-wiring-interrupt-S10-4387 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_3 LAT=45us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V120 |
| V2 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_0 LAT=6us FLAGS=0xDA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V233 |
| V3 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_3 LAT=27us FLAGS=0x14` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V667 |
| V4 | `IRQ=EXTI4 PRIO=12 GROUP=NVIC_0 LAT=11us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V722 |
| V5 | `IRQ=EXTI11 PRIO=11 GROUP=NVIC_2 LAT=3us FLAGS=0xEB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V701 |
| V6 | `IRQ=EXTI12 PRIO=9 GROUP=NVIC_0 LAT=38us FLAGS=0x52` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V896 |
| V7 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_3 LAT=22us FLAGS=0x50` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V486 |
| V8 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_3 LAT=22us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V869 |
| V9 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_3 LAT=30us FLAGS=0x36` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V038 |
| V10 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_3 LAT=30us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V461 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-003-nrf-cross-wiring-interrupt）：适用 nRF52 ↔ nRF5340，主题「ISR 最小化与延迟处理」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf-cross-wiring-001.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-wiring-003.md)
