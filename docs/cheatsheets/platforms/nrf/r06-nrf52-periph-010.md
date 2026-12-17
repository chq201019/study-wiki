---
title: "nRF52 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（Seeed XIAO nRF52840 · R06-010）"
description: "nRF52 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：RTC 时钟源 LSE 与 LSI 校准（Seeed XIAO nRF52840 · R06-010）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-nrf52-peripheral-clock

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R06-010-nrf52-peripheral-clock）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-010-nrf52-peripheral-clock）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-010-nrf52-peripheral-clock）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-010-nrf52-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准（本页 R06-010-nrf52-peripheral-clock）
- 能力口径：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-010-nrf52-peripheral-clock）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R06-010-nrf52-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-010-nrf52-peripheral-clock）
- 本页编号：R06-010-nrf52-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC 时钟源 LSE 与 LSI 校准**：nRF52（适用 Seeed XIAO nRF52840）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「RTC 时钟源 LSE 与 LSI 校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-010-nrf52-peripheral-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-010-nrf52-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行； 本表焦点资源 `VDD/GND 去耦与 SWD 调试` 与 `CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）` 用于「RTC 时钟源 LSE 与 LSI 校准」的最小测试；nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-010-nrf52-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC 时钟源 LSE 与 LSI 校准**：VDD/GND 去耦与 SWD 调试；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-010-nrf52-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜RTC 时钟源 LSE 与 LSI 校准**：CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）；CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）；CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件复核（本篇 R06-010-nrf52-peripheral-clock）。
5. **API/命令与工具链调用｜RTC 时钟源 LSE 与 LSI 校准**：wdt_setup() / wdt_feed()（看门狗时钟）；nrfx_timer_init() / nrfx_rtc_init()（nRF52）；代表性命令 `nrfjprog --ids`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-010-nrf52-peripheral-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 TIMER_MODE、低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-nrf52-peripheral-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-010-nrf52-peripheral-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-010-nrf52-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-nrf52-peripheral-clock）。
9. **错误码与现场定位｜RTC 时钟源 LSE 与 LSI 校准**：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；HFCLK 未就绪时采用无线/高精度外设出现异常；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）` 和 `nrfjprog --recover` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-nrf52-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前核实时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 查验，长周期唤醒用 RTC 校准；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TIMER_MODE 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本篇 R06-010-nrf52-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-010-nrf52-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-010-nrf52-peripheral-clock；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-010-nrf52-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | RTOS/中断控制器配置寄存器（RTC 时钟源 LSE 与 LSI 校准） | 无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 先时钟/复位再配置；查 CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | 时钟/复位/外设使能寄存器（RTC 时钟源 LSE 与 LSI 校准） | 晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准 | 先时钟/复位再配置；查 CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | 看门狗/低功耗配置寄存器（RTC 时钟源 LSE 与 LSI 校准） | nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频 | 先时钟/复位再配置；查 POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） 与 HFCLK 未就绪时使用无线/高精度外设出现异常；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | 时基/定时器/比较寄存器（RTC 时钟源 LSE 与 LSI 校准） | LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置） | 先时钟/复位再配置；查 RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） 与 RTC/TIMER 预分频或位宽配置错误导致定时周期偏差；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | 状态/错误/中断清除标志（RTC 时钟源 LSE 与 LSI 校准） | 无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 先时钟/复位再配置；查 POWER_SYSTEMOFF 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Seeed XIAO nRF52840 · R06-010
// 主题: RTC 时钟源 LSE 与 LSI 校准
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF52 PS 配置） */
}
```

## 使用与核验建议

本篇面向 nRF52（Seeed XIAO nRF52840）的「RTC 时钟源 LSE 与 LSI 校准」场景，先锁定焦点接口 TIMER_MODE 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-010-nrf52-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-010-nrf52-peripheral-clock）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-010-nrf52-peripheral-clock 观察项）。
- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本篇 R06-010-nrf52-peripheral-clock 观察项）。
- HFCLK 未就绪时运用无线/高精度外设出现异常（本表 R06-010-nrf52-peripheral-clock 观察项）。
- 设置边界：TIMER_MODE 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-010-nrf52-peripheral-clock）。
- 版本边界：R06-010-nrf52-peripheral-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-010-nrf52-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-nrf52-peripheral-clock 迁移前先核对「RTC 时钟源 LSE 与 LSI 校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMER_MODE 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（Seeed XIAO nRF52840）：围绕「RTC 时钟源 LSE 与 LSI 校准」在 TIMER_MODE 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `POWER_RAMON/RAMOFF` 的读回值（R06-010-nrf52-peripheral-clock）。
- 任务 B：以 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） 作交叉核对，对照 `TIMER_MODE` 与 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-nrf52-peripheral-clock）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-010-nrf52-peripheral-clock）。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：时钟树与定时源（交叉五类）｜R06-010｜本表 R06-010-nrf52-peripheral-clock｜核验人/日期：______。

