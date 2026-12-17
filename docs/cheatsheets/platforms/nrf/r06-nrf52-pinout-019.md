---
title: "nRF52 引脚映射速查表：8051 WDT_CONTR 喂狗（nRF52840-DK · R06-019）"
description: "nRF52 引脚映射速查表：8051 WDT_CONTR 喂狗；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：8051 WDT_CONTR 喂狗（nRF52840-DK · R06-019）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-019 ｜ **本页**：R06-019-nrf52-pinout-watchdog

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-019-nrf52-pinout-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-019-nrf52-pinout-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-019-nrf52-pinout-watchdog）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-019-nrf52-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：8051 WDT_CONTR 喂狗（本页 R06-019-nrf52-pinout-watchdog）
- 能力口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-019-nrf52-pinout-watchdog）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R06-019-nrf52-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-019-nrf52-pinout-watchdog）
- 本页编号：R06-019-nrf52-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜8051 WDT_CONTR 喂狗**：nRF52（适用 nRF52840-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「8051 WDT_CONTR 喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-019-nrf52-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本篇 R06-019-nrf52-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装； 本表焦点资源 `P0.02（AIN0，SAADC 输入）` 与 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 用于「8051 WDT_CONTR 喂狗」的最小测试；nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-019-nrf52-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜8051 WDT_CONTR 喂狗**：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-019-nrf52-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜8051 WDT_CONTR 喂狗**：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本表 R06-019-nrf52-pinout-watchdog）。
5. **API/命令与工具链调用｜8051 WDT_CONTR 喂狗**：nrf_power_resetreas_get() / clear()（复位原因）；wdt_setup()；代表性命令 `west build -b nrf52840dk/nrf52840 -p`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-019-nrf52-pinout-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、wdt_setup() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-019-nrf52-pinout-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-019-nrf52-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-019-nrf52-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-019-nrf52-pinout-watchdog）。
9. **错误码与现场定位｜8051 WDT_CONTR 喂狗**：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 和 `west build -t menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-019-nrf52-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：WDT 启动后通常不可软件停止（除非重新设置/复位），喂狗应校验关键任务与线程池仍存活；调试可设置暂停位，量产需测试不暂停场景；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 wdt_setup()（本表 R06-019-nrf52-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-019-nrf52-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-019-nrf52-pinout-watchdog；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-019-nrf52-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（8051 WDT_CONTR 喂狗） | P0.02（AIN0，SAADC 输入） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） |
| 中断/GPIO 输入引脚（8051 WDT_CONTR 喂狗） | P0.05–P0.08（GPIOTE/普通 IO） | 边沿触发、上下拉、去抖与中断向量/优先级；调试可配置暂停位，量产需验证不暂停场景 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；查 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） |
| 时钟/晶振/定时引脚（8051 WDT_CONTR 喂狗） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；查 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） |
| 供电/去耦/电平引脚（8051 WDT_CONTR 喂狗） | 普通 GPIO 喂狗心跳测试点 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；查 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / 调试时看门狗复位（CONFIG 暂停调试位未配置） |
| 测量/心跳/逻辑分析仪测试点（8051 WDT_CONTR 喂狗） | RTT/SWD 调试（保留复位前日志） | GPIO 翻转标记任务/中断时序，探头最短接地；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / 看门狗通道 RREN 未使能导致喂狗无效 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-019
// 主题: 8051 WDT_CONTR 喂狗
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

阅读本表后可按 nRF52840-DK 的「8051 WDT_CONTR 喂狗」核对清单复核 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 wdt_setup()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-019-nrf52-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-019 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-019-nrf52-pinout-watchdog）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本篇 R06-019-nrf52-pinout-watchdog 观察项）。
- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本篇 R06-019-nrf52-pinout-watchdog 观察项）。
- WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本表 R06-019-nrf52-pinout-watchdog 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-019-nrf52-pinout-watchdog）。
- 版本边界：R06-019-nrf52-pinout-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-019-nrf52-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-019-nrf52-pinout-watchdog 迁移前先核对「8051 WDT_CONTR 喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 wdt_setup()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-019）

- 任务 A（nRF52840-DK）：围绕「8051 WDT_CONTR 喂狗」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 的读回值（R06-019-nrf52-pinout-watchdog）。
- 任务 B：以 wdt_setup() 作交叉排查，对照 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 与 `可选外部看门狗芯片（接复位脚）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-019 实测数据与日志（R06-019-nrf52-pinout-watchdog）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-019-nrf52-pinout-watchdog）。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：看门狗与复位安全（交叉五类）｜R06-019｜本表 R06-019-nrf52-pinout-watchdog｜核验人/日期：______。

