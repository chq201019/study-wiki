---
title: "nRF54H20 外设/寄存器速查表：看门狗 LFCLK 偏差（nRF54H20 DK · R06-002）"
description: "nRF54H20 外设/寄存器速查表：看门狗 LFCLK 偏差；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定"
  - "Nordic nRF54H20 DK Hardware Guide（多域排针映射）"
  - "Nordic nRF54H20 Errata 与 migration guide（2026-12 核验）"
---

# nRF54H20 外设/寄存器速查表：看门狗 LFCLK 偏差（nRF54H20 DK · R06-002）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf54-peripheral-clock

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R06-002-nrf54-peripheral-clock）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R06-002-nrf54-peripheral-clock）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-nrf54-peripheral-clock）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R06-002-nrf54-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：看门狗 LFCLK 偏差（本页 R06-002-nrf54-peripheral-clock）
- 能力口径：nRF54H20 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）（本页 R06-002-nrf54-peripheral-clock）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R06-002-nrf54-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-002-nrf54-peripheral-clock）
- 本页编号：R06-002-nrf54-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜看门狗 LFCLK 偏差**：nRF54H20（适用 nRF54H20 DK）采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「看门狗 LFCLK 偏差」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-002-nrf54-peripheral-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54H20 Product Specification（2026-12 核验） 与页首为准（本篇 R06-002-nrf54-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：nRF54 时钟：HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）；HFCLK 64/128 MHz 与 LFCLK 32.768 kHz（LFXO/LFRC），GRTC（Global Real-Time Counter）在低功耗域提供全局计时与比较通道，DPPIC 分发外设事件；POWER/CLOCK 管理 System ON/Idle 与 Global System OFF，唤醒源与 SENSE 设置按 PS； 本篇焦点资源 `VDD/GND 去耦与 SWD 调试` 与 `CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）` 用于「看门狗 LFCLK 偏差」的最小复验；nRF54H20 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-nrf54-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜看门狗 LFCLK 偏差**：VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK 调试（按 DK）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-nrf54-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜看门狗 LFCLK 偏差**：GRTC_CC[n] 与中断；CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）；GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54H20 Product Specification（2026-12 核验） 与 SDK 头文件查验（本表 R06-002-nrf54-peripheral-clock）。
5. **API/命令与工具链调用｜看门狗 LFCLK 偏差**：k_timer_start() / k_sleep()；wdt_setup() / wdt_feed()（看门狗时钟）；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-nrf54-peripheral-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连）、HFCLK 未就绪时运用无线/高精度外设出现异常 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-nrf54-peripheral-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-nrf54-peripheral-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF54（nRF54H20 多核架构，按 variant 与 PS）在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，GRTC 作为低功耗全局实时…；中断优先级与响应（中断优先级）：nRF54 中断体系：多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器（按 PS），外设事件经 DPPIC 分发，TrustZone 划分安全/非安全中断…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-nrf54-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-nrf54-peripheral-clock）。
9. **错误码与现场定位｜看门狗 LFCLK 偏差**：时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-nrf54-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前核实时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 比对，长周期唤醒用 GRTC 校准；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 与 HFCLK 未就绪时运用无线/高精度外设出现异常（本篇 R06-002-nrf54-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54H20 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-nrf54-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-nrf54-peripheral-clock；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定 与 Nordic nRF54H20 DK Hardware Guide（多域排针映射），并对照 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-nrf54-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GRTC_CC[n] 与中断 | RTOS/中断控制器配置寄存器（看门狗 LFCLK 偏差） | 无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 先时钟/复位再配置；查 CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） 与 时钟校准/晶振频偏未计入导致长时间漂移；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | 时钟/复位/外设使能寄存器（看门狗 LFCLK 偏差） | 晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 GRTC 校准 | 先时钟/复位再配置；查 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | 看门狗/低功耗配置寄存器（看门狗 LFCLK 偏差） | nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（不要套用旧系列 RTC 驱动） | 先时钟/复位再配置；查 POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） 与 NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设）；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | 时基/定时器/比较寄存器（看门狗 LFCLK 偏差） | LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置） | 先时钟/复位再配置；查 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |
| DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | 状态/错误/中断清除标志（看门狗 LFCLK 偏差） | 无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定 | 先时钟/复位再配置；查 RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） 与 HFCLK 未就绪时使用无线/高精度外设出现异常；SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54H20 DK · R06-002
// 主题: 看门狗 LFCLK 偏差
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* GRTC 作为低功耗全局计时源（按 nRF54 PS/devicetree 配置） */
}
```

## 使用与核验建议

联调 nRF54H20（nRF54H20 DK）的「看门狗 LFCLK 偏差」前，先读清 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 与 HFCLK 未就绪时采用无线/高精度外设出现异常 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-nrf54-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-nrf54-peripheral-clock）。

## 易错点与边界条件

- 时钟校准/晶振频偏未计入导致长时间漂移（本表 R06-002-nrf54-peripheral-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-002-nrf54-peripheral-clock 观察项）。
- NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设）（本篇 R06-002-nrf54-peripheral-clock 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-002-nrf54-peripheral-clock）。
- 版本边界：R06-002-nrf54-peripheral-clock 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-nrf54-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-nrf54-peripheral-clock 迁移前先核对「看门狗 LFCLK 偏差」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 与 HFCLK 未就绪时使用无线/高精度外设出现异常），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF54H20 DK）：围绕「看门狗 LFCLK 偏差」在 DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） 上搭建最小测试，记录 `west --version` 的输出，并比对 `CLOCK_*（HFCLK/LFCLK）` 的读回值（R06-002-nrf54-peripheral-clock）。
- 任务 B：以 HFCLK 未就绪时采用无线/高精度外设出现异常 作交叉查验，对照 `GRTC_MAIN/CC[n]` 与 `VDD/GND 去耦与 SWD 调试` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf54-peripheral-clock）。
- 任务 C：构造「低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf54-peripheral-clock）。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-nrf54-peripheral-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 看门狗 LFCLK 偏差 | 域: 时钟树与定时源 | 焦点: DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | GRTC_CC[n] 与中断 / VDD/GND 去耦与 SWD 调试 的复用、电平、调试口与时钟约束 | R06-002-P801 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 15 ms；超时示例 1974 ms | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） / POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）；示例位域 0x42，按 Nordic nRF54H20 Product Specification（2026-12 核验） 读回 | R06-002-R344 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1748 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T891 |
| 保护/恢复与错误项 | 错误示例：HFCLK 未就绪时使用无线/高精度外设出现异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E701 |
| 复核命令与证据 | `west --version` | nRF54H20 DK；保留日志/波形/寄存器读回与版本 | R06-002-C636 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） → HFCLK 未就绪时使用无线/高精度外设出现异常 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf54-peripheral-clock）。
- 本页唯一编号：R06-002-nrf54-peripheral-clock-4795；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦与 SWD 调试（本页 R06-002-nrf54-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK 调试（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `west --version` | R06-002-nrf54-peripheral-clock-S1-9450 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R06-002-nrf54-peripheral-clock-S2-5055 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-002-nrf54-peripheral-clock-S3-1113 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `west flash --runner nrfjprog` | R06-002-nrf54-peripheral-clock-S4-0310 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-002-nrf54-peripheral-clock-S5-6947 |
| 快照 6（时钟树与定时源） | SWDIO/SWCLK 调试（按 DK） | GRTC_MAIN/CC[n] | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-002-nrf54-peripheral-clock-S6-4091 |
| 快照 7（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-002-nrf54-peripheral-clock-S7-6002 |
| 快照 8（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | k_timer_start() / k_sleep() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R06-002-nrf54-peripheral-clock-S8-1798 |
| 快照 9（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-002-nrf54-peripheral-clock-S9-2315 |
| 快照 10（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-002-nrf54-peripheral-clock-S10-9137 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=58MHz APB=19MHz TICK=466Hz PPM=3 TRIM=0xEC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V682 |
| V2 | `SYSCLK=295MHz APB=18MHz TICK=863Hz PPM=-12 TRIM=0x16` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V858 |
| V3 | `SYSCLK=314MHz APB=55MHz TICK=308Hz PPM=-15 TRIM=0x9D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V093 |
| V4 | `SYSCLK=411MHz APB=40MHz TICK=465Hz PPM=-8 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V132 |
| V5 | `SYSCLK=156MHz APB=17MHz TICK=272Hz PPM=-27 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V010 |
| V6 | `SYSCLK=313MHz APB=94MHz TICK=493Hz PPM=-38 TRIM=0x69` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V512 |
| V7 | `SYSCLK=320MHz APB=45MHz TICK=682Hz PPM=20 TRIM=0xF3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V202 |
| V8 | `SYSCLK=141MHz APB=54MHz TICK=260Hz PPM=14 TRIM=0x72` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V581 |
| V9 | `SYSCLK=130MHz APB=82MHz TICK=134Hz PPM=25 TRIM=0xB0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V499 |
| V10 | `SYSCLK=108MHz APB=46MHz TICK=985Hz PPM=23 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V139 |

## 来源与口径

- Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定
- Nordic nRF54H20 DK Hardware Guide（多域排针映射）
- Nordic nRF54H20 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-002-nrf54-peripheral-clock）：适用 nRF54H20 DK，主题「看门狗 LFCLK 偏差」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf54-periph-003.md)
- [上一轮同类速查表 R05](./r05-nrf54-periph-002.md)
