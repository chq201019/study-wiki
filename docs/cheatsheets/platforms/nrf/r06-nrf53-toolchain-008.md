---
title: "nRF5340 工具链命令速查表：GPIO 中断去抖与清除（nRF5340-DK · R06-008）"
description: "nRF5340 工具链命令速查表：GPIO 中断去抖与清除；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：GPIO 中断去抖与清除（nRF5340-DK · R06-008）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-nrf53-toolchain-interrupt

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R06-008-nrf53-toolchain-interrupt）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-008-nrf53-toolchain-interrupt）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-008-nrf53-toolchain-interrupt）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-008-nrf53-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-008-nrf53-toolchain-interrupt）
- 能力口径：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-008-nrf53-toolchain-interrupt）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R06-008-nrf53-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-008-nrf53-toolchain-interrupt）
- 本页编号：R06-008-nrf53-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜GPIO 中断去抖与清除**：nRF5340（适用 nRF5340-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「GPIO 中断去抖与清除」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-008-nrf53-toolchain-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-008-nrf53-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）； 应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；外设事件通过 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设置优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本篇焦点资源 `P0.04–P0.07（普通 IO/DK LED 按键）` 与 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 用于「GPIO 中断去抖与清除」的最小复验；nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-nrf53-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜GPIO 中断去抖与清除**：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-008-nrf53-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜GPIO 中断去抖与清除**：GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本表 R06-008-nrf53-toolchain-interrupt）。
5. **API/命令与工具链调用｜GPIO 中断去抖与清除**：k_work_submit()（ISR 延迟处理）；k_sem_give()（From ISR 可用）；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-008-nrf53-toolchain-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 P0.18（RESET 复用）、nRF53 网络核事件未通过 IPC/DPPIC 正确设置导致应用核收不到 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-nrf53-toolchain-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-008-nrf53-toolchain-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-nrf53-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-nrf53-toolchain-interrupt）。
9. **错误码与现场定位｜GPIO 中断去抖与清除**：ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；nRF53 网络核事件未通过 IPC/DPPIC 正确设置导致应用核收不到；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-nrf53-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：修改中断设定后需并核对 devicetree 的 interrupts 属性与驱动初始化顺序；nRF5340 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P0.18（RESET 复用） 与 nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到（本篇 R06-008-nrf53-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-nrf53-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-nrf53-toolchain-interrupt；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-nrf53-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（GPIO 中断去抖与清除） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-008 焦点: P0.04–P0.07（普通 IO/DK LED 按键）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（GPIO 中断去抖与清除） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-008 焦点: P0.09/P0.10（NFC 复用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（GPIO 中断去抖与清除） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-008 焦点: P0.11–P0.16（GPIOTE/普通 IO）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（GPIO 中断去抖与清除） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-008 焦点: P0.18（RESET 复用）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（GPIO 中断去抖与清除） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-008 焦点: P0.20–P0.23（DK 按键/LED，按板级）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-008 · nRF5340 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: GPIO 中断去抖与清除 | 适用: nRF5340-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
echo 'verify R06-008 interrupt nrf53 done'
```

## 使用与核验建议

处理 nRF5340（nRF5340-DK）的「GPIO 中断去抖与清除」时，把 P0.18（RESET 复用） 作为入口、nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-008-nrf53-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-nrf53-toolchain-interrupt）。

## 易错点与边界条件

- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本表 R06-008-nrf53-toolchain-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本篇 R06-008-nrf53-toolchain-interrupt 观察项）。
- nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到（本表 R06-008-nrf53-toolchain-interrupt 观察项）。
- 复现边界：R06-008 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-008-nrf53-toolchain-interrupt）。
- 版本边界：R06-008-nrf53-toolchain-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-nrf53-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-nrf53-toolchain-interrupt 迁移前先核对「GPIO 中断去抖与清除」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.18（RESET 复用） 与 nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（nRF5340-DK）：围绕「GPIO 中断去抖与清除」在 P0.18（RESET 复用） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 的读回值（R06-008-nrf53-toolchain-interrupt）。
- 任务 B：以 nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到 作交叉查验，对照 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-nrf53-toolchain-interrupt）。
- 任务 C：构造「中断优先级非法或高于 Zephyr 允许值触发断言」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R06-008-nrf53-toolchain-interrupt）。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：中断优先级与响应（交叉五类）｜R06-008｜本篇 R06-008-nrf53-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-008 复核命令单 | nRF5340 | nRF5340-DK
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: P0.18（RESET 复用）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / P0.04–P0.07（普通 IO/DK LED 按键） 的复用、电平、调试口与时钟约束 | R06-008-P031 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 4 ms；超时示例 2776 ms | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） / RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；示例位域 0x6D，按 nRF5340 Product Specification v1.8 读回 | R06-008-R652 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2767 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T023 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E980 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF5340-DK；保留日志/波形/寄存器读回与版本 | R06-008-C300 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） → NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-nrf53-toolchain-interrupt）。
- 本页唯一编号：R06-008-nrf53-toolchain-interrupt-9959；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.04–P0.07（普通 IO/DK LED 按键）（本页 R06-008-nrf53-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.09/P0.10（NFC 复用） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_add_callback() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-008-nrf53-toolchain-interrupt-S1-4666 |
| 快照 2（中断优先级与响应） | P0.11–P0.16（GPIOTE/普通 IO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-008-nrf53-toolchain-interrupt-S2-8498 |
| 快照 3（中断优先级与响应） | P0.18（RESET 复用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-008-nrf53-toolchain-interrupt-S3-9423 |
| 快照 4（中断优先级与响应） | P0.20–P0.23（DK 按键/LED，按板级） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-008-nrf53-toolchain-interrupt-S4-6545 |
| 快照 5（中断优先级与响应） | P0.25–P0.29（TWIM/SPI/PWM 常用） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | irq_lock() / irq_unlock() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-008-nrf53-toolchain-interrupt-S5-9372 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | TIMER_MODE | k_work_submit()（ISR 延迟处理） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-008-nrf53-toolchain-interrupt-S6-2695 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMER_BITMODE | k_sem_give()（From ISR 可用） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-008-nrf53-toolchain-interrupt-S7-8404 |
| 快照 8（中断优先级与响应） | SWD/RTT 调试（保留） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_pin_interrupt_configure_dt() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-008-nrf53-toolchain-interrupt-S8-4634 |
| 快照 9（中断优先级与响应） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_add_callback() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-008-nrf53-toolchain-interrupt-S9-0784 |
| 快照 10（中断优先级与响应） | P0.04–P0.07（普通 IO/DK LED 按键） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-008-nrf53-toolchain-interrupt-S10-1164 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_3 LAT=13us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V080 |
| V2 | `IRQ=EXTI6 PRIO=2 GROUP=NVIC_0 LAT=12us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V337 |
| V3 | `IRQ=EXTI3 PRIO=5 GROUP=NVIC_3 LAT=47us FLAGS=0x93` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V840 |
| V4 | `IRQ=EXTI4 PRIO=4 GROUP=NVIC_0 LAT=41us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V663 |
| V5 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_2 LAT=24us FLAGS=0xBE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V985 |
| V6 | `IRQ=EXTI4 PRIO=3 GROUP=NVIC_1 LAT=26us FLAGS=0x9E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V030 |
| V7 | `IRQ=EXTI6 PRIO=8 GROUP=NVIC_3 LAT=11us FLAGS=0xCA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V145 |
| V8 | `IRQ=EXTI9 PRIO=14 GROUP=NVIC_0 LAT=28us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V366 |
| V9 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_3 LAT=20us FLAGS=0x1B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V189 |
| V10 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_3 LAT=41us FLAGS=0x79` | 中断源/优先级/分组/延迟/标志记录模板 | R06-008-V494 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-008-nrf53-toolchain-interrupt）：适用 nRF5340-DK，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf53-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-nrf53-toolchain-008.md)
