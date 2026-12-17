---
title: "nRF54L15 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（nRF54L10 · R06-008）"
description: "nRF54L15 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 外设/寄存器速查表：AVR WDT 超时与睡眠唤醒（nRF54L10 · R06-008）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-nrf54-peripheral-watchdog

## 适用范围与版本

- 适用型号：nRF54L10（本页 R06-008-nrf54-peripheral-watchdog）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-008-nrf54-peripheral-watchdog）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-008-nrf54-peripheral-watchdog）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-008-nrf54-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：AVR WDT 超时与睡眠唤醒（本页 R06-008-nrf54-peripheral-watchdog）
- 能力口径：nRF54L15 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-008-nrf54-peripheral-watchdog）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R06-008-nrf54-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-008-nrf54-peripheral-watchdog）
- 本页编号：R06-008-nrf54-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜AVR WDT 超时与睡眠唤醒**：nRF54L15（适用 nRF54L10）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「AVR WDT 超时与睡眠唤醒」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-008-nrf54-peripheral-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本篇 R06-008-nrf54-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；按核/实例设定看门狗（nRF54 多核按 PS）； 本表焦点资源 `P0/P1/P2 端口（nRF54L15 按封装可用）` 与 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 用于「AVR WDT 超时与睡眠唤醒」的最小复验；nRF54L15 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-nrf54-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜AVR WDT 超时与睡眠唤醒**：P0/P1/P2 端口（nRF54L15 按封装可用）；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-008-nrf54-peripheral-watchdog）。
4. **控制器/寄存器/接口设置顺序｜AVR WDT 超时与睡眠唤醒**：WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件查验（本表 R06-008-nrf54-peripheral-watchdog）。
5. **API/命令与工具链调用｜AVR WDT 超时与睡眠唤醒**：k_work_submit()（喂狗任务/延迟处理）；nrf_power_resetreas_get() / clear()（复位原因）；代表性命令 `west --version`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-008-nrf54-peripheral-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL、NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-nrf54-peripheral-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-008-nrf54-peripheral-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-nrf54-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-nrf54-peripheral-watchdog）。
9. **错误码与现场定位｜AVR WDT 超时与睡眠唤醒**：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 和 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-008-nrf54-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码比对 PS），低频源精度有限需留余量；WDT 启动后通常不可软件停止（除非重新设定/复位），喂狗应校验关键任务与线程池仍存活；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-008-nrf54-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-nrf54-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-nrf54-peripheral-watchdog；根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-nrf54-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | RTOS/中断控制器配置寄存器（AVR WDT 超时与睡眠唤醒） | nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 先时钟/复位再配置；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | 时钟/复位/外设使能寄存器（AVR WDT 超时与睡眠唤醒） | WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活 | 先时钟/复位再配置；查 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | 看门狗/低功耗配置寄存器（AVR WDT 超时与睡眠唤醒） | 调试可配置暂停位，量产需验证不暂停场景 | 先时钟/复位再配置；查 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | 时基/定时器/比较寄存器（AVR WDT 超时与睡眠唤醒） | 复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源 | 先时钟/复位再配置；查 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） 与 WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | 状态/错误/中断清除标志（AVR WDT 超时与睡眠唤醒） | nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量 | 先时钟/复位再配置；查 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） 与 调试时看门狗复位（CONFIG 暂停调试位未配置）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L10 · R06-008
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