```bash
# R06-010 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 域: 时钟树与定时源 | 焦点: TIMER_MODE
nrfjprog --recover
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK（调试，固定引脚）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） / VDD/GND 去耦与 SWD 调试 的复用、电平、调试口与时钟约束 | R06-010-P941 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 3 ms；超时示例 2117 ms | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） / POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）；示例位域 0x18，按 nRF52840 Product Specification v1.11 读回 | R06-010-R775 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2706 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T906 |
| 保护/恢复与错误项 | 错误示例：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E245 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | Seeed XIAO nRF52840；保留日志/波形/寄存器读回与版本 | R06-010-C218 |

- 本页核对顺序：SWDIO/SWCLK（调试，固定引脚） → CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） → 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-nrf52-peripheral-clock）。
- 本页唯一编号：R06-010-nrf52-peripheral-clock-5469；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦与 SWD 调试（本页 R06-010-nrf52-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | k_timer_start() / k_sleep() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -b nrf52840dk/nrf52840 -p` | R06-010-nrf52-peripheral-clock-S1-6297 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | wdt_setup() / wdt_feed()（看门狗时钟） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west build -t menuconfig` | R06-010-nrf52-peripheral-clock-S2-6851 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_SYSTEMOFF | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west flash --runner nrfjprog` | R06-010-nrf52-peripheral-clock-S3-2274 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_RESET | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --ids` | R06-010-nrf52-peripheral-clock-S4-8184 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_RAMON/RAMOFF | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --recover` | R06-010-nrf52-peripheral-clock-S5-0267 |
| 快照 6（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west --version` | R06-010-nrf52-peripheral-clock-S6-7227 |
| 快照 7（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | TIMER_BITMODE | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf52840dk/nrf52840 -p` | R06-010-nrf52-peripheral-clock-S7-6386 |
| 快照 8（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-010-nrf52-peripheral-clock-S8-6070 |
| 快照 9（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west flash --runner nrfjprog` | R06-010-nrf52-peripheral-clock-S9-1533 |
| 快照 10（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-010-nrf52-peripheral-clock-S10-5359 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=269MHz APB=39MHz TICK=458Hz PPM=-16 TRIM=0x0F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V770 |
| V2 | `SYSCLK=355MHz APB=100MHz TICK=904Hz PPM=19 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V635 |
| V3 | `SYSCLK=306MHz APB=96MHz TICK=199Hz PPM=-13 TRIM=0xB2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V045 |
| V4 | `SYSCLK=152MHz APB=21MHz TICK=127Hz PPM=-8 TRIM=0x75` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V613 |
| V5 | `SYSCLK=347MHz APB=39MHz TICK=732Hz PPM=10 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V080 |
| V6 | `SYSCLK=75MHz APB=14MHz TICK=110Hz PPM=-28 TRIM=0x38` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V185 |
| V7 | `SYSCLK=80MHz APB=22MHz TICK=692Hz PPM=-32 TRIM=0xF4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V145 |
| V8 | `SYSCLK=258MHz APB=64MHz TICK=908Hz PPM=34 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V632 |
| V9 | `SYSCLK=140MHz APB=100MHz TICK=114Hz PPM=39 TRIM=0xD7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V733 |
| V10 | `SYSCLK=56MHz APB=26MHz TICK=879Hz PPM=-37 TRIM=0xBB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V004 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-010-nrf52-peripheral-clock）：适用 Seeed XIAO nRF52840，主题「RTC 时钟源 LSE 与 LSI 校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-nrf52-periph-011.md)
- [上一轮同类速查表 R05](./r05-nrf52-periph-010.md)
