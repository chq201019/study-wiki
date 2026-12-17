---
title: "nRF5340 工具链命令速查表：Zephyr irq_lock 与互斥量（nRF5340 SoC（QKAA） · R06-007）"
description: "nRF5340 工具链命令速查表：Zephyr irq_lock 与互斥量；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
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
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：Zephyr irq_lock 与互斥量（nRF5340 SoC（QKAA） · R06-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-nrf53-toolchain-rtos

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R06-007-nrf53-toolchain-rtos）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-007-nrf53-toolchain-rtos）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-007-nrf53-toolchain-rtos）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-007-nrf53-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Zephyr irq_lock 与互斥量（本页 R06-007-nrf53-toolchain-rtos）
- 能力口径：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-007-nrf53-toolchain-rtos）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R06-007-nrf53-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-007-nrf53-toolchain-rtos）
- 本页编号：R06-007-nrf53-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Zephyr irq_lock 与互斥量**：nRF5340（适用 nRF5340 SoC（QKAA））运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Zephyr irq_lock 与互斥量」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-007-nrf53-toolchain-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-007-nrf53-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像；应用核运行用户线程，网络核运行无线协议栈，双核通过 ipc_service / MBOX 与共享内存通信；外设事件经 DPPIC 在本地互连，NVIC 优先级按 Zephyr DTS 设置，支持 TrustZone 安全/非安全分区； 本表焦点资源 `VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）` 与 `POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）` 用于「Zephyr irq_lock 与互斥量」的最小测试；nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-nrf53-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Zephyr irq_lock 与互斥量**：VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-007-nrf53-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜Zephyr irq_lock 与互斥量**：应用核/网络核 TIMER 与 RTC 时基/比较通道；POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源）；TIMER_MODE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件复核（本表 R06-007-nrf53-toolchain-rtos）。
5. **API/命令与工具链调用｜Zephyr irq_lock 与互斥量**：ipc_service_open_instance()；k_thread_create()；代表性命令 `west build -t rom_report`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-007-nrf53-toolchain-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TIMER_BITMODE、中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-nrf53-toolchain-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-nrf53-toolchain-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-007-nrf53-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-nrf53-toolchain-rtos）。
9. **错误码与现场定位｜Zephyr irq_lock 与互斥量**：中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）；devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；网络核镜像缺失导致协议栈/ipc_service 不可用；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER_MODE` 和 `west --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-007-nrf53-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 复核）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TIMER_BITMODE 与 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-007-nrf53-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-nrf53-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-nrf53-toolchain-rtos；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-nrf53-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（Zephyr irq_lock 与互斥量） | `west build -t rom_report` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-007 焦点: VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（Zephyr irq_lock 与互斥量） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-007 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（Zephyr irq_lock 与互斥量） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-007 焦点: P0.04–P0.07（普通 IO/DK LED 按键）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（Zephyr irq_lock 与互斥量） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-007 焦点: P0.09/P0.10（NFC 复用）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（Zephyr irq_lock 与互斥量） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-007 焦点: P0.11–P0.16（GPIOTE/普通 IO）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-007 · nRF5340 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: Zephyr irq_lock 与互斥量 | 适用: nRF5340 SoC（QKAA）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -t rom_report
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-007 rtos nrf53 done'
```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「Zephyr irq_lock 与互斥量」前，先读清 TIMER_BITMODE 与 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-007-nrf53-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-nrf53-toolchain-rtos）。

## 易错点与边界条件

- 中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）（本表 R06-007-nrf53-toolchain-rtos 观察项）。
- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-007-nrf53-toolchain-rtos 观察项）。
- 网络核镜像缺失导致协议栈/ipc_service 不可用（本篇 R06-007-nrf53-toolchain-rtos 观察项）。
- 复现边界：R06-007 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-nrf53-toolchain-rtos）。
- 版本边界：R06-007-nrf53-toolchain-rtos 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-nrf53-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-nrf53-toolchain-rtos 迁移前先核对「Zephyr irq_lock 与互斥量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMER_BITMODE 与 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（nRF5340 SoC（QKAA））：围绕「Zephyr irq_lock 与互斥量」在 TIMER_BITMODE 上搭建最小复验，记录 `west debug` 的输出，并比对 `GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）` 的读回值（R06-007-nrf53-toolchain-rtos）。
- 任务 B：以 中断优先级设置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） 作交叉排查，对照 `应用核/网络核 TIMER 与 RTC 时基/比较通道` 与 `P0.18（RESET 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-nrf53-toolchain-rtos）。
- 任务 C：构造「线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL）」边界场景，按本表定位步骤排查并用 `west build -t rom_report` 复验，保留修改前后寄存器/日志/波形截图（R06-007-nrf53-toolchain-rtos）。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：RTOS 内核与并发（交叉五类）｜R06-007｜本篇 R06-007-nrf53-toolchain-rtos｜核验人/日期：______。

