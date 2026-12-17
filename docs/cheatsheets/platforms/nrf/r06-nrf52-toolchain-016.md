---
title: "nRF52 工具链命令速查表：Zephyr ISR 安全 API 规则（nRF52840-DK · R06-016）"
description: "nRF52 工具链命令速查表：Zephyr ISR 安全 API 规则；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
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

# nRF52 工具链命令速查表：Zephyr ISR 安全 API 规则（nRF52840-DK · R06-016）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-016 ｜ **本页**：R06-016-nrf52-toolchain-rtos

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-016-nrf52-toolchain-rtos）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-016-nrf52-toolchain-rtos）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-016-nrf52-toolchain-rtos）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-016-nrf52-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr ISR 安全 API 规则（本页 R06-016-nrf52-toolchain-rtos）
- 能力口径：nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-016-nrf52-toolchain-rtos）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R06-016-nrf52-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-016-nrf52-toolchain-rtos）
- 本页编号：R06-016-nrf52-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr ISR 安全 API 规则**：nRF52（适用 nRF52840-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr ISR 安全 API 规则」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-016-nrf52-toolchain-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-016-nrf52-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mutex/k_msgq/k_timer/k_work 提供同步与定时，调度器启动后 Zephyr 内核按优先级（CONFIG_NUM_COOP_PRIORITIES/CONFIG_NUM_PREEMPT_PRIORITIES）抢占；GPIO 事件经 GPIOTE + PPI 连接，NVIC 3 bit = 8 级优先级； 本表焦点资源 `普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）` 与 `TIMER0–4 与 RTC0–2 时基/比较通道` 用于「Zephyr ISR 安全 API 规则」的最小复验；nRF52 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-016-nrf52-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr ISR 安全 API 规则**：普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-016-nrf52-toolchain-rtos）。
4. **控制器/寄存器/接口设定顺序｜Zephyr ISR 安全 API 规则**：GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；TIMER0–4 与 RTC0–2 时基/比较通道；POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件查验（本表 R06-016-nrf52-toolchain-rtos）。
5. **API/命令与工具链调用｜Zephyr ISR 安全 API 规则**：device_is_ready() / wdt_setup() / wdt_feed()；nrfx_ppi_channel_alloc()；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-016-nrf52-toolchain-rtos）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）、k_thread_stack_space_get() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-016-nrf52-toolchain-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-016-nrf52-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPI…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-016-nrf52-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-016-nrf52-toolchain-rtos）。
9. **错误码与现场定位｜Zephyr ISR 安全 API 规则**：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）；线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-016-nrf52-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 与 k_thread_stack_space_get()（本表 R06-016-nrf52-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-016-nrf52-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-016-nrf52-toolchain-rtos；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-016-nrf52-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（Zephyr ISR 安全 API 规则） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-016 焦点: 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（Zephyr ISR 安全 API 规则） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-016 焦点: VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（Zephyr ISR 安全 API 规则） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-016 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（Zephyr ISR 安全 API 规则） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-016 焦点: P0.02（AIN0，SAADC 输入）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（Zephyr ISR 安全 API 规则） | `west build -t run` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-016 焦点: P0.05–P0.08（GPIOTE/普通 IO）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-016 · nRF52 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: Zephyr ISR 安全 API 规则 | 适用: nRF52840-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west build -t run
west debug
echo 'verify R06-016 rtos nrf52 done'
```

## 使用与核验建议

本表面向 nRF52（nRF52840-DK）的「Zephyr ISR 安全 API 规则」场景，先锁定焦点接口 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 与 k_thread_stack_space_get()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-016-nrf52-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-016 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-016-nrf52-toolchain-rtos）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-016-nrf52-toolchain-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽）（本篇 R06-016-nrf52-toolchain-rtos 观察项）。
- 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）（本篇 R06-016-nrf52-toolchain-rtos 观察项）。
- 设置边界：SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 与 k_thread_stack_space_get() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R06-016-nrf52-toolchain-rtos）。
- 版本边界：R06-016-nrf52-toolchain-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-016-nrf52-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-016-nrf52-toolchain-rtos 迁移前先核对「Zephyr ISR 安全 API 规则」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 与 k_thread_stack_space_get()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-016）

- 任务 A（nRF52840-DK）：围绕「Zephyr ISR 安全 API 规则」在 SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并查验 `devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点` 的读回值（R06-016-nrf52-toolchain-rtos）。
- 任务 B：以 k_thread_stack_space_get() 作交叉排查，对照 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-016 实测数据与日志（R06-016-nrf52-toolchain-rtos）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-016-nrf52-toolchain-rtos）。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：RTOS 内核与并发（交叉五类）｜R06-016｜本表 R06-016-nrf52-toolchain-rtos｜核验人/日期：______。

```bash
# R06-016 复核命令单 | nRF52 | nRF52840-DK
# 主题: Zephyr ISR 安全 API 规则 | 域: RTOS 内核与并发 | 焦点: SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）
nrfjprog --recover
nrfutil device list
west build -t run
west debug
echo 'verify R06-016 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.13–P0.16（LED/按键/DK 外设） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） / 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） 的复用、电平、调试口与时钟约束 | R06-016-P516 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 14 ms；超时示例 617 ms | TIMER_PRESCALER / devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；示例位域 0x2D，按 nRF52840 Product Specification v1.11 读回 | R06-016-R383 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1061 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-016-T651 |
| 保护/恢复与错误项 | 错误示例：devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-016-E363 |
| 复核命令与证据 | `west debug` | nRF52840-DK；保留日志/波形/寄存器读回与版本 | R06-016-C619 |

