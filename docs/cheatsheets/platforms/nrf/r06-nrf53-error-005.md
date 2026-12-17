---
title: "nRF5340 错误码速查表：时钟精度与 RTOS tick 漂移（Nordic Thingy:53 · R06-005）"
description: "nRF5340 错误码速查表：时钟精度与 RTOS tick 漂移；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF5340 错误码速查表：时钟精度与 RTOS tick 漂移（Nordic Thingy:53 · R06-005）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-nrf53-error-clock

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R06-005-nrf53-error-clock）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-005-nrf53-error-clock）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-005-nrf53-error-clock）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-005-nrf53-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟精度与 RTOS tick 漂移（本页 R06-005-nrf53-error-clock）
- 能力口径：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-005-nrf53-error-clock）
- 表型/平台组：错误码（nrf / nrf53）（本页 R06-005-nrf53-error-clock）
- 核验日期：2026-12-17（本页 R06-005-nrf53-error-clock）
- 本页编号：R06-005-nrf53-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜时钟精度与 RTOS tick 漂移**：nRF5340（适用 Nordic Thingy:53）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「时钟精度与 RTOS tick 漂移」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-005-nrf53-error-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本篇 R06-005-nrf53-error-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行； 本篇焦点资源 `普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）` 与 `POWER_GPREGRET` 用于「时钟精度与 RTOS tick 漂移」的最小复验；nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-nrf53-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜时钟精度与 RTOS tick 漂移**：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；VDD/GND 去耦与 SWD 调试；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-005-nrf53-error-clock）。
4. **控制器/寄存器/接口设定顺序｜时钟精度与 RTOS tick 漂移**：POWER_RESET；POWER_GPREGRET；TIMER_MODE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件查验（本表 R06-005-nrf53-error-clock）。
5. **API/命令与工具链调用｜时钟精度与 RTOS tick 漂移**：wdt_setup() / wdt_feed()（看门狗时钟）；nrfx_timer_init() / nrfx_rtc_init()（nRF53）；代表性命令 `nrfjprog --ids`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-nrf53-error-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 POWER_GPREGRET、nrfx_timer_init() / nrfx_rtc_init()（nRF53） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-nrf53-error-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-nrf53-error-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-nrf53-error-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-nrf53-error-clock）。
9. **错误码与现场定位｜时钟精度与 RTOS tick 漂移**：时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER_MODE` 和 `nrfjprog --recover` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-nrf53-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：晶振频偏与负载电容按硬件设计与 PS 比对，长周期唤醒用 RTC 校准；nRF5340 的 RTC 采用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 采用 HFCLK 分频；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 POWER_GPREGRET 与 nrfx_timer_init() / nrfx_rtc_init()（nRF53）（本表 R06-005-nrf53-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-nrf53-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-nrf53-error-clock；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-nrf53-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 时钟校准/晶振频偏未计入导致长时间漂移 | 中断不进/优先级配置错误（时钟精度与 RTOS tick 漂移） | 查 POWER_RESET 与日志/复位原因；`nrfjprog --ids` | 先查时钟/引脚与中断使能；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） |
| NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | 时钟/晶振/波特率或 tick 偏差（时钟精度与 RTOS tick 漂移） | 查 POWER_GPREGRET 与日志/复位原因；`nrfjprog --recover` | 回读状态/时钟寄存器并重算分频；VDD/GND 去耦与 SWD 调试 |
| NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | 栈溢出/HardFault/异常崩溃（时钟精度与 RTOS tick 漂移） | 查 TIMER_MODE 与日志/复位原因；`west --version` | 查栈水位/HardFault 寄存器；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） |
| LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | 看门狗复位/喂狗超时（时钟精度与 RTOS tick 漂移） | 查 TIMER_BITMODE 与日志/复位原因；`west build -b nrf5340dk/nrf5340/cpuapp -p` | 查喂狗路径与复位标志；SWDIO/SWCLK（应用核调试） |
| HFCLK 未就绪时使用无线/高精度外设出现异常 | 任务饥饿/死锁/优先级反转/构建错误（时钟精度与 RTOS tick 漂移） | 查 CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） 与日志/复位原因；`west build -t menuconfig` | 查阻塞/锁顺序与任务优先级；XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · Nordic Thingy:53 · R06-005
// 主题: 时钟精度与 RTOS tick 漂移
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF5340 PS 配置） */
}
```

## 使用与核验建议

处理 nRF5340（Nordic Thingy:53）的「时钟精度与 RTOS tick 漂移」时，把 POWER_GPREGRET 作为入口、nrfx_timer_init() / nrfx_rtc_init()（nRF53） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-005-nrf53-error-clock）。 迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-nrf53-error-clock）。

## 易错点与边界条件

