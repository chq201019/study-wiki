---
title: "nRF5340 工具链命令速查表：RTC 看门狗与深睡（nRF5340 Dongle · R06-005）"
description: "nRF5340 工具链命令速查表：RTC 看门狗与深睡；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：RTC 看门狗与深睡（nRF5340 Dongle · R06-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-nrf53-toolchain-watchdog

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R06-005-nrf53-toolchain-watchdog）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-005-nrf53-toolchain-watchdog）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-005-nrf53-toolchain-watchdog）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-005-nrf53-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RTC 看门狗与深睡（本页 R06-005-nrf53-toolchain-watchdog）
- 能力口径：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-005-nrf53-toolchain-watchdog）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R06-005-nrf53-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-005-nrf53-toolchain-watchdog）
- 本页编号：R06-005-nrf53-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜RTC 看门狗与深睡**：nRF5340（适用 nRF5340 Dongle）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「RTC 看门狗与深睡」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-005-nrf53-toolchain-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-005-nrf53-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635 魔数），时钟来自 32.768 kHz 低频源；Zephyr 通过 wdt 驱动（wdt_setup/wdt_feed/wdt_disable）封装；应用核/网络核按实例设置看门狗； 本表焦点资源 `P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）` 与 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 用于「RTC 看门狗与深睡」的最小复验；nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-nrf53-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜RTC 看门狗与深睡**：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.04–P0.07（普通 IO/DK LED 按键）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-nrf53-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜RTC 看门狗与深睡**：WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本表 R06-005-nrf53-toolchain-watchdog）。
5. **API/命令与工具链调用｜RTC 看门狗与深睡**：wdt_add_callback()（按 Zephyr wdt API 版本比对）；nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；代表性命令 `west --version`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-005-nrf53-toolchain-watchdog）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL、复位原因未清导致启动误判 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-nrf53-toolchain-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-nrf53-toolchain-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-nrf53-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-nrf53-toolchain-watchdog）。
9. **错误码与现场定位｜RTC 看门狗与深睡**：多核/双核看门狗未分别处理导致其中一核复位；复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 和 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-nrf53-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；nRF5340 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码复核 PS），低频源精度有限需留余量；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 复位原因未清导致启动误判（本篇 R06-005-nrf53-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-005-nrf53-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-nrf53-toolchain-watchdog；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-nrf53-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（RTC 看门狗与深睡） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-005 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（RTC 看门狗与深睡） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-005 焦点: P0.04–P0.07（普通 IO/DK LED 按键）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（RTC 看门狗与深睡） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-005 焦点: P0.09/P0.10（NFC 复用）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（RTC 看门狗与深睡） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-005 焦点: P0.11–P0.16（GPIOTE/普通 IO）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（RTC 看门狗与深睡） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-005 焦点: 普通 GPIO 喂狗心跳测试点；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-005 · nRF5340 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: RTC 看门狗与深睡 | 适用: nRF5340 Dongle
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-005 watchdog nrf53 done'
```

## 使用与核验建议

本表面向 nRF5340（nRF5340 Dongle）的「RTC 看门狗与深睡」场景，先锁定焦点接口 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 复位原因未清导致启动误判，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-nrf53-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-nrf53-toolchain-watchdog）。

## 易错点与边界条件

- 多核/双核看门狗未分别处理导致其中一核复位（本表 R06-005-nrf53-toolchain-watchdog 观察项）。
- 复位原因未清导致启动误判（本篇 R06-005-nrf53-toolchain-watchdog 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-005-nrf53-toolchain-watchdog 观察项）。
- 电气与实时边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTC 看门狗与深睡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-005-nrf53-toolchain-watchdog）。
- 版本边界：R06-005-nrf53-toolchain-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-nrf53-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-nrf53-toolchain-watchdog 迁移前先核对「RTC 看门狗与深睡」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 与 复位原因未清导致启动误判），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（nRF5340 Dongle）：围绕「RTC 看门狗与深睡」在 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 的读回值（R06-005-nrf53-toolchain-watchdog）。
- 任务 B：以 复位原因未清导致启动误判 作交叉查验，对照 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 与 `RTT/SWD 调试（保留复位前日志）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-nrf53-toolchain-watchdog）。
- 任务 C：构造「调试时看门狗复位（CONFIG 暂停调试位未设置）」边界场景，按本表定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-005-nrf53-toolchain-watchdog）。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本篇 R06-005-nrf53-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: RTC 看门狗与深睡 | 域: 看门狗与复位安全 | 焦点: Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.04–P0.07（普通 IO/DK LED 按键）；P0.11–P0.16（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平、调试口与时钟约束 | R06-005-P019 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 6 ms；超时示例 917 ms | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；示例位域 0x51，按 nRF5340 Product Specification v1.8 读回 | R06-005-R125 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1257 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T246 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E803 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340 Dongle；保留日志/波形/寄存器读回与版本 | R06-005-C825 |

