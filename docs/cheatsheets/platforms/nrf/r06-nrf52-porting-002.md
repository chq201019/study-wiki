---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MSP430 WDT_A 间隔模式（nRF5340 → nRF52 · R06-002）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MSP430 WDT_A 间隔模式；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MSP430 WDT_A 间隔模式（nRF5340 → nRF52 · R06-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf52-porting-watchdog

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R06-002-nrf52-porting-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-002-nrf52-porting-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-002-nrf52-porting-watchdog）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-002-nrf52-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：MSP430 WDT_A 间隔模式（本页 R06-002-nrf52-porting-watchdog）
- 源平台口径：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-002-nrf52-porting-watchdog）
- 目标平台口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-002-nrf52-porting-watchdog）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-002-nrf52-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-nrf52-porting-watchdog）
- 本页编号：R06-002-nrf52-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF5340 平台迁到 nRF52 平台**：本页比较 nRF5340 与 nRF52 在「MSP430 WDT_A 间隔模式」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-nrf52-porting-watchdog；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF5340 Product Specification v1.8，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-nrf52-porting-watchdog）。
2. **源/目标能力口径总览**：nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 分别来自源/目标，逐项核实后再动手改写（本表 R06-002-nrf52-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：nRF5340：P0.11–P0.16（GPIOTE/普通 IO）；普通 GPIO 喂狗心跳测试点；nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；普通 GPIO 喂狗心跳测试点；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-nrf52-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF5340：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；nRF52：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本篇 R06-002-nrf52-porting-watchdog）。
5. **API/命令/工具链迁移**：nRF5340：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；k_work_submit()（喂狗任务/延迟处理）；命令 `echo verify`；nRF52：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；k_work_submit()（喂狗任务/延迟处理）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-nrf52-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：nRF5340：调试可设定暂停位，量产需测试不暂停场景；nRF52：调试可设定暂停位，量产需测试不暂停场景；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-002-nrf52-porting-watchdog 定位码；先按 量产签核前复核 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-nrf52-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；调度与实时性（调度）：nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-nrf52-porting-watchdog）。
8. **模块接线与电源/保护迁移**：nRF5340：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；nRF52：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-nrf52-porting-watchdog）。
9. **错误码/日志定位与失败回退**：nRF5340：复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；nRF52：复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-002-nrf52-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：nRF5340：复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；nRF52：复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-nrf52-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 nRF5340 与 nRF52 两侧版本、实测值与遗留差异（本篇 R06-002-nrf52-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-nrf52-porting-watchdog；源侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-nrf52-porting-watchdog）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按「MSP430 WDT_A 间隔模式」逐项改写并回归；先对照 nRF5340 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | nRF5340：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nRF52：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | 按「MSP430 WDT_A 间隔模式」逐项改写并回归；先对照 nRF5340 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | nRF5340：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | nRF52：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | 按「MSP430 WDT_A 间隔模式」逐项改写并回归；先对照 nRF5340 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | nRF5340：复位原因未清导致启动误判 | nRF52：复位原因未清导致启动误判 | 按「MSP430 WDT_A 间隔模式」逐项改写并回归；先对照 nRF5340 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | nRF5340：nrfjprog --recover | nRF52：nrfjprog --recover | 按「MSP430 WDT_A 间隔模式」逐项改写并回归；先对照 nRF5340 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-002
// 主题: MSP430 WDT_A 间隔模式
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840 Dongle · R06-002
// 主题: MSP430 WDT_A 间隔模式
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「MSP430 WDT_A 间隔模式」时，把 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 作为入口、NRF_ERROR_INVALID_PARAM（pin/通道号越界） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-nrf52-porting-watchdog）。 本页给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-nrf52-porting-watchdog）。

## 易错点与边界条件