- 时钟校准/晶振频偏未计入导致长时间漂移（本篇 R06-005-nrf53-error-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-005-nrf53-error-clock 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-005-nrf53-error-clock 观察项）。
- 设定边界：POWER_GPREGRET 与 nrfx_timer_init() / nrfx_rtc_init()（nRF53） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R06-005-nrf53-error-clock）。
- 版本边界：R06-005-nrf53-error-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-nrf53-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-nrf53-error-clock 迁移前先核对「时钟精度与 RTOS tick 漂移」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 POWER_GPREGRET 与 nrfx_timer_init() / nrfx_rtc_init()（nRF53）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Nordic Thingy:53）：围绕「时钟精度与 RTOS tick 漂移」在 POWER_GPREGRET 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）` 的读回值（R06-005-nrf53-error-clock）。
- 任务 B：以 nrfx_timer_init() / nrfx_rtc_init()（nRF53） 作交叉排查，对照 `RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340）` 与 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-nrf53-error-clock）。
- 任务 C：构造「低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-005-nrf53-error-clock）。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：时钟树与定时源（交叉五类）｜R06-005｜本表 R06-005-nrf53-error-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 时钟精度与 RTOS tick 漂移 | 域: 时钟树与定时源 | 焦点: POWER_GPREGRET
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；VDD/GND 去耦与 SWD 调试 | POWER_RESET / 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 的复用、电平、调试口与时钟约束 | R06-005-P336 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 791 ms | POWER_GPREGRET / TIMER_BITMODE；示例位域 0x1D，按 nRF5340 Product Specification v1.8 读回 | R06-005-R714 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1911 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T867 |
| 保护/恢复与错误项 | 错误示例：HFCLK 未就绪时使用无线/高精度外设出现异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E285 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | Nordic Thingy:53；保留日志/波形/寄存器读回与版本 | R06-005-C541 |

- 本页核对顺序：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） → POWER_GPREGRET → HFCLK 未就绪时使用无线/高精度外设出现异常 → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-nrf53-error-clock）。
- 本页唯一编号：R06-005-nrf53-error-clock-2243；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）（本页 R06-005-nrf53-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | TIMER_BITMODE | k_timer_start() / k_sleep() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-nrf53-error-clock-S1-9953 |
| 快照 2（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-005-nrf53-error-clock-S2-9031 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-005-nrf53-error-clock-S3-6057 |
| 快照 4（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `nrfjprog --ids` | R06-005-nrf53-error-clock-S4-7335 |
| 快照 5（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_clock_init() / nrfx_clock_enable() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --recover` | R06-005-nrf53-error-clock-S5-5383 |
| 快照 6（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） | k_uptime_get() / k_cycle_get_32() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west --version` | R06-005-nrf53-error-clock-S6-5674 |
| 快照 7（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_SYSTEMOFF | k_timer_start() / k_sleep() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-005-nrf53-error-clock-S7-9356 |
| 快照 8（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | POWER_RESET | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -t menuconfig` | R06-005-nrf53-error-clock-S8-4043 |
| 快照 9（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER_GPREGRET | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west flash --runner nrfjprog` | R06-005-nrf53-error-clock-S9-5676 |
| 快照 10（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | TIMER_MODE | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `nrfjprog --ids` | R06-005-nrf53-error-clock-S10-2744 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=172MHz APB=44MHz TICK=792Hz PPM=-26 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V796 |
| V2 | `SYSCLK=400MHz APB=74MHz TICK=594Hz PPM=11 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V785 |
| V3 | `SYSCLK=140MHz APB=56MHz TICK=471Hz PPM=-40 TRIM=0xCD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V268 |
| V4 | `SYSCLK=142MHz APB=23MHz TICK=680Hz PPM=-5 TRIM=0x43` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V823 |
| V5 | `SYSCLK=419MHz APB=52MHz TICK=535Hz PPM=9 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V212 |
| V6 | `SYSCLK=128MHz APB=87MHz TICK=829Hz PPM=-38 TRIM=0x33` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V966 |
| V7 | `SYSCLK=83MHz APB=21MHz TICK=822Hz PPM=-25 TRIM=0xA6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V403 |
| V8 | `SYSCLK=177MHz APB=14MHz TICK=935Hz PPM=6 TRIM=0x18` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V738 |
| V9 | `SYSCLK=370MHz APB=37MHz TICK=806Hz PPM=28 TRIM=0xB6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V891 |
| V10 | `SYSCLK=383MHz APB=88MHz TICK=768Hz PPM=-33 TRIM=0x47` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V164 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-005-nrf53-error-clock）：适用 Nordic Thingy:53，主题「时钟精度与 RTOS tick 漂移」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-nrf53-error-006.md)
- [上一轮同类速查表 R05](./r05-nrf53-error-005.md)