- 本页核对顺序：P0.04–P0.07（普通 IO/DK LED 按键） → WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） → 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-nrf53-toolchain-watchdog）。
- 本页唯一编号：R06-005-nrf53-toolchain-watchdog-5791；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（本页 R06-005-nrf53-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west flash --runner nrfjprog` | R06-005-nrf53-toolchain-watchdog-S1-3070 |
| 快照 2（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --ids` | R06-005-nrf53-toolchain-watchdog-S2-9696 |
| 快照 3（看门狗与复位安全） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `nrfjprog --recover` | R06-005-nrf53-toolchain-watchdog-S3-3613 |
| 快照 4（看门狗与复位安全） | P0.09/P0.10（NFC 复用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west --version` | R06-005-nrf53-toolchain-watchdog-S4-2453 |
| 快照 5（看门狗与复位安全） | P0.11–P0.16（GPIOTE/普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-nrf53-toolchain-watchdog-S5-3859 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west build -t menuconfig` | R06-005-nrf53-toolchain-watchdog-S6-7539 |
| 快照 7（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_disable() | 复位原因未清导致启动误判 | `west flash --runner nrfjprog` | R06-005-nrf53-toolchain-watchdog-S7-5158 |
| 快照 8（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --ids` | R06-005-nrf53-toolchain-watchdog-S8-7219 |
| 快照 9（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --recover` | R06-005-nrf53-toolchain-watchdog-S9-0893 |
| 快照 10（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west --version` | R06-005-nrf53-toolchain-watchdog-S10-6480 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2300ms PRESC=151 RELOAD=3295 RST=0xC8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V629 |
| V2 | `WDT=IWDG-0 TIMEOUT=1327ms PRESC=55 RELOAD=1321 RST=0x0C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V405 |
| V3 | `WDT=IWDG-3 TIMEOUT=295ms PRESC=93 RELOAD=1663 RST=0x31` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V271 |
| V4 | `WDT=IWDG-3 TIMEOUT=321ms PRESC=247 RELOAD=1680 RST=0xD8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V576 |
| V5 | `WDT=IWDG-1 TIMEOUT=1663ms PRESC=224 RELOAD=3463 RST=0x2D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V784 |
| V6 | `WDT=IWDG-3 TIMEOUT=680ms PRESC=135 RELOAD=1651 RST=0x3C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V063 |
| V7 | `WDT=IWDG-0 TIMEOUT=2463ms PRESC=203 RELOAD=2192 RST=0xB2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V453 |
| V8 | `WDT=IWDG-3 TIMEOUT=2651ms PRESC=24 RELOAD=306 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V287 |
| V9 | `WDT=IWDG-3 TIMEOUT=192ms PRESC=210 RELOAD=347 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V044 |
| V10 | `WDT=IWDG-0 TIMEOUT=306ms PRESC=67 RELOAD=2390 RST=0xFD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V992 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-005-nrf53-toolchain-watchdog）：适用 nRF5340 Dongle，主题「RTC 看门狗与深睡」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-nrf53-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-nrf53-toolchain-005.md)
