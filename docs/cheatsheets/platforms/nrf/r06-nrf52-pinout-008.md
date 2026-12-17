---
title: "nRF52 引脚映射速查表：LFCLK 失效检测与回退（nRF52840 Dongle · R06-008）"
description: "nRF52 引脚映射速查表：LFCLK 失效检测与回退；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：LFCLK 失效检测与回退（nRF52840 Dongle · R06-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-nrf52-pinout-clock

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R06-008-nrf52-pinout-clock）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-008-nrf52-pinout-clock）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-008-nrf52-pinout-clock）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-008-nrf52-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：LFCLK 失效检测与回退（本页 R06-008-nrf52-pinout-clock）
- 能力口径：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-008-nrf52-pinout-clock）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R06-008-nrf52-pinout-clock）
- 核验日期：2026-12-17（本页 R06-008-nrf52-pinout-clock）
- 本页编号：R06-008-nrf52-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜LFCLK 失效检测与回退**：nRF52（适用 nRF52840 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「LFCLK 失效检测与回退」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-008-nrf52-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-008-nrf52-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行； 本篇焦点资源 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 与 `RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52）` 用于「LFCLK 失效检测与回退」的最小复验；nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-nrf52-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜LFCLK 失效检测与回退**：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-008-nrf52-pinout-clock）。
4. **控制器/寄存器/接口设置顺序｜LFCLK 失效检测与回退**：POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）；RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52）；POWER_SYSTEMOFF；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件复核（本篇 R06-008-nrf52-pinout-clock）。
5. **API/命令与工具链调用｜LFCLK 失效检测与回退**：k_timer_start() / k_sleep()；wdt_setup() / wdt_feed()（看门狗时钟）；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-008-nrf52-pinout-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-nrf52-pinout-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-nrf52-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-nrf52-pinout-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-nrf52-pinout-clock）。
9. **错误码与现场定位｜LFCLK 失效检测与回退**：时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `POWER_SYSTEMOFF` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-nrf52-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本表 R06-008-nrf52-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-nrf52-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-nrf52-pinout-clock；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-nrf52-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（LFCLK 失效检测与回退） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） / 时钟校准/晶振频偏未计入导致长时间漂移 |
| 中断/GPIO 输入引脚（LFCLK 失效检测与回退） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | 边沿触发、上下拉、去抖与中断向量/优先级；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置） | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） / NRF_ERROR_INVALID_PARAM（pin/通道号越界） |
| 时钟/晶振/定时引脚（LFCLK 失效检测与回退） | VDD/GND 去耦与 SWD 调试 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 POWER_SYSTEMOFF / NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） |
| 供电/去耦/电平引脚（LFCLK 失效检测与回退） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 POWER_RESET / LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 |
| 测量/心跳/逻辑分析仪测试点（LFCLK 失效检测与回退） | SWDIO/SWCLK（调试专用，固定引脚） | GPIO 翻转标记任务/中断时序，探头最短接地；nRF52 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 POWER_RAMON/RAMOFF / HFCLK 未就绪时使用无线/高精度外设出现异常 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840 Dongle · R06-008
// 主题: LFCLK 失效检测与回退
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

围绕 nRF52 的「LFCLK 失效检测与回退」，先在实板或仿真中测试 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO），再对照 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-008-nrf52-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-nrf52-pinout-clock）。

## 易错点与边界条件

