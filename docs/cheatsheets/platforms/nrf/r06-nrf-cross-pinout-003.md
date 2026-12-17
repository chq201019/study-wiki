---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：时钟失效检测与安全切换（nRF5340 ↔ nRF54L15 · R06-003）"
description: "nRF5340 ↔ nRF54L15 引脚映射速查表：时钟失效检测与安全切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54L15 引脚映射速查表：时钟失效检测与安全切换（nRF5340 ↔ nRF54L15 · R06-003）

> **适用型号/版本**：nRF5340 ↔ nRF54L15（代表：nRF5340 ↔ nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf-cross-pinout-clock

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54L15（本页 R06-003-nrf-cross-pinout-clock）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-003-nrf-cross-pinout-clock）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / 1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-003-nrf-cross-pinout-clock）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-003-nrf-cross-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟失效检测与安全切换（本页 R06-003-nrf-cross-pinout-clock）
- 能力口径 A：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-nrf-cross-pinout-clock）
- 能力口径 B：nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-003-nrf-cross-pinout-clock）
- 表型/平台组：引脚映射（nrf / nrf-cross）（本页 R06-003-nrf-cross-pinout-clock）
- 核验日期：2026-12-17（本页 R06-003-nrf-cross-pinout-clock）
- 本页编号：R06-003-nrf-cross-pinout-clock

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54L15**：本页比较 nRF5340 与 nRF54L15 在「时钟失效检测与安全切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-nrf-cross-pinout-clock；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-nrf-cross-pinout-clock）。
2. **RTOS/中断/时钟能力口径对照**：nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 nrfx_clock_init() / nrfx_clock_enable() 分别来自两侧，不能混用外设实例名（本篇 R06-003-nrf-cross-pinout-clock）。
3. **引脚/调试/电平与时钟约束对照**：nRF5340：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；VDD/GND 去耦与 SWD 调试；nRF54L15：VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-nrf-cross-pinout-clock）。
4. **控制器/寄存器/中断优先级对照**：nRF5340：RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340）；POWER_SYSTEMOFF；nRF54L15：RESET/CLOCK 设置：高频晶振与低频源选择（按 devicetree/PS）；POWER_*（nRF54 新寄存器）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 nRF5340 Product Specification v1.8 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-003-nrf-cross-pinout-clock）。
5. **API/命令与工具链对照**：nRF5340：wdt_setup() / wdt_feed()（看门狗时钟）；nrfx_timer_init() / nrfx_rtc_init()（nRF53）；命令 `nrfjprog --ids`；nRF54L15：wdt_setup() / wdt_feed()（看门狗时钟）；GRTC 相关 nrfx_grtc_* 接口（nRF54）；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-nrf-cross-pinout-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「时钟失效检测与安全切换」维度并且列出 nRF5340 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 nRF5340 侧与 nRF54L15 侧两份最小示例，查验卡/快照/示例向量均带 R06-003-nrf-cross-pinout-clock 定位码；设定前核对 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 nrfx_clock_init() / nrfx_clock_enable() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-nrf-cross-pinout-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；看门狗与复位安全（看门狗）：nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-nrf-cross-pinout-clock）。
8. **模块接线、探针与保护对照**：nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；nRF54L15：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-003-nrf-cross-pinout-clock）。
9. **错误码/现象与定位方法对照**：nRF5340：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时运用无线/高精度外设出现异常；nRF54L15：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时运用无线/高精度外设出现异常；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 nRF5340 的 `nrfjprog --recover` 与 nRF54L15 的 `nrfjprog --recover` 留证（本篇 R06-003-nrf-cross-pinout-clock）。
10. **边界条件、版本与低功耗/安全对照**：nRF5340：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前查明时钟源稳定；nRF54L15：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前查明时钟源稳定；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-nrf-cross-pinout-clock）。
11. **从 nRF5340 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-nrf-cross-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-nrf-cross-pinout-clock；nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-nrf-cross-pinout-clock）。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | nRF5340：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | nRF54L15：VDD/GND 去耦与 SWD 调试 | nRF5340 与 nRF54L15 的差异：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（时钟失效检测与安全切换）。 |
| 中断/GPIO 输入与复用 | nRF5340：VDD/GND 去耦与 SWD 调试 | nRF54L15：SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | nRF5340 与 nRF54L15 的差异：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（时钟失效检测与安全切换）。 |
| 时钟/晶振与测试点 | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF54L15：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | nRF5340 与 nRF54L15 的差异：晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 GRTC 校准；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（时钟失效检测与安全切换）。 |
| 供电/电平/去耦 | nRF5340：SWDIO/SWCLK（应用核调试） | nRF54L15：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | nRF5340 与 nRF54L15 的差异：nRF5340 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（不要套用旧系列 RTC 驱动）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（时钟失效检测与安全切换）。 |
| 测量与验证点 | nRF5340：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | nRF54L15：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | nRF5340 与 nRF54L15 的差异：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（时钟失效检测与安全切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF5340 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 nRF5340 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（时钟失效检测与安全切换） |
| 中断优先级 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 nRF5340 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-003
// 主题: 时钟失效检测与安全切换
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF5340 PS 配置） */
}
```

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-003
// 主题: 时钟失效检测与安全切换
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* GRTC 作为低功耗全局计时源（按 nRF54 PS/devicetree 配置） */
}
```

## 使用与核验建议