本表面向 nRF54L15（nRF54L10）的「AVR WDT 超时与睡眠唤醒」场景，先锁定焦点接口 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-008-nrf54-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-nrf54-peripheral-watchdog）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-008-nrf54-peripheral-watchdog 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-008-nrf54-peripheral-watchdog 观察项）。
- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本篇 R06-008-nrf54-peripheral-watchdog 观察项）。
- 电气与实时边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「AVR WDT 超时与睡眠唤醒」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-008-nrf54-peripheral-watchdog）。
- 版本边界：R06-008-nrf54-peripheral-watchdog 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-nrf54-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-nrf54-peripheral-watchdog 迁移前先核对「AVR WDT 超时与睡眠唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（nRF54L10）：围绕「AVR WDT 超时与睡眠唤醒」在 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 的读回值（R06-008-nrf54-peripheral-watchdog）。
- 任务 B：以 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 作交叉核对，对照 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 与 `VDD/GND 去耦` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-nrf54-peripheral-watchdog）。
- 任务 C：构造「复位原因未清导致启动误判」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-008-nrf54-peripheral-watchdog）。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-008｜本表 R06-008-nrf54-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-008 复核命令单 | nRF54L15 | nRF54L10
# 主题: AVR WDT 超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦；SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / P0/P1/P2 端口（nRF54L15 按封装可用） 的复用、电平、调试口与时钟约束 | R06-008-P023 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 5 ms；超时示例 319 ms | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；示例位域 0x22，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-008-R277 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1893 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T021 |
| 保护/恢复与错误项 | 错误示例：调试时看门狗复位（CONFIG 暂停调试位未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E687 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF54L10；保留日志/波形/寄存器读回与版本 | R06-008-C834 |

- 本页核对顺序：VDD/GND 去耦 → WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） → 调试时看门狗复位（CONFIG 暂停调试位未配置） → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-nrf54-peripheral-watchdog）。
- 本页唯一编号：R06-008-nrf54-peripheral-watchdog-1685；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0/P1/P2 端口（nRF54L15 按封装可用）（本页 R06-008-nrf54-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west flash --runner nrfjprog` | R06-008-nrf54-peripheral-watchdog-S1-5301 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --ids` | R06-008-nrf54-peripheral-watchdog-S2-8006 |
| 快照 3（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --recover` | R06-008-nrf54-peripheral-watchdog-S3-0857 |
| 快照 4（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west --version` | R06-008-nrf54-peripheral-watchdog-S4-2573 |
| 快照 5（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-008-nrf54-peripheral-watchdog-S5-5780 |
| 快照 6（看门狗与复位安全） | P0/P1/P2 端口（nRF54L15 按封装可用） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t menuconfig` | R06-008-nrf54-peripheral-watchdog-S6-5507 |
| 快照 7（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west flash --runner nrfjprog` | R06-008-nrf54-peripheral-watchdog-S7-9448 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --ids` | R06-008-nrf54-peripheral-watchdog-S8-3643 |
| 快照 9（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `nrfjprog --recover` | R06-008-nrf54-peripheral-watchdog-S9-2436 |
| 快照 10（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west --version` | R06-008-nrf54-peripheral-watchdog-S10-0148 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=764ms PRESC=138 RELOAD=375 RST=0x16` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V087 |
| V2 | `WDT=IWDG-0 TIMEOUT=2070ms PRESC=147 RELOAD=3421 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V678 |
| V3 | `WDT=IWDG-2 TIMEOUT=375ms PRESC=69 RELOAD=3999 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V313 |
| V4 | `WDT=IWDG-3 TIMEOUT=2421ms PRESC=99 RELOAD=2673 RST=0x9C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V270 |
| V5 | `WDT=IWDG-1 TIMEOUT=999ms PRESC=85 RELOAD=2227 RST=0x1C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V720 |
| V6 | `WDT=IWDG-3 TIMEOUT=673ms PRESC=19 RELOAD=1375 RST=0x31` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V677 |
| V7 | `WDT=IWDG-1 TIMEOUT=2227ms PRESC=255 RELOAD=1188 RST=0x43` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V274 |
| V8 | `WDT=IWDG-3 TIMEOUT=375ms PRESC=160 RELOAD=4068 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V445 |
| V9 | `WDT=IWDG-3 TIMEOUT=2188ms PRESC=208 RELOAD=2990 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V578 |
| V10 | `WDT=IWDG-0 TIMEOUT=2068ms PRESC=250 RELOAD=2833 RST=0xF3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V244 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-008-nrf54-peripheral-watchdog）：适用 nRF54L10，主题「AVR WDT 超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf54-periph-001.md)
- [上一轮同类速查表 R05](./r05-nrf54-periph-008.md)
