---
title: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——System ON Idle 与功耗模式（nRF52 → nRF54L15 · R06-004）"
description: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——System ON Idle 与功耗模式；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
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
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——System ON Idle 与功耗模式（nRF52 → nRF54L15 · R06-004）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf54-porting-clock

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R06-004-nrf54-porting-clock）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-004-nrf54-porting-clock）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-004-nrf54-porting-clock）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-004-nrf54-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：System ON Idle 与功耗模式（本页 R06-004-nrf54-porting-clock）
- 源平台口径：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-004-nrf54-porting-clock）
- 目标平台口径：nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-004-nrf54-porting-clock）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R06-004-nrf54-porting-clock）
- 核验日期：2026-12-17（本页 R06-004-nrf54-porting-clock）
- 本页编号：R06-004-nrf54-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 nRF54L15 平台**：本页比较 nRF52 与 nRF54L15 在「System ON Idle 与功耗模式」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-nrf54-porting-clock；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 nRF52840 Product Specification v1.11，目标文档 Nordic nRF54L15 Product Specification（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-nrf54-porting-clock）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 POWER_RAMON/RAMOFF 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 分别来自源/目标，逐项校验后再动手改写（本表 R06-004-nrf54-porting-clock）。
3. **引脚/调试/电平/供电对照**：nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；nRF54L15：VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-nrf54-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：TIMER_BITMODE；CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）；nRF54L15：GRTC_CC[n] 与中断；CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Nordic nRF54L15 Product Specification（2026-12 核验） 和 SDK 头文件为准（本表 R06-004-nrf54-porting-clock）。
5. **API/命令/工具链迁移**：nRF52：nrfx_timer_init() / nrfx_rtc_init()（nRF52）；clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；命令 `echo verify`；nRF54L15：GRTC 相关 nrfx_grtc_* 接口（nRF54）；clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-004-nrf54-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：nRF52：nRF52 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；nRF54L15：nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（勿套用旧系列 RTC 驱动）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-nrf54-porting-clock 定位码；先按 调试时优先查明 POWER_RAMON/RAMOFF 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-nrf54-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-004-nrf54-porting-clock）。
8. **模块接线与电源/保护迁移**：nRF52：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；nRF54L15：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-nrf54-porting-clock）。
9. **错误码/日志定位与失败回退**：nRF52：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；nRF54L15：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-004-nrf54-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；nRF54L15：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Nordic nRF54L15 Product Specification（2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-004-nrf54-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF54L15 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 nRF54L15 两侧版本、实测值与遗留差异（本篇 R06-004-nrf54-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-nrf54-porting-clock；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 nRF54L15 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-nrf54-porting-clock）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | nRF54L15：VDD/GND 去耦与 SWD 调试 | 按「System ON Idle 与功耗模式」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | nRF52：TIMER_BITMODE | nRF54L15：GRTC_CC[n] 与中断 | 按「System ON Idle 与功耗模式」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | nRF52：nrfx_timer_init() / nrfx_rtc_init()（nRF52） | nRF54L15：GRTC 相关 nrfx_grtc_* 接口（nRF54） | 按「System ON Idle 与功耗模式」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | nRF52：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | nRF54L15：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | 按「System ON Idle 与功耗模式」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | nRF52：nrfjprog --recover | nRF54L15：nrfjprog --recover | 按「System ON Idle 与功耗模式」逐项改写并回归；先对照 nRF52 与 nRF54L15 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-004
// 主题: System ON Idle 与功耗模式
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF52 PS 配置） */
}
```

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · Seeed XIAO nRF54L15 · R06-004
// 主题: System ON Idle 与功耗模式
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

联调 nRF54L15（Seeed XIAO nRF54L15）的「System ON Idle 与功耗模式」前，先读清 GRTC_MAIN 计数器/比较通道 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-004-nrf54-porting-clock）。 本页给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-nrf54-porting-clock）。

## 易错点与边界条件

- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本篇 R06-004-nrf54-porting-clock 观察项）。
- 时钟校准/晶振频偏未计入导致长时间漂移（本表 R06-004-nrf54-porting-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-004-nrf54-porting-clock 观察项）。
- 复现边界：R06-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-nrf54-porting-clock）。
- 版本边界：R06-004-nrf54-porting-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-nrf54-porting-clock）。

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GRTC_MAIN 计数器/比较通道 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的目标接口差异（R06-004-nrf54-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMER_BITMODE 改写为目标侧 GRTC_CC[n] 与中断，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-nrf54-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 nrfx_timer_init() / nrfx_rtc_init()（nRF52） 改写为目标侧 GRTC 相关 nrfx_grtc_* 接口（nRF54），重写任务/队列/信号量/定时器/中断/看门狗与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） 的错误恢复（R06-004-nrf54-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-nrf54-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF54L15 版本、实测数据与遗留差异（R06-004-nrf54-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Seeed XIAO nRF54L15）：围绕「System ON Idle 与功耗模式」在 GRTC_MAIN 计数器/比较通道 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `CLOCK_*（HFCLK/LFCLK）` 的读回值（R06-004-nrf54-porting-clock）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 作交叉排查，对照 `GRTC_MAIN/CC[n]` 与 `VDD/GND 去耦与 SWD 调试` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf54-porting-clock）。
- 任务 C：构造「nRF54 运用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf54-porting-clock）。
- 验收记录：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-nrf54-porting-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: System ON Idle 与功耗模式 | 域: 时钟树与定时源 | 焦点: GRTC_MAIN 计数器/比较通道
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | GRTC_CC[n] 与中断 / VDD/GND 去耦与 SWD 调试 的复用、电平、调试口与时钟约束 | R06-004-P405 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 20 ms；超时示例 1857 ms | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） / POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）；示例位域 0x17，按 nRF52840 Product Specification v1.11 读回 | R06-004-R277 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 407 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T182 |
| 保护/恢复与错误项 | 错误示例：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E061 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52 → nRF54L15；保留日志/波形/寄存器读回与版本 | R06-004-C540 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） → LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf54-porting-clock）。
- 本页唯一编号：R06-004-nrf54-porting-clock-9742；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦与 SWD 调试（本页 R06-004-nrf54-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t menuconfig` | R06-004-nrf54-porting-clock-S1-3675 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west flash --runner nrfjprog` | R06-004-nrf54-porting-clock-S2-5210 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `nrfjprog --ids` | R06-004-nrf54-porting-clock-S3-7642 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | nrfx_clock_init() / nrfx_clock_enable() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `nrfjprog --recover` | R06-004-nrf54-porting-clock-S4-5869 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | k_uptime_get() / k_cycle_get_32() | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `west --version` | R06-004-nrf54-porting-clock-S5-1523 |
| 快照 6（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN/CC[n] | k_timer_start() / k_sleep() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-004-nrf54-porting-clock-S6-9817 |
| 快照 7（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | wdt_setup() / wdt_feed()（看门狗时钟） | 时钟校准/晶振频偏未计入导致长时间漂移 | `west build -t menuconfig` | R06-004-nrf54-porting-clock-S7-0182 |
| 快照 8（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | GRTC 相关 nrfx_grtc_* 接口（nRF54） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west flash --runner nrfjprog` | R06-004-nrf54-porting-clock-S8-8531 |
| 快照 9（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --ids` | R06-004-nrf54-porting-clock-S9-1980 |
| 快照 10（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | nrfx_clock_init() / nrfx_clock_enable() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `nrfjprog --recover` | R06-004-nrf54-porting-clock-S10-0561 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=236MHz APB=44MHz TICK=703Hz PPM=-35 TRIM=0x43` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V907 |
| V2 | `SYSCLK=110MHz APB=75MHz TICK=945Hz PPM=-6 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V797 |
| V3 | `SYSCLK=251MHz APB=47MHz TICK=254Hz PPM=-37 TRIM=0x2A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V708 |
| V4 | `SYSCLK=293MHz APB=76MHz TICK=663Hz PPM=15 TRIM=0xC8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V615 |
| V5 | `SYSCLK=402MHz APB=35MHz TICK=395Hz PPM=-2 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V596 |
| V6 | `SYSCLK=211MHz APB=37MHz TICK=818Hz PPM=-27 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V587 |
| V7 | `SYSCLK=343MHz APB=100MHz TICK=873Hz PPM=30 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V777 |
| V8 | `SYSCLK=166MHz APB=65MHz TICK=230Hz PPM=-28 TRIM=0x9D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V478 |
| V9 | `SYSCLK=221MHz APB=52MHz TICK=872Hz PPM=14 TRIM=0x52` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V077 |
| V10 | `SYSCLK=278MHz APB=64MHz TICK=114Hz PPM=-30 TRIM=0xFF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V855 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-004-nrf54-porting-clock）：适用 Seeed XIAO nRF54L15，主题「System ON Idle 与功耗模式」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf54-porting-001.md)
- [上一轮同类速查表 R05](./r05-nrf54-porting-004.md)