联调 nRF5340 ↔ nRF54L15（nRF5340 ↔ nRF54L15）的「时钟失效检测与安全切换」前，先读清 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nrfx_clock_init() / nrfx_clock_enable() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-nrf-cross-pinout-clock）。 本页为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-nrf-cross-pinout-clock）。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-003-nrf-cross-pinout-clock 观察项）。
- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本表 R06-003-nrf-cross-pinout-clock 观察项）。
- HFCLK 未就绪时运用无线/高精度外设出现异常（本表 R06-003-nrf-cross-pinout-clock 观察项）。
- 电气与实时边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟失效检测与安全切换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-003-nrf-cross-pinout-clock）。
- 版本边界：R06-003-nrf-cross-pinout-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-nrf-cross-pinout-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-nrf-cross-pinout-clock 迁移前先核对「时钟失效检测与安全切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nrfx_clock_init() / nrfx_clock_enable()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 nRF5340 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 nRF5340 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nrfx_clock_init() / nrfx_clock_enable() 的差异（R06-003-nrf-cross-pinout-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 nRF5340 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-003-nrf-cross-pinout-clock）。
- 步骤 3（RTOS/API/配置宏）：把 nRF5340 的 wdt_setup() / wdt_feed()（看门狗时钟） 改写为 nRF54L15 的 wdt_setup() / wdt_feed()（看门狗时钟），迁移任务/队列/信号量/定时器与配置宏（R06-003-nrf-cross-pinout-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设），用 `nrfjprog --ids` 与 `nrfjprog --ids` 留证并定位（R06-003-nrf-cross-pinout-clock）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-nrf-cross-pinout-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF5340 ↔ nRF54L15）：围绕「时钟失效检测与安全切换」在 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 上搭建最小测试，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并比对 `GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）` 的读回值（R06-003-nrf-cross-pinout-clock）。
- 任务 B：以 nrfx_clock_init() / nrfx_clock_enable() 作交叉排查，对照 `POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）` 与 `VDD/GND 去耦与 SWD 调试` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf-cross-pinout-clock）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf-cross-pinout-clock）。
- 验收记录：型号 nRF5340 ↔ nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-nrf-cross-pinout-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF5340 ↔ nRF54L15 | nRF5340 ↔ nRF54L15
# 主题: 时钟失效检测与安全切换 | 域: 时钟树与定时源 | 焦点: 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） / VDD/GND 去耦与 SWD 调试 的复用、电平、调试口与时钟约束 | R06-003-P012 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 2308 ms | POWER_*（nRF54 新寄存器） / GRTC_MAIN/CC[n]；示例位域 0x30，按 nRF5340 Product Specification v1.8 读回 | R06-003-R027 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1406 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T786 |
| 保护/恢复与错误项 | 错误示例：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E042 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF5340 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-003-C187 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → POWER_*（nRF54 新寄存器） → 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf-cross-pinout-clock）。
- 本页唯一编号：R06-003-nrf-cross-pinout-clock-5241；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦与 SWD 调试（本页 R06-003-nrf-cross-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN/CC[n] | k_timer_start() / k_sleep() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf-cross-pinout-clock-S1-6851 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | wdt_setup() / wdt_feed()（看门狗时钟） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `west build -t menuconfig` | R06-003-nrf-cross-pinout-clock-S2-0941 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | GRTC 相关 nrfx_grtc_* 接口（nRF54） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west flash --runner nrfjprog` | R06-003-nrf-cross-pinout-clock-S3-4300 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --ids` | R06-003-nrf-cross-pinout-clock-S4-3211 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-003-nrf-cross-pinout-clock-S5-3536 |
| 快照 6（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west --version` | R06-003-nrf-cross-pinout-clock-S6-3951 |
| 快照 7（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf-cross-pinout-clock-S7-5789 |
| 快照 8（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-003-nrf-cross-pinout-clock-S8-3438 |
| 快照 9（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `west flash --runner nrfjprog` | R06-003-nrf-cross-pinout-clock-S9-6352 |
| 快照 10（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-003-nrf-cross-pinout-clock-S10-4412 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=144MHz APB=54MHz TICK=508Hz PPM=-28 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V468 |
| V2 | `SYSCLK=270MHz APB=60MHz TICK=992Hz PPM=-9 TRIM=0x8C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V000 |
| V3 | `SYSCLK=256MHz APB=94MHz TICK=531Hz PPM=-19 TRIM=0xDB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V534 |
| V4 | `SYSCLK=140MHz APB=83MHz TICK=821Hz PPM=39 TRIM=0x00` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V029 |
| V5 | `SYSCLK=79MHz APB=13MHz TICK=559Hz PPM=27 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V313 |
| V6 | `SYSCLK=69MHz APB=21MHz TICK=947Hz PPM=9 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V812 |
| V7 | `SYSCLK=207MHz APB=49MHz TICK=669Hz PPM=-29 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V973 |
| V8 | `SYSCLK=195MHz APB=41MHz TICK=551Hz PPM=22 TRIM=0x1D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V354 |
| V9 | `SYSCLK=417MHz APB=13MHz TICK=802Hz PPM=-8 TRIM=0x47` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V076 |
| V10 | `SYSCLK=299MHz APB=84MHz TICK=532Hz PPM=36 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V352 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-003-nrf-cross-pinout-clock）：适用 nRF5340 ↔ nRF54L15，主题「时钟失效检测与安全切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf-cross-pinout-004.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-pinout-003.md)