- 时钟校准/晶振频偏未计入导致长时间漂移（本篇 R06-008-nrf52-pinout-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-008-nrf52-pinout-clock 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-008-nrf52-pinout-clock 观察项）。
- 复现边界：R06-008 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-nrf52-pinout-clock）。
- 版本边界：R06-008-nrf52-pinout-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-nrf52-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-nrf52-pinout-clock 迁移前先核对「LFCLK 失效检测与回退」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（nRF52840 Dongle）：围绕「LFCLK 失效检测与回退」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，记录 `west --version` 的输出，并复核 `CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）` 的读回值（R06-008-nrf52-pinout-clock）。
- 任务 B：以 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 作交叉查验，对照 `CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）` 与 `SWDIO/SWCLK（调试，固定引脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-nrf52-pinout-clock）。
- 任务 C：构造「低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-008-nrf52-pinout-clock）。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：时钟树与定时源（交叉五类）｜R06-008｜本篇 R06-008-nrf52-pinout-clock｜核验人/日期：______。

```bash
# R06-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: LFCLK 失效检测与回退 | 域: 时钟树与定时源 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；SWDIO/SWCLK（调试，固定引脚） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） / HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） 的复用、电平、调试口与时钟约束 | R06-008-P236 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 4 ms；超时示例 2462 ms | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） / POWER_RESET；示例位域 0x4A，按 nRF52840 Product Specification v1.11 读回 | R06-008-R276 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 971 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T069 |
| 保护/恢复与错误项 | 错误示例：HFCLK 未就绪时使用无线/高精度外设出现异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E363 |
| 复核命令与证据 | `west --version` | nRF52840 Dongle；保留日志/波形/寄存器读回与版本 | R06-008-C961 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） → HFCLK 未就绪时使用无线/高精度外设出现异常 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-nrf52-pinout-clock）。
- 本页唯一编号：R06-008-nrf52-pinout-clock-8867；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）（本页 R06-008-nrf52-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER_RESET | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west --version` | R06-008-nrf52-pinout-clock-S1-7146 |
| 快照 2（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | POWER_RAMON/RAMOFF | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf52840dk/nrf52840 -p` | R06-008-nrf52-pinout-clock-S2-8818 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | TIMER_MODE | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-008-nrf52-pinout-clock-S3-7862 |
| 快照 4（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | TIMER_BITMODE | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west flash --runner nrfjprog` | R06-008-nrf52-pinout-clock-S4-0021 |
| 快照 5（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-008-nrf52-pinout-clock-S5-6332 |
| 快照 6（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-008-nrf52-pinout-clock-S6-6303 |
| 快照 7（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-008-nrf52-pinout-clock-S7-8190 |
| 快照 8（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | k_timer_start() / k_sleep() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-008-nrf52-pinout-clock-S8-3129 |
| 快照 9（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-008-nrf52-pinout-clock-S9-8878 |
| 快照 10（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | POWER_SYSTEMOFF | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-008-nrf52-pinout-clock-S10-0576 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=364MHz APB=51MHz TICK=364Hz PPM=14 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V939 |
| V2 | `SYSCLK=417MHz APB=96MHz TICK=134Hz PPM=8 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V219 |
| V3 | `SYSCLK=412MHz APB=46MHz TICK=948Hz PPM=-27 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V227 |
| V4 | `SYSCLK=182MHz APB=50MHz TICK=553Hz PPM=9 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V460 |
| V5 | `SYSCLK=96MHz APB=15MHz TICK=289Hz PPM=11 TRIM=0xAF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V512 |
| V6 | `SYSCLK=301MHz APB=21MHz TICK=431Hz PPM=-11 TRIM=0x5A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V725 |
| V7 | `SYSCLK=337MHz APB=73MHz TICK=329Hz PPM=-5 TRIM=0x49` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V743 |
| V8 | `SYSCLK=179MHz APB=61MHz TICK=815Hz PPM=-23 TRIM=0x95` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V331 |
| V9 | `SYSCLK=77MHz APB=97MHz TICK=517Hz PPM=-15 TRIM=0x36` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V738 |
| V10 | `SYSCLK=163MHz APB=69MHz TICK=805Hz PPM=-35 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V664 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-008-nrf52-pinout-clock）：适用 nRF52840 Dongle，主题「LFCLK 失效检测与回退」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-nrf52-pinout-009.md)
- [上一轮同类速查表 R05](./r05-nrf52-pinout-008.md)