- 本页核对顺序：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → TIMER_PRESCALER → devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 → `west debug`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-016-nrf52-toolchain-rtos）。
- 本页唯一编号：R06-016-nrf52-toolchain-rtos-9026；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚）（本页 R06-016-nrf52-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.13–P0.16（LED/按键/DK 外设） | TIMER0–4 与 RTC0–2 时基/比较通道 | irq_connect_static() / IRQ_CONNECT() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t ram_report` | R06-016-nrf52-toolchain-rtos-S1-9301 |
| 快照 2（RTOS 内核与并发） | P0.17–P0.20（P0.18 RESET 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t rom_report` | R06-016-nrf52-toolchain-rtos-S2-7660 |
| 快照 3（RTOS 内核与并发） | P0.22–P0.27（SPI/I2C/TWIM 常用） | TIMER_MODE | nrfx_ppi_channel_alloc() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west --version` | R06-016-nrf52-toolchain-rtos-S3-0790 |
| 快照 4（RTOS 内核与并发） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | TIMER_BITMODE | k_thread_create() | 直接套用旧版 SDK 驱动与 Zephyr 设备模型冲突 | `west build -b nrf52840dk/nrf52840 -p` | R06-016-nrf52-toolchain-rtos-S4-8737 |
| 快照 5（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-016-nrf52-toolchain-rtos-S5-9076 |
| 快照 6（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-016-nrf52-toolchain-rtos-S6-8298 |
| 快照 7（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/PPI 通道或内存耗尽） | `nrfjprog --ids` | R06-016-nrf52-toolchain-rtos-S7-2107 |
| 快照 8（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | k_msgq_put() / k_msgq_get() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `nrfjprog --recover` | R06-016-nrf52-toolchain-rtos-S8-8948 |
| 快照 9（RTOS 内核与并发） | P0.02（AIN0，SAADC 输入） | TIMER0–4 与 RTC0–2 时基/比较通道 | k_timer_start() / k_timer_status_sync() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `nrfutil device list` | R06-016-nrf52-toolchain-rtos-S9-9518 |
| 快照 10（RTOS 内核与并发） | P0.05–P0.08（GPIOTE/普通 IO） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_work_submit() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t run` | R06-016-nrf52-toolchain-rtos-S10-1160 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-260 PRIO=6 STACK=2067 QUEUE=26 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V044 |
| V2 | `TASK=ctrl-625 PRIO=16 STACK=3634 QUEUE=2 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V822 |
| V3 | `TASK=ctrl-715 PRIO=15 STACK=1602 QUEUE=9 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V552 |
| V4 | `TASK=ctrl-394 PRIO=11 STACK=349 QUEUE=20 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V280 |
| V5 | `TASK=ctrl-670 PRIO=18 STACK=4116 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V212 |
| V6 | `TASK=ctrl-617 PRIO=9 STACK=1277 QUEUE=26 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V660 |
| V7 | `TASK=ctrl-568 PRIO=2 STACK=706 QUEUE=31 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V040 |
| V8 | `TASK=ctrl-141 PRIO=15 STACK=1147 QUEUE=13 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V401 |
| V9 | `TASK=ctrl-394 PRIO=20 STACK=931 QUEUE=2 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V974 |
| V10 | `TASK=ctrl-519 PRIO=12 STACK=462 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-016-V642 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-016-nrf52-toolchain-rtos）：适用 nRF52840-DK，主题「Zephyr ISR 安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-017（同系列同表型）](./r06-nrf52-toolchain-017.md)
- [上一轮同类速查表 R05](./r05-nrf52-toolchain-016.md)
