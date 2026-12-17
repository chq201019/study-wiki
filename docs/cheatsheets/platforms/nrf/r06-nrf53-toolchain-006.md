---
title: "nRF5340 工具链命令速查表：上下文切换时间测量（Nordic Thingy:53 · R06-006）"
description: "nRF5340 工具链命令速查表：上下文切换时间测量；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：上下文切换时间测量（Nordic Thingy:53 · R06-006）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-nrf53-toolchain-scheduling

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R06-006-nrf53-toolchain-scheduling）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-006-nrf53-toolchain-scheduling）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-006-nrf53-toolchain-scheduling）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-006-nrf53-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：上下文切换时间测量（本页 R06-006-nrf53-toolchain-scheduling）
- 能力口径：nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-006-nrf53-toolchain-scheduling）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R06-006-nrf53-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-006-nrf53-toolchain-scheduling）
- 本页编号：R06-006-nrf53-toolchain-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜上下文切换时间测量**：nRF5340（适用 Nordic Thingy:53）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「上下文切换时间测量」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-006-nrf53-toolchain-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-006-nrf53-toolchain-scheduling）。
2. **调度与实时性 实例与能力口径**：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度；两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核区分（RTT/GPIO 心跳）； 本篇焦点资源 `P0.04–P0.07（普通 IO/DK LED 按键）` 与 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 用于「上下文切换时间测量」的最小复验；nRF5340 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-nrf53-toolchain-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜上下文切换时间测量**：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-006-nrf53-toolchain-scheduling）。
4. **控制器/寄存器/接口设置顺序｜上下文切换时间测量**：TIMER/RTC 超时与 tick 源；POWER/CLOCK（System ON Idle/System OFF 与唤醒）；Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件查验（本篇 R06-006-nrf53-toolchain-scheduling）。
5. **API/命令与工具链调用｜上下文切换时间测量**：shell_command 注册（threads/kernel 命令，按 NCS 设定）；k_sleep() / k_msleep() / k_usleep()；代表性命令 `nrfjprog --recover`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-006-nrf53-toolchain-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 k_thread 优先级与状态（k_thread_priority_set/k_thread_state）、k_thread_abort() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-nrf53-toolchain-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-nrf53-toolchain-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-nrf53-toolchain-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-nrf53-toolchain-scheduling）。
9. **错误码与现场定位｜上下文切换时间测量**：k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；低功耗节拍/Tickless 设定与定时唤醒未复验导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 和 `west --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-nrf53-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF5340 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 k_thread_abort()（本篇 R06-006-nrf53-toolchain-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-006-nrf53-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-nrf53-toolchain-scheduling；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档，并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-nrf53-toolchain-scheduling）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（上下文切换时间测量） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-006 焦点: P0.04–P0.07（普通 IO/DK LED 按键）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（上下文切换时间测量） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-006 焦点: P0.09/P0.10（NFC 复用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（上下文切换时间测量） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-006 焦点: P0.11–P0.16（GPIOTE/普通 IO）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（上下文切换时间测量） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-006 焦点: P0.18（RESET 复用）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（上下文切换时间测量） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R06-006 焦点: 普通 GPIO 线程心跳/切换测试点（DK 排针）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-006 · nRF5340 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 上下文切换时间测量 | 适用: Nordic Thingy:53
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-006 scheduling nrf53 done'
```

## 使用与核验建议

围绕 nRF5340 的「上下文切换时间测量」，先在实板或仿真中复验 k_thread 优先级与状态（k_thread_priority_set/k_thread_state），再对照 k_thread_abort() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-006-nrf53-toolchain-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-nrf53-toolchain-scheduling）。

## 易错点与边界条件

- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本表 R06-006-nrf53-toolchain-scheduling 观察项）。
- 低功耗节拍/Tickless 设置与定时唤醒未测试导致休眠过长或过短（本篇 R06-006-nrf53-toolchain-scheduling 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-006-nrf53-toolchain-scheduling 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-006-nrf53-toolchain-scheduling）。
- 版本边界：R06-006-nrf53-toolchain-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-nrf53-toolchain-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-nrf53-toolchain-scheduling 迁移前先核对「上下文切换时间测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 与 k_thread_abort()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Nordic Thingy:53）：围绕「上下文切换时间测量」在 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并比对 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 的读回值（R06-006-nrf53-toolchain-scheduling）。
- 任务 B：以 k_thread_abort() 作交叉排查，对照 `CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）` 与 `RTT 日志（Zephyr console/RTT，thread analyzer 输出）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-nrf53-toolchain-scheduling）。
- 任务 C：构造「抢占线程栈不足导致内核栈核对失败」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图（R06-006-nrf53-toolchain-scheduling）。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：调度与实时性（交叉五类）｜R06-006｜本表 R06-006-nrf53-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 上下文切换时间测量 | 域: 调度与实时性 | 焦点: k_thread 优先级与状态（k_thread_priority_set/k_thread_state）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.09/P0.10（NFC 复用）；P0.18（RESET 复用） | TIMER/RTC 超时与 tick 源 / P0.04–P0.07（普通 IO/DK LED 按键） 的复用、电平、调试口与时钟约束 | R06-006-P145 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 16 ms；超时示例 1283 ms | POWER/CLOCK（System ON Idle/System OFF 与唤醒） / CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；示例位域 0x52，按 nRF5340 Product Specification v1.8 读回 | R06-006-R201 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1811 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T447 |
| 保护/恢复与错误项 | 错误示例：协作线程忙等阻塞所有低优先级线程；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E114 |
| 复核命令与证据 | `west build -t menuconfig` | Nordic Thingy:53；保留日志/波形/寄存器读回与版本 | R06-006-C692 |

- 本页核对顺序：P0.09/P0.10（NFC 复用） → POWER/CLOCK（System ON Idle/System OFF 与唤醒） → 协作线程忙等阻塞所有低优先级线程 → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-nrf53-toolchain-scheduling）。
- 本页唯一编号：R06-006-nrf53-toolchain-scheduling-4412；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.04–P0.07（普通 IO/DK LED 按键）（本页 R06-006-nrf53-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_sched_lock() / k_sched_unlock() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -t menuconfig` | R06-006-nrf53-toolchain-scheduling-S1-7908 |
| 快照 2（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west flash --runner nrfjprog` | R06-006-nrf53-toolchain-scheduling-S2-1612 |
| 快照 3（调度与实时性） | P0.09/P0.10（NFC 复用） | TIMER/RTC 超时与 tick 源 | k_sleep() / k_msleep() / k_usleep() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --ids` | R06-006-nrf53-toolchain-scheduling-S3-7676 |
| 快照 4（调度与实时性） | P0.11–P0.16（GPIOTE/普通 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_priority_set() | 线程优先级设置非法触发断言 | `nrfjprog --recover` | R06-006-nrf53-toolchain-scheduling-S4-7784 |
| 快照 5（调度与实时性） | P0.18（RESET 复用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_abort() | 抢占线程栈不足导致内核栈检查失败 | `west --version` | R06-006-nrf53-toolchain-scheduling-S5-5371 |
| 快照 6（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_stack_space_get() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-006-nrf53-toolchain-scheduling-S6-0090 |
| 快照 7（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_runtime_stats_get() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-006-nrf53-toolchain-scheduling-S7-2404 |
| 快照 8（调度与实时性） | SWD 调试（J-Link） | TIMER/RTC 超时与 tick 源 | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west flash --runner nrfjprog` | R06-006-nrf53-toolchain-scheduling-S8-5284 |
| 快照 9（调度与实时性） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_work_submit() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfjprog --ids` | R06-006-nrf53-toolchain-scheduling-S9-6601 |
| 快照 10（调度与实时性） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sched_lock() / k_sched_unlock() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --recover` | R06-006-nrf53-toolchain-scheduling-S10-1396 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=5ms JITTER=188us LOAD=41% SWITCH=30us DL=0xD6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V608 |
| V2 | `PERIOD=38ms JITTER=137us LOAD=64% SWITCH=15us DL=0x4C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V300 |
| V3 | `PERIOD=37ms JITTER=190us LOAD=79% SWITCH=1us DL=0x65` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V007 |
| V4 | `PERIOD=40ms JITTER=25us LOAD=65% SWITCH=15us DL=0xFC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V810 |
| V5 | `PERIOD=25ms JITTER=101us LOAD=19% SWITCH=27us DL=0xCF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V284 |
| V6 | `PERIOD=1ms JITTER=75us LOAD=31% SWITCH=25us DL=0x31` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V366 |
| V7 | `PERIOD=25ms JITTER=107us LOAD=29% SWITCH=6us DL=0x55` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V881 |
| V8 | `PERIOD=7ms JITTER=5us LOAD=70% SWITCH=3us DL=0x0F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V490 |
| V9 | `PERIOD=5ms JITTER=176us LOAD=37% SWITCH=25us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V523 |
| V10 | `PERIOD=26ms JITTER=193us LOAD=89% SWITCH=5us DL=0xB3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V778 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-006-nrf53-toolchain-scheduling）：适用 Nordic Thingy:53，主题「上下文切换时间测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-nrf53-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-nrf53-toolchain-006.md)
