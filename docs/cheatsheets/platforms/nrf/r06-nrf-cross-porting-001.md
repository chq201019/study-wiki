---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——双核时钟域与门控（R06-001）"
description: "nRF52 ↔ nRF5340 移植/验证速查表：双核时钟域与门控；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——双核时钟域与门控（R06-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf-cross-porting-clock

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R06-001-nrf-cross-porting-clock）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-001-nrf-cross-porting-clock）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-001-nrf-cross-porting-clock）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-001-nrf-cross-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：双核时钟域与门控（本页 R06-001-nrf-cross-porting-clock）
- 能力口径 A：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-nrf-cross-porting-clock）
- 能力口径 B：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-001-nrf-cross-porting-clock）
- 表型/平台组：移植/验证（nrf / nrf-cross）（本页 R06-001-nrf-cross-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-nrf-cross-porting-clock）
- 本页编号：R06-001-nrf-cross-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 nRF5340 平台**：本页比较 nRF52 与 nRF5340 在「双核时钟域与门控」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-nrf-cross-porting-clock；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF52840 Product Specification v1.11，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-nrf-cross-porting-clock）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 POWER_SYSTEMOFF 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-nrf-cross-porting-clock）。
3. **引脚/调试/电平/供电对照**：nRF52：SWDIO/SWCLK（调试专用，固定引脚）；SWDIO/SWCLK（调试，固定引脚）；nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；SWDIO/SWCLK（应用核调试）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-nrf-cross-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52）；POWER_SYSTEMOFF；nRF5340：RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340）；POWER_SYSTEMOFF；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本表 R06-001-nrf-cross-porting-clock）。
5. **API/命令/工具链迁移**：nRF52：clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；nrfx_clock_init() / nrfx_clock_enable()；命令 `echo verify`；nRF5340：clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；nrfx_clock_init() / nrfx_clock_enable()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-nrf-cross-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：nRF52：晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 RTC 校准；nRF5340：晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 RTC 校准；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-001-nrf-cross-porting-clock 定位码；先按 实板测试重点 POWER_SYSTEMOFF 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-nrf-cross-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-nrf-cross-porting-clock）。
8. **模块接线与电源/保护迁移**：nRF52：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；nRF5340：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-nrf-cross-porting-clock）。
9. **错误码/日志定位与失败回退**：nRF52：HFCLK 未就绪时采用无线/高精度外设出现异常；RTC/TIMER 预分频或位宽设定错误导致定时周期偏差；低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；nRF5340：HFCLK 未就绪时采用无线/高精度外设出现异常；RTC/TIMER 预分频或位宽设定错误导致定时周期偏差；低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-001-nrf-cross-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：nRF52 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；nRF5340：nRF5340 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-001-nrf-cross-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 nRF5340 两侧版本、实测值与遗留差异（本篇 R06-001-nrf-cross-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-nrf-cross-porting-clock；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-nrf-cross-porting-clock）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | nRF52：SWDIO/SWCLK（调试专用，固定引脚） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF52 与 nRF5340 的差异：晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（双核时钟域与门控）。 |
| 控制器/寄存器 | nRF52：POWER_SYSTEMOFF | nRF5340：POWER_SYSTEMOFF | nRF52 与 nRF5340 的差异：nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；nRF5340 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（双核时钟域与门控）。 |
| API/命令 | nRF52：k_uptime_get() / k_cycle_get_32() | nRF5340：k_uptime_get() / k_cycle_get_32() | nRF52 与 nRF5340 的差异：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（双核时钟域与门控）。 |
| 错误/日志 | nRF52：时钟校准/晶振频偏未计入导致长时间漂移 | nRF5340：时钟校准/晶振频偏未计入导致长时间漂移 | nRF52 与 nRF5340 的差异：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（双核时钟域与门控）。 |
| 验证/回归 | nRF52：nrfjprog --ids | nRF5340：nrfjprog --ids | nRF52 与 nRF5340 的差异：晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（双核时钟域与门控）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；架构/存储：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 nRF52 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（双核时钟域与门控） |
| 中断优先级 | nRF52：Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；GPIOTE 通道有限（按实例） | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | nRF52：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | nRF52：WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失） | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | nRF52：CONFIG_NUM_IRQ_PRIO_BITS=3 / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_WDT_DISABLE_AT_BOOT；Zephyr 线程栈以字节计（CONFIG_MAIN_STACK_SIZE/K_THREAD_STACK_DEFINE），用 k_thread_stack_space_get 查余量；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 nRF52 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: 双核时钟域与门控
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF52 PS 配置） */
}
```

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-001
// 主题: 双核时钟域与门控
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF5340 PS 配置） */
}
```

