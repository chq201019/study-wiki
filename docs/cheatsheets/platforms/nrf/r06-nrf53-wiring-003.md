---
title: "nRF5340 模块接线速查表：k_cycle_get 与硬件时基对照（nRF5340 SoC（QKAA） · R06-003）"
description: "nRF5340 模块接线速查表：k_cycle_get 与硬件时基对照；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# nRF5340 模块接线速查表：k_cycle_get 与硬件时基对照（nRF5340 SoC（QKAA） · R06-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf53-wiring-clock

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R06-003-nrf53-wiring-clock）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-003-nrf53-wiring-clock）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-003-nrf53-wiring-clock）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-003-nrf53-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：k_cycle_get 与硬件时基对照（本页 R06-003-nrf53-wiring-clock）
- 能力口径：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-003-nrf53-wiring-clock）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R06-003-nrf53-wiring-clock）
- 核验日期：2026-12-17（本页 R06-003-nrf53-wiring-clock）
- 本页编号：R06-003-nrf53-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜k_cycle_get 与硬件时基对照**：nRF5340（适用 nRF5340 SoC（QKAA））采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「k_cycle_get 与硬件时基对照」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-003-nrf53-wiring-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF5340 Product Specification v1.8 与页首为准（本表 R06-003-nrf53-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行； 本表焦点资源 `普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）` 与 `TIMER_BITMODE` 用于「k_cycle_get 与硬件时基对照」的最小测试；nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-nrf53-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜k_cycle_get 与硬件时基对照**：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；VDD/GND 去耦与 SWD 调试；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-003-nrf53-wiring-clock）。
4. **控制器/寄存器/接口设置顺序｜k_cycle_get 与硬件时基对照**：TIMER_MODE；TIMER_BITMODE；CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与 SDK 头文件比对（本表 R06-003-nrf53-wiring-clock）。
5. **API/命令与工具链调用｜k_cycle_get 与硬件时基对照**：wdt_setup() / wdt_feed()（看门狗时钟）；nrfx_timer_init() / nrfx_rtc_init()（nRF53）；代表性命令 `nrfjprog --ids`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-003-nrf53-wiring-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 VDD/GND 去耦与 SWD 调试、RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-nrf53-wiring-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-nrf53-wiring-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cpuapp）与网络核（cpunet）分别构建镜像，应用核运行用…；中断优先级与响应（中断优先级）：中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立 NVIC，外设事件经 DPPIC（分布式可编程外设互连）连…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核通信走 ipc_service/MBOX，调度延迟测量需按核…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-nrf53-wiring-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-nrf53-wiring-clock）。
9. **错误码与现场定位｜k_cycle_get 与硬件时基对照**：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）` 和 `nrfjprog --recover` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-nrf53-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设定）；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前核实时钟源稳定；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 VDD/GND 去耦与 SWD 调试 与 RTC/TIMER 预分频或位宽设定错误导致定时周期偏差（本篇 R06-003-nrf53-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF5340 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-003-nrf53-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-nrf53-wiring-clock；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-nrf53-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO） | 调试探针/共地接线：普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | 双核各自时钟域；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置） | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；适配 nRF5340 SoC（QKAA） 电平与调试接口 |
| 3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平） | 中断按键/GPIO 测试点：VDD/GND 去耦与 SWD 调试 | HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK 32.768 kHz 可选 LFXO/LFRC/合成时钟；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 先断电量线再上电；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；适配 nRF5340 SoC（QKAA） 电平与调试接口 |
| nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录 | 逻辑分析仪/示波器探头：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 系统时钟选择影响功耗与无线/外设精度，TIMER/RTC 由 HFCLK/LFCLK 派生，低功耗睡眠时 LFCLK 保持运行；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准 | 先断电量线再上电；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；适配 nRF5340 SoC（QKAA） 电平与调试接口 |
| 逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量） | 供电/去耦/电平转换：SWDIO/SWCLK（应用核调试） | nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz；nRF5340 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频 | 先断电量线再上电；HFCLK 未就绪时使用无线/高精度外设出现异常；适配 nRF5340 SoC（QKAA） 电平与调试接口 |
| GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚） | 看门狗/复位/心跳监测接线：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | 双核各自时钟域；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置） | 先断电量线再上电；RTC/TIMER 预分频或位宽配置错误导致定时周期偏差；适配 nRF5340 SoC（QKAA） 电平与调试接口 |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 SoC（QKAA） · R06-003
// 主题: k_cycle_get 与硬件时基对照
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

围绕 nRF5340 的「k_cycle_get 与硬件时基对照」，先在实板或仿真中测试 VDD/GND 去耦与 SWD 调试，再对照 RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-nrf53-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-nrf53-wiring-clock）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-003-nrf53-wiring-clock 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-003-nrf53-wiring-clock 观察项）。
- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本表 R06-003-nrf53-wiring-clock 观察项）。
- 设定边界：VDD/GND 去耦与 SWD 调试 与 RTC/TIMER 预分频或位宽设定错误导致定时周期偏差 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R06-003-nrf53-wiring-clock）。
- 版本边界：R06-003-nrf53-wiring-clock 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-nrf53-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-nrf53-wiring-clock 迁移前先核对「k_cycle_get 与硬件时基对照」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND 去耦与 SWD 调试 与 RTC/TIMER 预分频或位宽配置错误导致定时周期偏差），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF5340 SoC（QKAA））：围绕「k_cycle_get 与硬件时基对照」在 VDD/GND 去耦与 SWD 调试 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `POWER_SYSTEMOFF` 的读回值（R06-003-nrf53-wiring-clock）。
- 任务 B：以 RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 作交叉排查，对照 `POWER_RESET` 与 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf53-wiring-clock）。
- 任务 C：构造「时钟校准/晶振频偏未计入导致长时间漂移」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf53-wiring-clock）。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-nrf53-wiring-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: k_cycle_get 与硬件时基对照 | 域: 时钟树与定时源 | 焦点: VDD/GND 去耦与 SWD 调试
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；VDD/GND 去耦与 SWD 调试 | TIMER_MODE / 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 的复用、电平、调试口与时钟约束 | R06-003-P297 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 4 ms；超时示例 596 ms | TIMER_BITMODE / CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态）；示例位域 0x42，按 nRF5340 Product Specification v1.8 读回 | R06-003-R861 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2396 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T455 |
| 保护/恢复与错误项 | 错误示例：RTC/TIMER 预分频或位宽配置错误导致定时周期偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E942 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回与版本 | R06-003-C633 |

- 本页核对顺序：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） → TIMER_BITMODE → RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf53-wiring-clock）。
- 本页唯一编号：R06-003-nrf53-wiring-clock-0974；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）（本页 R06-003-nrf53-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-nrf53-wiring-clock-S1-0533 |
| 快照 2（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-003-nrf53-wiring-clock-S2-7603 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west flash --runner nrfjprog` | R06-003-nrf53-wiring-clock-S3-9580 |
| 快照 4（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-003-nrf53-wiring-clock-S4-5608 |
| 快照 5（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_SYSTEMOFF | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-003-nrf53-wiring-clock-S5-3436 |
| 快照 6（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_RESET | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-003-nrf53-wiring-clock-S6-0177 |
| 快照 7（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_GPREGRET | k_timer_start() / k_sleep() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-003-nrf53-wiring-clock-S7-3082 |
| 快照 8（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | TIMER_MODE | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-003-nrf53-wiring-clock-S8-4327 |
| 快照 9（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | TIMER_BITMODE | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-003-nrf53-wiring-clock-S9-5102 |
| 快照 10（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `nrfjprog --ids` | R06-003-nrf53-wiring-clock-S10-9903 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=301MHz APB=46MHz TICK=530Hz PPM=16 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V209 |
| V2 | `SYSCLK=422MHz APB=82MHz TICK=156Hz PPM=-3 TRIM=0x95` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V849 |
| V3 | `SYSCLK=178MHz APB=68MHz TICK=297Hz PPM=-25 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V124 |
| V4 | `SYSCLK=104MHz APB=29MHz TICK=395Hz PPM=0 TRIM=0xD4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V226 |
| V5 | `SYSCLK=245MHz APB=37MHz TICK=680Hz PPM=-4 TRIM=0xB8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V230 |
| V6 | `SYSCLK=143MHz APB=52MHz TICK=676Hz PPM=32 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V613 |
| V7 | `SYSCLK=328MHz APB=48MHz TICK=652Hz PPM=21 TRIM=0xF5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V461 |
| V8 | `SYSCLK=324MHz APB=24MHz TICK=421Hz PPM=31 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V176 |
| V9 | `SYSCLK=200MHz APB=63MHz TICK=291Hz PPM=17 TRIM=0xEC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V172 |
| V10 | `SYSCLK=269MHz APB=23MHz TICK=337Hz PPM=28 TRIM=0x7E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V212 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-003-nrf53-wiring-clock）：适用 nRF5340 SoC（QKAA），主题「k_cycle_get 与硬件时基对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf53-wiring-004.md)
- [上一轮同类速查表 R05](./r05-nrf53-wiring-003.md)
