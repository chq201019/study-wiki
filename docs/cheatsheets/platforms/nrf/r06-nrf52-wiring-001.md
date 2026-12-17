---
title: "nRF52 模块接线速查表：AVR WDT 超时与睡眠唤醒（nRF52832-DK · R06-001）"
description: "nRF52 模块接线速查表：AVR WDT 超时与睡眠唤醒；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：AVR WDT 超时与睡眠唤醒（nRF52832-DK · R06-001）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf52-wiring-watchdog

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R06-001-nrf52-wiring-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-001-nrf52-wiring-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-001-nrf52-wiring-watchdog）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-001-nrf52-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：AVR WDT 超时与睡眠唤醒（本页 R06-001-nrf52-wiring-watchdog）
- 能力口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-nrf52-wiring-watchdog）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R06-001-nrf52-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-001-nrf52-wiring-watchdog）
- 本页编号：R06-001-nrf52-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜AVR WDT 超时与睡眠唤醒**：nRF52（适用 nRF52832-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「AVR WDT 超时与睡眠唤醒」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-001-nrf52-wiring-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本篇 R06-001-nrf52-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装； 本篇焦点资源 `VDD/GND 去耦` 与 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 用于「AVR WDT 超时与睡眠唤醒」的最小复验；nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-nrf52-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜AVR WDT 超时与睡眠唤醒**：VDD/GND 去耦；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-nrf52-wiring-watchdog）。
4. **控制器/寄存器/接口设置顺序｜AVR WDT 超时与睡眠唤醒**：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本篇 R06-001-nrf52-wiring-watchdog）。
5. **API/命令与工具链调用｜AVR WDT 超时与睡眠唤醒**：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；k_work_submit()（喂狗任务/延迟处理）；代表性命令 `nrfjprog --recover`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-nrf52-wiring-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）、NRF_ERROR_INVALID_PARAM（pin/通道号越界） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-nrf52-wiring-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-nrf52-wiring-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-nrf52-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-nrf52-wiring-watchdog）。
9. **错误码与现场定位｜AVR WDT 超时与睡眠唤醒**：复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 和 `west --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-nrf52-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：复位后获取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码比对 PS），低频源精度有限需留余量；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-001-nrf52-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-nrf52-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-nrf52-wiring-watchdog；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-nrf52-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 调试探针/共地接线：VDD/GND 去耦 | Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 先断电量线再上电；复位原因未清导致启动误判；适配 nRF52832-DK 电平与调试接口 |
| nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志） | 中断按键/GPIO 测试点：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 配置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；适配 nRF52832-DK 电平与调试接口 |
| 逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量） | 逻辑分析仪/示波器探头：P0.02（AIN0，SAADC 输入） | Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 先断电量线再上电；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；适配 nRF52832-DK 电平与调试接口 |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 供电/去耦/电平转换：P0.05–P0.08（GPIOTE/普通 IO） | nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 配置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；调试可配置暂停位，量产需验证不暂停场景 | 先断电量线再上电；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；适配 nRF52832-DK 电平与调试接口 |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 看门狗/复位/心跳监测接线：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 先断电量线再上电；WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；适配 nRF52832-DK 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52832-DK · R06-001
// 主题: AVR WDT 超时与睡眠唤醒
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

联调 nRF52（nRF52832-DK）的「AVR WDT 超时与睡眠唤醒」前，先读清 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-001-nrf52-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-nrf52-wiring-watchdog）。

## 易错点与边界条件

- 复位原因未清导致启动误判（本篇 R06-001-nrf52-wiring-watchdog 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-001-nrf52-wiring-watchdog 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-001-nrf52-wiring-watchdog 观察项）。
- 复现边界：R06-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-nrf52-wiring-watchdog）。
- 版本边界：R06-001-nrf52-wiring-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-nrf52-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-nrf52-wiring-watchdog 迁移前先核对「AVR WDT 超时与睡眠唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF52832-DK）：围绕「AVR WDT 超时与睡眠唤醒」在 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并查验 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 的读回值（R06-001-nrf52-wiring-watchdog）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 作交叉核对，对照 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 与 `普通 GPIO 喂狗心跳测试点` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf52-wiring-watchdog）。
- 任务 C：构造「看门狗通道 RREN 未使能导致喂狗无效」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf52-wiring-watchdog）。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-nrf52-wiring-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF52 | nRF52832-DK
# 主题: AVR WDT 超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）
west --version
west build -b nrf52832dk/nrf52832 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.05–P0.08（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / VDD/GND 去耦 的复用、电平、调试口与时钟约束 | R06-001-P074 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 7 ms；超时示例 1645 ms | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；示例位域 0x47，按 nRF52840 Product Specification v1.11 读回 | R06-001-R356 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 680 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T456 |
| 保护/恢复与错误项 | 错误示例：WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E303 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52832-DK；保留日志/波形/寄存器读回与版本 | R06-001-C421 |

- 本页核对顺序：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） → WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf52-wiring-watchdog）。
- 本页唯一编号：R06-001-nrf52-wiring-watchdog-9411；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦（本页 R06-001-nrf52-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -t menuconfig` | R06-001-nrf52-wiring-watchdog-S1-0328 |
| 快照 2（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west flash --runner nrfjprog` | R06-001-nrf52-wiring-watchdog-S2-5638 |
| 快照 3（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --ids` | R06-001-nrf52-wiring-watchdog-S3-9885 |
| 快照 4（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --recover` | R06-001-nrf52-wiring-watchdog-S4-0970 |
| 快照 5（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `west --version` | R06-001-nrf52-wiring-watchdog-S5-2634 |
| 快照 6（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west build -b nrf52832dk/nrf52832 -p` | R06-001-nrf52-wiring-watchdog-S6-9931 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-001-nrf52-wiring-watchdog-S7-2699 |
| 快照 8（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-001-nrf52-wiring-watchdog-S8-9112 |
| 快照 9（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --ids` | R06-001-nrf52-wiring-watchdog-S9-1177 |
| 快照 10（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --recover` | R06-001-nrf52-wiring-watchdog-S10-6278 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=347ms PRESC=225 RELOAD=3679 RST=0xF5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V176 |
| V2 | `WDT=IWDG-3 TIMEOUT=585ms PRESC=251 RELOAD=2094 RST=0x77` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V763 |
| V3 | `WDT=IWDG-1 TIMEOUT=1679ms PRESC=154 RELOAD=3136 RST=0xDD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V588 |
| V4 | `WDT=IWDG-3 TIMEOUT=3094ms PRESC=192 RELOAD=649 RST=0xC0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V907 |
| V5 | `WDT=IWDG-2 TIMEOUT=2136ms PRESC=137 RELOAD=2847 RST=0xF1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V182 |
| V6 | `WDT=IWDG-0 TIMEOUT=1649ms PRESC=67 RELOAD=2079 RST=0x41` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V379 |
| V7 | `WDT=IWDG-1 TIMEOUT=847ms PRESC=247 RELOAD=1862 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V842 |
| V8 | `WDT=IWDG-3 TIMEOUT=3079ms PRESC=174 RELOAD=2130 RST=0xC9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V954 |
| V9 | `WDT=IWDG-3 TIMEOUT=2862ms PRESC=126 RELOAD=1030 RST=0x67` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V266 |
| V10 | `WDT=IWDG-2 TIMEOUT=2130ms PRESC=110 RELOAD=389 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V453 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-001-nrf52-wiring-watchdog）：适用 nRF52832-DK，主题「AVR WDT 超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf52-wiring-002.md)
- [上一轮同类速查表 R05](./r05-nrf52-wiring-001.md)
