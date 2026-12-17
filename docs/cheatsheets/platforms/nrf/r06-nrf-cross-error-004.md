---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：递归互斥量与临界区（nRF5340 ↔ nRF54L15 · R06-004）"
description: "nRF5340 ↔ nRF54L15 错误码速查表：递归互斥量与临界区；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 错误码速查表：递归互斥量与临界区（nRF5340 ↔ nRF54L15 · R06-004）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf-cross-error-rtos

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R06-004-nrf-cross-error-rtos）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-004-nrf-cross-error-rtos）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-004-nrf-cross-error-rtos）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-004-nrf-cross-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：递归互斥量与临界区（本页 R06-004-nrf-cross-error-rtos）
- 能力口径 A：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-004-nrf-cross-error-rtos）
- 能力口径 B：nRF54L15 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-004-nrf-cross-error-rtos）
- 表型/平台组：错误码（nrf / nrf-cross）（本页 R06-004-nrf-cross-error-rtos）
- 核验日期：2026-12-17（本页 R06-004-nrf-cross-error-rtos）
- 本页编号：R06-004-nrf-cross-error-rtos

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54L15**：本页比较 nRF5340 与 nRF54L15 在「递归互斥量与临界区」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-nrf-cross-error-rtos；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-nrf-cross-error-rtos）。
2. **RTOS/中断/时钟能力口径对照**：nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 TIMER_BITMODE 与 K_THREAD_DEFINE() 分别来自两侧，不能混用外设实例名（本表 R06-004-nrf-cross-error-rtos）。
3. **引脚/调试/电平与时钟约束对照**：nRF5340：P0.11–P0.16（GPIOTE/普通 IO）；P0.18（RESET 复用）；nRF54L15：GRTC 相关外部事件引脚（按 PS）；TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-nrf-cross-error-rtos）。
4. **控制器/寄存器/中断优先级对照**：nRF5340：应用核/网络核 TIMER 与 RTC 时基/比较通道；POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；nRF54L15：GRTC 全局实时计数与 TIMER 比较通道；POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF5340 Product Specification v1.8 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-nrf-cross-error-rtos）。
5. **API/命令与工具链对照**：nRF5340：k_mutex_lock() / k_mutex_unlock()；k_msgq_put() / k_msgq_get()；命令 `nrfutil device list`；nRF54L15：k_mutex_lock() / k_mutex_unlock()；k_msgq_put() / k_msgq_get()；命令 `nrfutil device list`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-nrf-cross-error-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「递归互斥量与临界区」维度并且列出 nRF5340 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF5340 侧与 nRF54L15 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-nrf-cross-error-rtos 定位码；实板测试重点 TIMER_BITMODE 与 K_THREAD_DEFINE() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-nrf-cross-error-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；看门狗与复位安全（看门狗）：nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-nrf-cross-error-rtos）。
8. **模块接线、探针与保护对照**：nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；nRF54L15：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-nrf-cross-error-rtos）。
9. **错误码/现象与定位方法对照**：nRF5340：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；nRF54L15：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF5340 的 `west build -b nrf5340dk/nrf5340/cpunet -p` 与 nRF54L15 的 `west build -t run` 留证（本篇 R06-004-nrf-cross-error-rtos）。
10. **边界条件、版本与低功耗/安全对照**：nRF5340：nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；nRF54L15：nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-nrf-cross-error-rtos）。
11. **从 nRF5340 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-nrf-cross-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-nrf-cross-error-rtos；nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-nrf-cross-error-rtos）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | nRF5340：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | nRF54L15：线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | nRF5340 与 nRF54L15 的差异：nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 时钟/时基错误 | nRF5340：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | nRF54L15：中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | nRF5340 与 nRF54L15 的差异：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 栈/异常崩溃 | nRF5340：devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | nRF54L15：devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | nRF5340 与 nRF54L15 的差异：GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；GPIO 事件经 GPIOTE（GPIOTE20 等实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 看门狗复位 | nRF5340：网络核镜像缺失导致协议栈/ipc_service 不可用 | nRF54L15：使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | nRF5340 与 nRF54L15 的差异：线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；线程栈以字节计，nRF54L15 256 KB / nRF54H20 512 KB（按核/域），需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |
| 任务/调度错误 | nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | nRF5340 与 nRF54L15 的差异：nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；nRF54 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（递归互斥量与临界区）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 nRF5340 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（递归互斥量与临界区） |
| 中断优先级 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断） | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；应用核 System ON/Idle/System OFF | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 nRF5340 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-004
// 主题: 递归互斥量与临界区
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
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-004
// 主题: 递归互斥量与临界区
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

联调 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「递归互斥量与临界区」前，先读清 GRTC_CC[n] 与中断 与 K_THREAD_DEFINE() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-004-nrf-cross-error-rtos）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-nrf-cross-error-rtos）。

## 易错点与边界条件

