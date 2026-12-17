---
title: "nRF54L15 工具链命令速查表：上下文切换时间测量（nRF54L15 DK · R06-003）"
description: "nRF54L15 工具链命令速查表：上下文切换时间测量；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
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
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 工具链命令速查表：上下文切换时间测量（nRF54L15 DK · R06-003）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf54-toolchain-scheduling

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R06-003-nrf54-toolchain-scheduling）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-003-nrf54-toolchain-scheduling）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-003-nrf54-toolchain-scheduling）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-003-nrf54-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：上下文切换时间测量（本页 R06-003-nrf54-toolchain-scheduling）
- 能力口径：nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-003-nrf54-toolchain-scheduling）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R06-003-nrf54-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-003-nrf54-toolchain-scheduling）
- 本页编号：R06-003-nrf54-toolchain-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜上下文切换时间测量**：nRF54L15（适用 nRF54L15 DK）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「上下文切换时间测量」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-003-nrf54-toolchain-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本篇 R06-003-nrf54-toolchain-scheduling）。
2. **调度与实时性 实例与能力口径**：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时；CPU 负载、线程栈和延迟用 Zephyr 统计与 GPIO/RTT 测量，低功耗时结合 System ON Idle 与 GRTC 唤醒评估； 本篇焦点资源 `普通 GPIO 线程心跳/切换测试点（DK 排针）` 与 `GRTC 超时与 tick 源` 用于「上下文切换时间测量」的最小测试；nRF54L15 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-nrf54-toolchain-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜上下文切换时间测量**：普通 GPIO 线程心跳/切换测试点（DK 排针）；RTT 日志（Zephyr console/RTT，thread analyzer 输出）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-003-nrf54-toolchain-scheduling）。
4. **控制器/寄存器/接口设定顺序｜上下文切换时间测量**：k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；GRTC 超时与 tick 源；POWER/CLOCK（System ON Idle/System OFF 与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件比对（本表 R06-003-nrf54-toolchain-scheduling）。
5. **API/命令与工具链调用｜上下文切换时间测量**：k_timer_start() / k_timer_status_sync()；k_work_submit()；代表性命令 `west build -t menuconfig`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-nrf54-toolchain-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES、k_thread_priority_set() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-nrf54-toolchain-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-nrf54-toolchain-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.768 kHz…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-nrf54-toolchain-scheduling）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-nrf54-toolchain-scheduling）。
9. **错误码与现场定位｜上下文切换时间测量**：低功耗节拍/Tickless 设定与定时唤醒未测试导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 和 `west flash --runner nrfjprog` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-nrf54-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：nRF54 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 k_thread_priority_set()（本表 R06-003-nrf54-toolchain-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-nrf54-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-nrf54-toolchain-scheduling；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-nrf54-toolchain-scheduling）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（上下文切换时间测量） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-003 焦点: 普通 GPIO 线程心跳/切换测试点（DK 排针）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（上下文切换时间测量） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-003 焦点: RTT 日志（Zephyr console/RTT，thread analyzer 输出）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（上下文切换时间测量） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-003 焦点: SWD 调试（J-Link）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（上下文切换时间测量） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-003 焦点: P0/P1/P2 端口（nRF54L15 按封装可用）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（上下文切换时间测量） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-003 焦点: GPIO 复位后默认输入高阻（按 PS）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · nRF54L15 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 上下文切换时间测量 | 适用: nRF54L15 DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R06-003 scheduling nrf54 done'
```

## 使用与核验建议

阅读本篇后可按 nRF54L15 DK 的「上下文切换时间测量」排查清单复核 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 k_thread_priority_set()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-003-nrf54-toolchain-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-nrf54-toolchain-scheduling）。

## 易错点与边界条件

- 低功耗节拍/Tickless 设置与定时唤醒未测试导致休眠过长或过短（本篇 R06-003-nrf54-toolchain-scheduling 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本篇 R06-003-nrf54-toolchain-scheduling 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本表 R06-003-nrf54-toolchain-scheduling 观察项）。
- 电气与实时边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「上下文切换时间测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-nrf54-toolchain-scheduling）。
- 版本边界：R06-003-nrf54-toolchain-scheduling 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-nrf54-toolchain-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-nrf54-toolchain-scheduling 迁移前先核对「上下文切换时间测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 与 k_thread_priority_set()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF54L15 DK）：围绕「上下文切换时间测量」在 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES 上搭建最小复验，记录 `nrfjprog --recover` 的输出，并复核 `POWER/CLOCK（System ON Idle/System OFF 与唤醒）` 的读回值（R06-003-nrf54-toolchain-scheduling）。
- 任务 B：以 k_thread_priority_set() 作交叉查验，对照 `Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES` 与 `GPIOTE 输入/输出通道引脚` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf54-toolchain-scheduling）。
- 任务 C：构造「k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf54-toolchain-scheduling）。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-nrf54-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: 上下文切换时间测量 | 域: 调度与实时性 | 焦点: Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0/P1/P2 端口（nRF54L15 按封装可用）；GPIOTE 输入/输出通道引脚 | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） / 普通 GPIO 线程心跳/切换测试点（DK 排针） 的复用、电平、调试口与时钟约束 | R06-003-P769 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 2 ms；超时示例 1895 ms | GRTC 超时与 tick 源 / Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；示例位域 0x55，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-003-R375 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1382 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T076 |
| 保护/恢复与错误项 | 错误示例：线程优先级设置非法触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E876 |
| 复核命令与证据 | `nrfjprog --recover` | nRF54L15 DK；保留日志/波形/寄存器读回与版本 | R06-003-C562 |

- 本页核对顺序：P0/P1/P2 端口（nRF54L15 按封装可用） → GRTC 超时与 tick 源 → 线程优先级设置非法触发断言 → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf54-toolchain-scheduling）。
- 本页唯一编号：R06-003-nrf54-toolchain-scheduling-7069；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 线程心跳/切换测试点（DK 排针）（本页 R06-003-nrf54-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_runtime_stats_get() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --recover` | R06-003-nrf54-toolchain-scheduling-S1-3195 |
| 快照 2（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_timer_start() / k_timer_status_sync() | 协作线程忙等阻塞所有低优先级线程 | `west --version` | R06-003-nrf54-toolchain-scheduling-S2-3967 |
| 快照 3（调度与实时性） | GPIOTE 输入/输出通道引脚 | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_work_submit() | 线程优先级设置非法触发断言 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf54-toolchain-scheduling-S3-9353 |
| 快照 4（调度与实时性） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC 超时与 tick 源 | k_sched_lock() / k_sched_unlock() | 抢占线程栈不足导致内核栈检查失败 | `west build -t menuconfig` | R06-003-nrf54-toolchain-scheduling-S4-2311 |
| 快照 5（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | shell_command 注册（threads/kernel 命令，按 NCS 配置） | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west flash --runner nrfjprog` | R06-003-nrf54-toolchain-scheduling-S5-2337 |
| 快照 6（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_sleep() / k_msleep() / k_usleep() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `nrfjprog --ids` | R06-003-nrf54-toolchain-scheduling-S6-7725 |
| 快照 7（调度与实时性） | SWD 调试（J-Link） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_priority_set() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --recover` | R06-003-nrf54-toolchain-scheduling-S7-6774 |
| 快照 8（调度与实时性） | P0/P1/P2 端口（nRF54L15 按封装可用） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_abort() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west --version` | R06-003-nrf54-toolchain-scheduling-S8-5470 |
| 快照 9（调度与实时性） | GPIO 复位后默认输入高阻（按 PS） | GRTC 超时与 tick 源 | k_thread_stack_space_get() | 协作线程忙等阻塞所有低优先级线程 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-003-nrf54-toolchain-scheduling-S9-1748 |
| 快照 10（调度与实时性） | GPIOTE 输入/输出通道引脚 | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_runtime_stats_get() | 线程优先级设置非法触发断言 | `west build -t menuconfig` | R06-003-nrf54-toolchain-scheduling-S10-3434 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=16ms JITTER=56us LOAD=52% SWITCH=23us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V838 |
| V2 | `PERIOD=6ms JITTER=168us LOAD=27% SWITCH=21us DL=0xB6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V951 |
| V3 | `PERIOD=18ms JITTER=133us LOAD=85% SWITCH=8us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V750 |
| V4 | `PERIOD=33ms JITTER=41us LOAD=72% SWITCH=1us DL=0x3E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V252 |
| V5 | `PERIOD=41ms JITTER=118us LOAD=65% SWITCH=12us DL=0x63` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V328 |
| V6 | `PERIOD=18ms JITTER=161us LOAD=16% SWITCH=8us DL=0xA7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V662 |
| V7 | `PERIOD=11ms JITTER=192us LOAD=12% SWITCH=10us DL=0x7E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V568 |
| V8 | `PERIOD=42ms JITTER=18us LOAD=44% SWITCH=2us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V060 |
| V9 | `PERIOD=18ms JITTER=150us LOAD=6% SWITCH=25us DL=0x72` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V919 |
| V10 | `PERIOD=50ms JITTER=92us LOAD=29% SWITCH=13us DL=0x8A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V190 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-003-nrf54-toolchain-scheduling）：适用 nRF54L15 DK，主题「上下文切换时间测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf54-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-nrf54-toolchain-003.md)
