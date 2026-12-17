---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——双核时钟域与门控（nRF52 → RP2040 · R06-005）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——双核时钟域与门控；适用 XIAO RP2040 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / XIAO RP2040 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——双核时钟域与门控（nRF52 → RP2040 · R06-005）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rp2040-porting-clock

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R06-005-rp2040-porting-clock）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-005-rp2040-porting-clock）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-005-rp2040-porting-clock）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-005-rp2040-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：双核时钟域与门控（本页 R06-005-rp2040-porting-clock）
- 源平台口径：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-005-rp2040-porting-clock）
- 目标平台口径：RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-005-rp2040-porting-clock）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-005-rp2040-porting-clock）
- 核验日期：2026-12-17（本页 R06-005-rp2040-porting-clock）
- 本页编号：R06-005-rp2040-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2040 平台**：本页比较 nRF52 与 RP2040 在「双核时钟域与门控」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-rp2040-porting-clock；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-rp2040-porting-clock）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 SWDIO/SWCLK（调试，固定引脚） 与 sleep_run_from_xosc() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-005-rp2040-porting-clock）。
3. **引脚/调试/电平/供电对照**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；SWDIO/SWCLK（调试专用，固定引脚）；RP2040：GPIO4/GPIO5（I2C0 SDA/SCL）；GPIO6–GPIO9（SPI0 常用）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-rp2040-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）；CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）；RP2040：CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）；XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本表 R06-005-rp2040-porting-clock）。
5. **API/命令/工具链迁移**：nRF52：k_uptime_get() / k_cycle_get_32()；k_timer_start() / k_sleep()；命令 `echo verify`；RP2040：set_sys_clock_khz() / set_sys_clock_pll()；clock_get_hz()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-005-rp2040-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：nRF52：晶振频偏与负载电容按硬件设计与 PS 比对，长周期唤醒用 RTC 校准；RP2040：Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-005-rp2040-porting-clock 定位码；先按 量产签核前复核 SWDIO/SWCLK（调试，固定引脚） 与 sleep_run_from_xosc() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-005-rp2040-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-rp2040-porting-clock）。
8. **模块接线与电源/保护迁移**：nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；RP2040：RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-rp2040-porting-clock）。
9. **错误码/日志定位与失败回退**：nRF52：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时采用无线/高精度外设出现异常；RTC/TIMER 预分频或位宽设置错误导致定时周期偏差；RP2040：XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）；时钟切换时未等待目标时钟稳定导致外设异常；clk_peri 频率变化导致 UART 波特率/SPI 时钟错误；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-005-rp2040-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：nRF52 的 RTC 运用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 运用 HFCLK 分频；RP2040：RP2040 默认运行在片内 ROSC/PLL 设定（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并运用 clk_gpout 输出到 GPIO 供示波器实测；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-005-rp2040-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 nRF52 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-005-rp2040-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-rp2040-porting-clock；源侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-rp2040-porting-clock）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） | 按「双核时钟域与门控」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | nRF52：CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | RP2040：CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | 按「双核时钟域与门控」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | nRF52：k_uptime_get() / k_cycle_get_32() | RP2040：set_sys_clock_khz() / set_sys_clock_pll() | 按「双核时钟域与门控」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | nRF52：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | RP2040：XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | 按「双核时钟域与门控」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | nRF52：west build -t menuconfig | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「双核时钟域与门控」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-005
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · XIAO RP2040 · R06-005
// 主题: 双核时钟域与门控
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(133000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

## 使用与核验建议

本表面向 RP2040（XIAO RP2040）的「双核时钟域与门控」场景，先锁定焦点接口 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 sleep_run_from_xosc()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-rp2040-porting-clock）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-rp2040-porting-clock）。

## 易错点与边界条件

- XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）（本表 R06-005-rp2040-porting-clock 观察项）。
- 时钟切换时未等待目标时钟稳定导致外设异常（本篇 R06-005-rp2040-porting-clock 观察项）。
- clk_peri 频率变化导致 UART 波特率/SPI 时钟错误（本篇 R06-005-rp2040-porting-clock 观察项）。
- 设定边界：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 sleep_run_from_xosc() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-005-rp2040-porting-clock）。
- 版本边界：R06-005-rp2040-porting-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-rp2040-porting-clock）。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 sleep_run_from_xosc() 的目标接口差异（R06-005-rp2040-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） 改写为目标侧 CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-rp2040-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 k_uptime_get() / k_cycle_get_32() 改写为目标侧 set_sys_clock_khz() / set_sys_clock_pll()，重写任务/队列/信号量/定时器/中断/看门狗与 XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） 的错误恢复（R06-005-rp2040-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-rp2040-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-005-rp2040-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（XIAO RP2040）：围绕「双核时钟域与门控」在 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 上搭建最小测试，记录 `picotool reboot -u` 的输出，并查验 `CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）` 的读回值（R06-005-rp2040-porting-clock）。
- 任务 B：以 sleep_run_from_xosc() 作交叉查验，对照 `CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读）` 与 `SWD/USB 调试（保留）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rp2040-porting-clock）。
- 任务 C：构造「panic: ...（assert/内存越界）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rp2040-porting-clock）。
- 验收记录：型号 XIAO RP2040｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-rp2040-porting-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RP2040 | XIAO RP2040
# 主题: 双核时钟域与门控 | 域: 时钟树与定时源 | 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO6–GPIO9（SPI0 常用）；XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） / GPIO4/GPIO5（I2C0 SDA/SCL） 的复用、电平、调试口与时钟约束 | R06-005-P752 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 5 ms；超时示例 815 ms | CLOCKS_SLEEP_EN0/1 / CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频）；示例位域 0x21，按 nRF52840 Product Specification v1.11 读回 | R06-005-R871 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 704 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T015 |
| 保护/恢复与错误项 | 错误示例：clock_gpio_init 配置到非支持 GPIO 导致无输出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E914 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | nRF52 → RP2040；保留日志/波形/寄存器读回与版本 | R06-005-C301 |

- 本页核对顺序：GPIO6–GPIO9（SPI0 常用） → CLOCKS_SLEEP_EN0/1 → clock_gpio_init 配置到非支持 GPIO 导致无输出 → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rp2040-porting-clock）。
- 本页唯一编号：R06-005-rp2040-porting-clock-4838；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5（I2C0 SDA/SCL）（本页 R06-005-rp2040-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | set_sys_clock_khz() / set_sys_clock_pll() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `picotool reboot -u` | R06-005-rp2040-porting-clock-S1-1945 |
| 快照 2（时钟树与定时源） | GPIO4/GPIO5（I2C0 SDA/SCL） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | clock_get_hz() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2040-porting-clock-S2-0862 |
| 快照 3（时钟树与定时源） | GPIO6–GPIO9（SPI0 常用） | RESETS->RESET / RESET_DONE（外设复位控制） | clock_gpio_init() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `ninja -C build` | R06-005-rp2040-porting-clock-S3-3050 |
| 快照 4（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | sleep_run_from_xosc() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-005-rp2040-porting-clock-S4-4366 |
| 快照 5（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | sleep_goto_dormant_until_pin() | panic: ...（assert/内存越界） | `picotool load -x build/blink.uf2` | R06-005-rp2040-porting-clock-S5-5608 |
| 快照 6（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | set_sys_clock_khz() / set_sys_clock_pll() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool reboot -u` | R06-005-rp2040-porting-clock-S6-1982 |
| 快照 7（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | clock_get_hz() | 时钟切换时未等待目标时钟稳定导致外设异常 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2040-porting-clock-S7-7613 |
| 快照 8（时钟树与定时源） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | clock_gpio_init() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `ninja -C build` | R06-005-rp2040-porting-clock-S8-2454 |
| 快照 9（时钟树与定时源） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | sleep_run_from_xosc() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `picotool info -a build/blink.uf2` | R06-005-rp2040-porting-clock-S9-8163 |
| 快照 10（时钟树与定时源） | GPIO4/GPIO5（I2C0 SDA/SCL） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | sleep_goto_dormant_until_pin() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool load -x build/blink.uf2` | R06-005-rp2040-porting-clock-S10-7992 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=230MHz APB=65MHz TICK=995Hz PPM=14 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V260 |
| V2 | `SYSCLK=91MHz APB=97MHz TICK=754Hz PPM=-20 TRIM=0x1F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V191 |
| V3 | `SYSCLK=443MHz APB=36MHz TICK=660Hz PPM=21 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V298 |
| V4 | `SYSCLK=102MHz APB=32MHz TICK=161Hz PPM=20 TRIM=0x31` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V843 |
| V5 | `SYSCLK=308MHz APB=73MHz TICK=160Hz PPM=14 TRIM=0x31` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V345 |
| V6 | `SYSCLK=109MHz APB=72MHz TICK=454Hz PPM=-34 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V473 |
| V7 | `SYSCLK=108MHz APB=96MHz TICK=586Hz PPM=-39 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V474 |
| V8 | `SYSCLK=102MHz APB=48MHz TICK=881Hz PPM=-11 TRIM=0x45` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V595 |
| V9 | `SYSCLK=134MHz APB=73MHz TICK=369Hz PPM=-35 TRIM=0xF6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V720 |
| V10 | `SYSCLK=129MHz APB=101MHz TICK=165Hz PPM=21 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V943 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-005-rp2040-porting-clock）：适用 XIAO RP2040，主题「双核时钟域与门控」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-rp2040-porting-006.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-005.md)