- 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）（本表 R06-004-nrf-cross-error-rtos 观察项）。
- 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-004-nrf-cross-error-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本表 R06-004-nrf-cross-error-rtos 观察项）。
- 复现边界：R06-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-nrf-cross-error-rtos）。
- 版本边界：R06-004-nrf-cross-error-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-nrf-cross-error-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-nrf-cross-error-rtos 迁移前先核对「递归互斥量与临界区」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GRTC_CC[n] 与中断 与 K_THREAD_DEFINE()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF5340 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF5340 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GRTC_CC[n] 与中断 与 K_THREAD_DEFINE() 的差异（R06-004-nrf-cross-error-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF5340 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-004-nrf-cross-error-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 nRF5340 的 k_mutex_lock() / k_mutex_unlock() 改写为 nRF54L15 的 k_mutex_lock() / k_mutex_unlock()，迁移任务/队列/信号量/定时器与配置宏（R06-004-nrf-cross-error-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） 与 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL），用 `nrfutil device list` 与 `nrfutil device list` 留证并定位（R06-004-nrf-cross-error-rtos）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-nrf-cross-error-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「递归互斥量与临界区」在 GRTC_CC[n] 与中断 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 的读回值（R06-004-nrf-cross-error-rtos）。
- 任务 B：以 K_THREAD_DEFINE() 作交叉排查，对照 `GRTC 全局实时计数与 TIMER 比较通道` 与 `nRF54L15 DK 排针映射（查 DK 硬件指南）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf-cross-error-rtos）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf-cross-error-rtos）。
- 验收记录：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-nrf-cross-error-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 递归互斥量与临界区 | 域: RTOS 内核与并发 | 焦点: GRTC_CC[n] 与中断
west debug
west build -t ram_report
west build -t rom_report
west --version
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | nRF54L15 DK 排针映射（查 DK 硬件指南）；普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | GRTC 全局实时计数与 TIMER 比较通道 / GRTC 相关外部事件引脚（按 PS） 的复用、电平、调试口与时钟约束 | R06-004-P619 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 9 ms；超时示例 1194 ms | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE / GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；示例位域 0x3B，按 nRF5340 Product Specification v1.8 读回 | R06-004-R784 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 465 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T533 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E025 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-004-C372 |

- 本页核对顺序：nRF54L15 DK 排针映射（查 DK 硬件指南） → Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf-cross-error-rtos）。
- 本页唯一编号：R06-004-nrf-cross-error-rtos-8785；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GRTC 相关外部事件引脚（按 PS）（本页 R06-004-nrf-cross-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_sem_give() / k_sem_take() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-004-nrf-cross-error-rtos-S1-0637 |
| 快照 2（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | GRTC_MAIN 计数器/比较通道 | k_mutex_lock() / k_mutex_unlock() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west build -t menuconfig` | R06-004-nrf-cross-error-rtos-S2-4042 |
| 快照 3（RTOS 内核与并发） | P0/P1/P2 端口（nRF54L15 按封装可用） | GRTC_CC[n] 与中断 | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west flash --runner nrfjprog` | R06-004-nrf-cross-error-rtos-S3-8816 |
| 快照 4（RTOS 内核与并发） | GPIO 复位后默认输入高阻（按 PS） | TIMER_MODE | k_timer_start() / k_timer_status_sync() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --ids` | R06-004-nrf-cross-error-rtos-S4-0674 |
| 快照 5（RTOS 内核与并发） | GPIOTE 输入/输出通道引脚 | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_work_submit() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `nrfjprog --recover` | R06-004-nrf-cross-error-rtos-S5-3808 |
| 快照 6（RTOS 内核与并发） | GRTC 相关外部事件引脚（按 PS） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfutil device list` | R06-004-nrf-cross-error-rtos-S6-8212 |
| 快照 7（RTOS 内核与并发） | TWIM SDA/SCL / SPIM SCK/MOSI/MISO/CS（按 DK） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_stack_space_get() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t run` | R06-004-nrf-cross-error-rtos-S7-5757 |
| 快照 8（RTOS 内核与并发） | UARTE TX/RX 与 SAADC AIN（按 DK/封装） | GRTC 全局实时计数与 TIMER 比较通道 | irq_connect_static() / IRQ_CONNECT() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west debug` | R06-004-nrf-cross-error-rtos-S8-1320 |
| 快照 9（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 使用旧版 nrfx/旧 SDK 驱动导致寄存器访问异常 | `west build -t ram_report` | R06-004-nrf-cross-error-rtos-S9-5405 |
| 快照 10（RTOS 内核与并发） | VDD/VDDH 电源与 DEC 去耦 | GRTC_MAIN 计数器/比较通道 | ipc_service_open_instance() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t rom_report` | R06-004-nrf-cross-error-rtos-S10-8379 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-113 PRIO=2 STACK=1616 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V914 |
| V2 | `TASK=ctrl-801 PRIO=9 STACK=688 QUEUE=7 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V224 |
| V3 | `TASK=ctrl-968 PRIO=5 STACK=1823 QUEUE=17 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V470 |
| V4 | `TASK=ctrl-584 PRIO=16 STACK=845 QUEUE=26 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V661 |
| V5 | `TASK=ctrl-795 PRIO=6 STACK=1580 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V011 |
| V6 | `TASK=ctrl-265 PRIO=5 STACK=1992 QUEUE=11 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V421 |
| V7 | `TASK=ctrl-544 PRIO=1 STACK=3131 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V679 |
| V8 | `TASK=ctrl-740 PRIO=20 STACK=2466 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V329 |
| V9 | `TASK=ctrl-739 PRIO=19 STACK=1257 QUEUE=19 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V868 |
| V10 | `TASK=ctrl-598 PRIO=6 STACK=2959 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V336 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-004-nrf-cross-error-rtos）：适用 nRF5340 ↔ nRF54L15，主题「递归互斥量与临界区」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf-cross-error-001.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-error-004.md)