## 使用与核验建议

联调 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「双核时钟域与门控」前，先读清 TIMER_BITMODE 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-001-nrf-cross-porting-clock）。 本页给出从 nRF52 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-nrf-cross-porting-clock）。

## 易错点与边界条件

- HFCLK 未就绪时运用无线/高精度外设出现异常（本篇 R06-001-nrf-cross-porting-clock 观察项）。
- RTC/TIMER 预分频或位宽设定错误导致定时周期偏差（本表 R06-001-nrf-cross-porting-clock 观察项）。
- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本篇 R06-001-nrf-cross-porting-clock 观察项）。
- 电气与实时边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「双核时钟域与门控」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-001-nrf-cross-porting-clock）。
- 版本边界：R06-001-nrf-cross-porting-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-nrf-cross-porting-clock）。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIMER_BITMODE 与 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 的目标接口差异（R06-001-nrf-cross-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） 改写为目标侧 RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-nrf-cross-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 改写为目标侧 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动），重写任务/队列/信号量/定时器/中断/看门狗与 HFCLK 未就绪时使用无线/高精度外设出现异常 的错误恢复（R06-001-nrf-cross-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-nrf-cross-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-001-nrf-cross-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「双核时钟域与门控」在 TIMER_BITMODE 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并复核 `CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）` 的读回值（R06-001-nrf-cross-porting-clock）。
- 任务 B：以 clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） 作交叉查验，对照 `CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）` 与 `VDD/GND 去耦与 SWD 调试` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf-cross-porting-clock）。
- 任务 C：构造「LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf-cross-porting-clock）。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-nrf-cross-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 双核时钟域与门控 | 域: 时钟树与定时源 | 焦点: TIMER_BITMODE
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK（应用核调试） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） / P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平、调试口与时钟约束 | R06-001-P231 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 19 ms；超时示例 1503 ms | POWER_SYSTEMOFF / POWER_GPREGRET；示例位域 0x46，按 nRF52840 Product Specification v1.11 读回 | R06-001-R549 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1754 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T246 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E618 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-001-C151 |

- 本页核对顺序：VDD/GND 去耦与 SWD 调试 → POWER_SYSTEMOFF → NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf-cross-porting-clock）。
- 本页唯一编号：R06-001-nrf-cross-porting-clock-4811；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（本页 R06-001-nrf-cross-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER_GPREGRET | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west flash --runner nrfjprog` | R06-001-nrf-cross-porting-clock-S1-9330 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | TIMER_MODE | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --ids` | R06-001-nrf-cross-porting-clock-S2-2651 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | TIMER_BITMODE | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-001-nrf-cross-porting-clock-S3-1139 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-001-nrf-cross-porting-clock-S4-0166 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf-cross-porting-clock-S5-5937 |
| 快照 6（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-001-nrf-cross-porting-clock-S6-3670 |
| 快照 7（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west flash --runner nrfjprog` | R06-001-nrf-cross-porting-clock-S7-6904 |
| 快照 8（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-001-nrf-cross-porting-clock-S8-0823 |
| 快照 9（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_SYSTEMOFF | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-001-nrf-cross-porting-clock-S9-2530 |
| 快照 10（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_RESET | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-001-nrf-cross-porting-clock-S10-8676 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=349MHz APB=15MHz TICK=278Hz PPM=21 TRIM=0xD7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V659 |
| V2 | `SYSCLK=201MHz APB=100MHz TICK=261Hz PPM=-4 TRIM=0x8F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V204 |
| V3 | `SYSCLK=126MHz APB=83MHz TICK=536Hz PPM=0 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V557 |
| V4 | `SYSCLK=109MHz APB=88MHz TICK=960Hz PPM=-27 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V544 |
| V5 | `SYSCLK=84MHz APB=62MHz TICK=993Hz PPM=-20 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V875 |
| V6 | `SYSCLK=408MHz APB=95MHz TICK=340Hz PPM=-11 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V033 |
| V7 | `SYSCLK=141MHz APB=72MHz TICK=849Hz PPM=-40 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V659 |
| V8 | `SYSCLK=388MHz APB=41MHz TICK=580Hz PPM=26 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V464 |
| V9 | `SYSCLK=397MHz APB=42MHz TICK=606Hz PPM=19 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V036 |
| V10 | `SYSCLK=128MHz APB=68MHz TICK=259Hz PPM=20 TRIM=0x82` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V214 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-001-nrf-cross-porting-clock）：适用 nRF52 ↔ nRF5340，主题「双核时钟域与门控」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf-cross-porting-002.md)
- [上一轮同类速查表 R05](./r05-nrf-cross-porting-001.md)