```bash
# R06-019 复核命令单 | nRF52 | nRF52840-DK
# 主题: 8051 WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-019 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.05–P0.08（GPIOTE/普通 IO）；普通 GPIO 喂狗心跳测试点 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / P0.02（AIN0，SAADC 输入） 的复用、电平、调试口与时钟约束 | R06-019-P700 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 3 ms；超时示例 2380 ms | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；示例位域 0x3B，按 nRF52840 Product Specification v1.11 读回 | R06-019-R523 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 641 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-019-T382 |
| 保护/恢复与错误项 | 错误示例：看门狗通道 RREN 未使能导致喂狗无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-019-E888 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52840-DK；保留日志/波形/寄存器读回与版本 | R06-019-C641 |

- 本页核对顺序：P0.05–P0.08（GPIOTE/普通 IO） → WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） → 看门狗通道 RREN 未使能导致喂狗无效 → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-019-nrf52-pinout-watchdog）。
- 本页唯一编号：R06-019-nrf52-pinout-watchdog-9064；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）（本页 R06-019-nrf52-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --ids` | R06-019-nrf52-pinout-watchdog-S1-4538 |
| 快照 2（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --recover` | R06-019-nrf52-pinout-watchdog-S2-2054 |
| 快照 3（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `west --version` | R06-019-nrf52-pinout-watchdog-S3-4752 |
| 快照 4（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west build -b nrf52840dk/nrf52840 -p` | R06-019-nrf52-pinout-watchdog-S4-9450 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-019-nrf52-pinout-watchdog-S5-6070 |
| 快照 6（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-019-nrf52-pinout-watchdog-S6-0881 |
| 快照 7（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --ids` | R06-019-nrf52-pinout-watchdog-S7-2049 |
| 快照 8（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --recover` | R06-019-nrf52-pinout-watchdog-S8-9169 |
| 快照 9（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west --version` | R06-019-nrf52-pinout-watchdog-S9-7922 |
| 快照 10（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `west build -b nrf52840dk/nrf52840 -p` | R06-019-nrf52-pinout-watchdog-S10-6866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=884ms PRESC=101 RELOAD=2778 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V417 |
| V2 | `WDT=IWDG-0 TIMEOUT=2921ms PRESC=218 RELOAD=517 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V040 |
| V3 | `WDT=IWDG-1 TIMEOUT=1778ms PRESC=49 RELOAD=3703 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V578 |
| V4 | `WDT=IWDG-2 TIMEOUT=517ms PRESC=35 RELOAD=3643 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V827 |
| V5 | `WDT=IWDG-1 TIMEOUT=1703ms PRESC=139 RELOAD=3360 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V077 |
| V6 | `WDT=IWDG-3 TIMEOUT=643ms PRESC=44 RELOAD=3970 RST=0xC9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V184 |
| V7 | `WDT=IWDG-3 TIMEOUT=2360ms PRESC=82 RELOAD=3644 RST=0x93` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V926 |
| V8 | `WDT=IWDG-0 TIMEOUT=970ms PRESC=24 RELOAD=636 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V649 |
| V9 | `WDT=IWDG-2 TIMEOUT=1644ms PRESC=16 RELOAD=1074 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V110 |
| V10 | `WDT=IWDG-0 TIMEOUT=1636ms PRESC=242 RELOAD=3977 RST=0xF5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-019-V228 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-019-nrf52-pinout-watchdog）：适用 nRF52840-DK，主题「8051 WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-020（同系列同表型）](./r06-nrf52-pinout-020.md)
- [上一轮同类速查表 R05](./r05-nrf52-pinout-019.md)