```bash
# R06-007 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: Zephyr irq_lock 与互斥量 | 域: RTOS 内核与并发 | 焦点: TIMER_BITMODE
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.18（RESET 复用）；P0.25–P0.29（TWIM/SPI/PWM 常用） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 / VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 的复用、电平、调试口与时钟约束 | R06-007-P586 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 16 ms；超时示例 2933 ms | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE / GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；示例位域 0x3B，按 nRF5340 Product Specification v1.8 读回 | R06-007-R918 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1651 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T916 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E230 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回与版本 | R06-007-C687 |

- 本页核对顺序：P0.18（RESET 复用） → Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE → NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-nrf53-toolchain-rtos）。
- 本页唯一编号：R06-007-nrf53-toolchain-rtos-4736；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）（本页 R06-007-nrf53-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.25–P0.29（TWIM/SPI/PWM 常用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `nrfjprog --recover` | R06-007-nrf53-toolchain-rtos-S1-4373 |
| 快照 2（RTOS 内核与并发） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | TIMER_MODE | ipc_service_open_instance() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfutil device list` | R06-007-nrf53-toolchain-rtos-S2-6935 |
| 快照 3（RTOS 内核与并发） | P1.00–P1.15（应用核扩展端口 1） | TIMER_BITMODE | k_thread_create() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R06-007-nrf53-toolchain-rtos-S3-8143 |
| 快照 4（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west debug` | R06-007-nrf53-toolchain-rtos-S4-4993 |
| 快照 5（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west build -t ram_report` | R06-007-nrf53-toolchain-rtos-S5-0414 |
| 快照 6（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t rom_report` | R06-007-nrf53-toolchain-rtos-S6-1225 |
| 快照 7（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_msgq_put() / k_msgq_get() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west --version` | R06-007-nrf53-toolchain-rtos-S7-8538 |
| 快照 8（RTOS 内核与并发） | P0.04–P0.07（普通 IO/DK LED 按键） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 | k_timer_start() / k_timer_status_sync() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-007-nrf53-toolchain-rtos-S8-4505 |
| 快照 9（RTOS 内核与并发） | P0.09/P0.10（NFC 复用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | k_work_submit() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t menuconfig` | R06-007-nrf53-toolchain-rtos-S9-8992 |
| 快照 10（RTOS 内核与并发） | P0.11–P0.16（GPIOTE/普通 IO） | TIMER_MODE | k_sleep() / k_msleep() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-007-nrf53-toolchain-rtos-S10-0865 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-431 PRIO=18 STACK=3837 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V887 |
| V2 | `TASK=ctrl-317 PRIO=10 STACK=3428 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V158 |
| V3 | `TASK=ctrl-829 PRIO=9 STACK=987 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V252 |
| V4 | `TASK=ctrl-928 PRIO=8 STACK=1981 QUEUE=4 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V070 |
| V5 | `TASK=ctrl-747 PRIO=6 STACK=3700 QUEUE=4 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V986 |
| V6 | `TASK=ctrl-145 PRIO=13 STACK=3966 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V391 |
| V7 | `TASK=ctrl-852 PRIO=3 STACK=4268 QUEUE=23 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V675 |
| V8 | `TASK=ctrl-702 PRIO=17 STACK=3553 QUEUE=16 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V452 |
| V9 | `TASK=ctrl-416 PRIO=2 STACK=3106 QUEUE=10 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V264 |
| V10 | `TASK=ctrl-181 PRIO=15 STACK=1486 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V249 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-007-nrf53-toolchain-rtos）：适用 nRF5340 SoC（QKAA），主题「Zephyr irq_lock 与互斥量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-nrf53-toolchain-008.md)
- [上一轮同类速查表 R05](./r05-nrf53-toolchain-007.md)