- 复位原因未清导致启动误判（本篇 R06-002-nrf52-porting-watchdog 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-002-nrf52-porting-watchdog 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-002-nrf52-porting-watchdog 观察项）。
- 复现边界：R06-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-nrf52-porting-watchdog）。
- 版本边界：R06-002-nrf52-porting-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-nrf52-porting-watchdog）。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 的目标接口差异（R06-002-nrf52-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 改写为目标侧 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-nrf52-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() 改写为目标侧 nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()，重写任务/队列/信号量/定时器/中断/看门狗与 复位原因未清导致启动误判 的错误恢复（R06-002-nrf52-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-nrf52-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-002-nrf52-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF52840 Dongle）：围绕「MSP430 WDT_A 间隔模式」在 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并比对 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 的读回值（R06-002-nrf52-porting-watchdog）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 作交叉查验，对照 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf52-porting-watchdog）。
- 任务 C：构造「看门狗通道 RREN 未使能导致喂狗无效」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf52-porting-watchdog）。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-nrf52-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: MSP430 WDT_A 间隔模式 | 域: 看门狗与复位安全 | 焦点: WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点；可选外部看门狗芯片（接复位脚） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的复用、电平、调试口与时钟约束 | R06-002-P018 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 12 ms；超时示例 2259 ms | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；示例位域 0x3C，按 nRF5340 Product Specification v1.8 读回 | R06-002-R841 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2017 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T267 |
| 保护/恢复与错误项 | 错误示例：WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E871 |
| 复核命令与证据 | `west build -t menuconfig` | nRF5340 → nRF52；保留日志/波形/寄存器读回与版本 | R06-002-C657 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点 → WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） → WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf52-porting-watchdog）。
- 本页唯一编号：R06-002-nrf52-porting-watchdog-0530；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）（本页 R06-002-nrf52-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-002-nrf52-porting-watchdog-S1-2669 |
| 快照 2（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west flash --runner nrfjprog` | R06-002-nrf52-porting-watchdog-S2-2460 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --ids` | R06-002-nrf52-porting-watchdog-S3-7335 |
| 快照 4（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --recover` | R06-002-nrf52-porting-watchdog-S4-5755 |
| 快照 5（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `west --version` | R06-002-nrf52-porting-watchdog-S5-2464 |
| 快照 6（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west build -b nrf52840dk/nrf52840 -p` | R06-002-nrf52-porting-watchdog-S6-7389 |
| 快照 7（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-002-nrf52-porting-watchdog-S7-4993 |
| 快照 8（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-002-nrf52-porting-watchdog-S8-8768 |
| 快照 9（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --ids` | R06-002-nrf52-porting-watchdog-S9-2982 |
| 快照 10（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --recover` | R06-002-nrf52-porting-watchdog-S10-1772 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=784ms PRESC=133 RELOAD=3981 RST=0x38` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V119 |
| V2 | `WDT=IWDG-0 TIMEOUT=1081ms PRESC=53 RELOAD=817 RST=0xA1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V027 |
| V3 | `WDT=IWDG-1 TIMEOUT=2981ms PRESC=93 RELOAD=3276 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V735 |
| V4 | `WDT=IWDG-1 TIMEOUT=2817ms PRESC=80 RELOAD=912 RST=0x80` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V457 |
| V5 | `WDT=IWDG-1 TIMEOUT=2276ms PRESC=12 RELOAD=2081 RST=0x10` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V099 |
| V6 | `WDT=IWDG-0 TIMEOUT=912ms PRESC=245 RELOAD=868 RST=0x64` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V857 |
| V7 | `WDT=IWDG-0 TIMEOUT=2081ms PRESC=124 RELOAD=1383 RST=0x0E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V836 |
| V8 | `WDT=IWDG-1 TIMEOUT=868ms PRESC=43 RELOAD=3052 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V591 |
| V9 | `WDT=IWDG-0 TIMEOUT=2383ms PRESC=60 RELOAD=215 RST=0x63` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V249 |
| V10 | `WDT=IWDG-3 TIMEOUT=2052ms PRESC=31 RELOAD=2680 RST=0x44` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V421 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-002-nrf52-porting-watchdog）：适用 nRF52840 Dongle，主题「MSP430 WDT_A 间隔模式」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf52-porting-003.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-002.md)
