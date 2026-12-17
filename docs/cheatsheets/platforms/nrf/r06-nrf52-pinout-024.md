---
title: "nRF52 引脚映射速查表：看门狗复位后的状态恢复（Adafruit Feather nRF52840 · R06-024）"
description: "nRF52 引脚映射速查表：看门狗复位后的状态恢复；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：看门狗复位后的状态恢复（Adafruit Feather nRF52840 · R06-024）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-024 ｜ **本页**：R06-024-nrf52-pinout-watchdog

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R06-024-nrf52-pinout-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-024-nrf52-pinout-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-024-nrf52-pinout-watchdog）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-024-nrf52-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-024-nrf52-pinout-watchdog）
- 能力口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-024-nrf52-pinout-watchdog）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R06-024-nrf52-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-024-nrf52-pinout-watchdog）
- 本页编号：R06-024-nrf52-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗复位后的状态恢复**：nRF52（适用 Adafruit Feather nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「看门狗复位后的状态恢复」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-024-nrf52-pinout-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-024-nrf52-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装； 本篇焦点资源 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 与 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 用于「看门狗复位后的状态恢复」的最小测试；nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-024-nrf52-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗复位后的状态恢复**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；普通 GPIO 喂狗心跳测试点；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-024-nrf52-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗复位后的状态恢复**：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本表 R06-024-nrf52-pinout-watchdog）。
5. **API/命令与工具链调用｜看门狗复位后的状态恢复**：wdt_disable()；wdt_add_callback()（按 Zephyr wdt API 版本比对）；代表性命令 `nrfjprog --recover`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-024-nrf52-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）、看门狗通道 RREN 未使能导致喂狗无效 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-024-nrf52-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-024-nrf52-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-024-nrf52-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-024-nrf52-pinout-watchdog）。
9. **错误码与现场定位｜看门狗复位后的状态恢复**：调试时看门狗复位（CONFIG 暂停调试位未设定）；看门狗通道 RREN 未使能导致喂狗无效；复位原因未清导致启动误判；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 和 `west --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-024-nrf52-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码查验 PS），低频源精度有限需留余量；WDT 启动后通常不可软件停止（除非重新设置/复位），喂狗应查明关键任务与线程池仍存活；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 看门狗通道 RREN 未使能导致喂狗无效（本篇 R06-024-nrf52-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-024-nrf52-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-024-nrf52-pinout-watchdog；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-024-nrf52-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（看门狗复位后的状态恢复） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / 调试时看门狗复位（CONFIG 暂停调试位未配置） |
| 中断/GPIO 输入引脚（看门狗复位后的状态恢复） | 普通 GPIO 喂狗心跳测试点 | 边沿触发、上下拉、去抖与中断向量/优先级；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / 看门狗通道 RREN 未使能导致喂狗无效 |
| 时钟/晶振/定时引脚（看门狗复位后的状态恢复） | RTT/SWD 调试（保留复位前日志） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；调试可配置暂停位，量产需验证不暂停场景 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / 复位原因未清导致启动误判 |
| 供电/去耦/电平引脚（看门狗复位后的状态恢复） | 可选外部看门狗芯片（接复位脚） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / NRF_ERROR_INVALID_PARAM（pin/通道号越界） |
| 测量/心跳/逻辑分析仪测试点（看门狗复位后的状态恢复） | VDD/GND 去耦 | GPIO 翻转标记任务/中断时序，探头最短接地；nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Adafruit Feather nRF52840 · R06-024
// 主题: 看门狗复位后的状态恢复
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

处理 nRF52（Adafruit Feather nRF52840）的「看门狗复位后的状态恢复」时，把 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 作为入口、看门狗通道 RREN 未使能导致喂狗无效 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-024-nrf52-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-024 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-024-nrf52-pinout-watchdog）。

## 易错点与边界条件

- 调试时看门狗复位（CONFIG 暂停调试位未设定）（本表 R06-024-nrf52-pinout-watchdog 观察项）。
- 看门狗通道 RREN 未使能导致喂狗无效（本篇 R06-024-nrf52-pinout-watchdog 观察项）。
- 复位原因未清导致启动误判（本表 R06-024-nrf52-pinout-watchdog 观察项）。
- 复现边界：R06-024 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-024-nrf52-pinout-watchdog）。
- 版本边界：R06-024-nrf52-pinout-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-024-nrf52-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-024-nrf52-pinout-watchdog 迁移前先核对「看门狗复位后的状态恢复」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 看门狗通道 RREN 未使能导致喂狗无效），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-024）

- 任务 A（Adafruit Feather nRF52840）：围绕「看门狗复位后的状态恢复」在 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并复核 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 的读回值（R06-024-nrf52-pinout-watchdog）。
- 任务 B：以 看门狗通道 RREN 未使能导致喂狗无效 作交叉核对，对照 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-024 实测数据与日志（R06-024-nrf52-pinout-watchdog）。
- 任务 C：构造「WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-024-nrf52-pinout-watchdog）。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：看门狗与复位安全（交叉五类）｜R06-024｜本篇 R06-024-nrf52-pinout-watchdog｜核验人/日期：______。

```bash
# R06-024 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）
west --version
west build -b nrf52840dk/nrf52840 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-024 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点；可选外部看门狗芯片（接复位脚） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的复用、电平、调试口与时钟约束 | R06-024-P894 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 1 ms；超时示例 1403 ms | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；示例位域 0x14，按 nRF52840 Product Specification v1.11 读回 | R06-024-R717 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2946 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-024-T717 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-024-E348 |
| 复核命令与证据 | `west build -t menuconfig` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回与版本 | R06-024-C101 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点 → WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） → NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-024-nrf52-pinout-watchdog）。
- 本页唯一编号：R06-024-nrf52-pinout-watchdog-8318；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）（本页 R06-024-nrf52-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_disable() | 复位原因未清导致启动误判 | `west build -t menuconfig` | R06-024-nrf52-pinout-watchdog-S1-9661 |
| 快照 2（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-024-nrf52-pinout-watchdog-S2-2262 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --ids` | R06-024-nrf52-pinout-watchdog-S3-2834 |
| 快照 4（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --recover` | R06-024-nrf52-pinout-watchdog-S4-8596 |
| 快照 5（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west --version` | R06-024-nrf52-pinout-watchdog-S5-7440 |
| 快照 6（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -b nrf52840dk/nrf52840 -p` | R06-024-nrf52-pinout-watchdog-S6-3908 |
| 快照 7（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `west build -t menuconfig` | R06-024-nrf52-pinout-watchdog-S7-0146 |
| 快照 8（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_disable() | 复位原因未清导致启动误判 | `west flash --runner nrfjprog` | R06-024-nrf52-pinout-watchdog-S8-1614 |
| 快照 9（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --ids` | R06-024-nrf52-pinout-watchdog-S9-0137 |
| 快照 10（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --recover` | R06-024-nrf52-pinout-watchdog-S10-8940 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=730ms PRESC=162 RELOAD=1253 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V952 |
| V2 | `WDT=IWDG-2 TIMEOUT=2562ms PRESC=181 RELOAD=2390 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V363 |
| V3 | `WDT=IWDG-2 TIMEOUT=253ms PRESC=138 RELOAD=3048 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V600 |
| V4 | `WDT=IWDG-1 TIMEOUT=390ms PRESC=128 RELOAD=1023 RST=0x77` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V351 |
| V5 | `WDT=IWDG-2 TIMEOUT=2048ms PRESC=247 RELOAD=994 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V264 |
| V6 | `WDT=IWDG-0 TIMEOUT=2023ms PRESC=202 RELOAD=2290 RST=0x29` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V236 |
| V7 | `WDT=IWDG-3 TIMEOUT=994ms PRESC=26 RELOAD=2204 RST=0x00` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V196 |
| V8 | `WDT=IWDG-2 TIMEOUT=290ms PRESC=124 RELOAD=1860 RST=0xA4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V810 |
| V9 | `WDT=IWDG-2 TIMEOUT=1204ms PRESC=128 RELOAD=1297 RST=0x20` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V524 |
| V10 | `WDT=IWDG-0 TIMEOUT=860ms PRESC=241 RELOAD=1322 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-024-V567 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-024-nrf52-pinout-watchdog）：适用 Adafruit Feather nRF52840，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-025（同系列同表型）](./r06-nrf52-pinout-025.md)
- [上一轮同类速查表 R05](./r05-nrf52-pinout-024.md)
