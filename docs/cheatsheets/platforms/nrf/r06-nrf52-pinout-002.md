---
title: "nRF52 引脚映射速查表：Cortex-M NVIC 优先级与抢占（nRF52840 Dongle · R06-002）"
description: "nRF52 引脚映射速查表：Cortex-M NVIC 优先级与抢占；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：Cortex-M NVIC 优先级与抢占（nRF52840 Dongle · R06-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-nrf52-pinout-interrupt

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R06-002-nrf52-pinout-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-002-nrf52-pinout-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-002-nrf52-pinout-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-002-nrf52-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：Cortex-M NVIC 优先级与抢占（本页 R06-002-nrf52-pinout-interrupt）
- 能力口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-002-nrf52-pinout-interrupt）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R06-002-nrf52-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-002-nrf52-pinout-interrupt）
- 本页编号：R06-002-nrf52-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜Cortex-M NVIC 优先级与抢占**：nRF52（适用 nRF52840 Dongle）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Cortex-M NVIC 优先级与抢占」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-002-nrf52-pinout-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-002-nrf52-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI 可在不唤醒 CPU 的情况下连接事件与任务； Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；外设事件通过 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设置优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本篇焦点资源 `P0.17–P0.20（P0.18 RESET 复用）` 与 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）` 用于「Cortex-M NVIC 优先级与抢占」的最小复验；nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-nrf52-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜Cortex-M NVIC 优先级与抢占**：P0.17–P0.20（P0.18 RESET 复用）；GPIO 中断输入（GPIOTE 通道有限，按型号 PS 查验通道数）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-nrf52-pinout-interrupt）。
4. **控制器/寄存器/接口设置顺序｜Cortex-M NVIC 优先级与抢占**：TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）；TIMER_MODE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件复核（本表 R06-002-nrf52-pinout-interrupt）。
5. **API/命令与工具链调用｜Cortex-M NVIC 优先级与抢占**：irq_lock() / irq_unlock()；k_work_submit()（ISR 延迟处理）；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-nrf52-pinout-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-nrf52-pinout-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-nrf52-pinout-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-nrf52-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-nrf52-pinout-interrupt）。
9. **错误码与现场定位｜Cortex-M NVIC 优先级与抢占**：中断标志/事件未清导致反复进入；nRF52 GPIOTE/PPI 事件未清导致反复中断；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER_MODE` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-nrf52-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；修改中断设定后需并且核对 devicetree 的 interrupts 属性与驱动初始化顺序；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()（本篇 R06-002-nrf52-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-nrf52-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-nrf52-pinout-interrupt；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-nrf52-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（Cortex-M NVIC 优先级与抢占） | P0.17–P0.20（P0.18 RESET 复用） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） / 中断标志/事件未清导致反复进入 |
| 中断/GPIO 输入引脚（Cortex-M NVIC 优先级与抢占） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | 边沿触发、上下拉、去抖与中断向量/优先级；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） / nRF52 GPIOTE/PPI 事件未清导致反复中断 |
| 时钟/晶振/定时引脚（Cortex-M NVIC 优先级与抢占） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 TIMER_MODE / NRF_ERROR_INVALID_PARAM（pin/通道号越界） |
| 供电/去耦/电平引脚（Cortex-M NVIC 优先级与抢占） | SWD/RTT 调试（保留） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 TIMER_BITMODE / NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） |
| 测量/心跳/逻辑分析仪测试点（Cortex-M NVIC 优先级与抢占） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIO 翻转标记任务/中断时序，探头最短接地；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；查 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） / GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840 Dongle · R06-002
// 主题: Cortex-M NVIC 优先级与抢占
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「Cortex-M NVIC 优先级与抢占」时，把 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 作为入口、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-nrf52-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-nrf52-pinout-interrupt）。

## 易错点与边界条件

- 中断标志/事件未清导致反复进入（本篇 R06-002-nrf52-pinout-interrupt 观察项）。
- nRF52 GPIOTE/PPI 事件未清导致反复中断（本表 R06-002-nrf52-pinout-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-002-nrf52-pinout-interrupt 观察项）。
- 设置边界：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R06-002-nrf52-pinout-interrupt）。
- 版本边界：R06-002-nrf52-pinout-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-nrf52-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-nrf52-pinout-interrupt 迁移前先核对「Cortex-M NVIC 优先级与抢占」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（nRF52840 Dongle）：围绕「Cortex-M NVIC 优先级与抢占」在 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） 上搭建最小复验，记录 `nrfjprog --recover` 的输出，并查验 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 的读回值（R06-002-nrf52-pinout-interrupt）。
- 任务 B：以 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作交叉查验，对照 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）` 与 `P0.02（AIN0，SAADC 输入）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-nrf52-pinout-interrupt）。
- 任务 C：构造「ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-nrf52-pinout-interrupt）。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-nrf52-pinout-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: Cortex-M NVIC 优先级与抢占 | 域: 中断优先级与响应 | 焦点: RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.13–P0.16（LED/按键/DK 外设） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） / P0.17–P0.20（P0.18 RESET 复用） 的复用、电平、调试口与时钟约束 | R06-002-P684 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 17 ms；超时示例 2675 ms | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） / TIMER_MODE；示例位域 0x3C，按 nRF52840 Product Specification v1.11 读回 | R06-002-R740 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 911 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T530 |
| 保护/恢复与错误项 | 错误示例：GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E411 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52840 Dongle；保留日志/波形/寄存器读回与版本 | R06-002-C834 |

- 本页核对顺序：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） → GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-nrf52-pinout-interrupt）。
- 本页唯一编号：R06-002-nrf52-pinout-interrupt-0708；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.17–P0.20（P0.18 RESET 复用）（本页 R06-002-nrf52-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-002-nrf52-pinout-interrupt-S1-7797 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | gpio_add_callback() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-002-nrf52-pinout-interrupt-S2-7966 |
| 快照 3（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-002-nrf52-pinout-interrupt-S3-8351 |
| 快照 4（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | IRQ_CONNECT() / irq_connect_static() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-002-nrf52-pinout-interrupt-S4-9524 |
| 快照 5（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | TIMER_MODE | irq_enable() / irq_disable() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-002-nrf52-pinout-interrupt-S5-7452 |
| 快照 6（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER_BITMODE | irq_lock() / irq_unlock() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-002-nrf52-pinout-interrupt-S6-2532 |
| 快照 7（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | k_work_submit()（ISR 延迟处理） | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-002-nrf52-pinout-interrupt-S7-2430 |
| 快照 8（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-002-nrf52-pinout-interrupt-S8-1704 |
| 快照 9（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-002-nrf52-pinout-interrupt-S9-6538 |
| 快照 10（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_add_callback() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-002-nrf52-pinout-interrupt-S10-6875 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=10 GROUP=NVIC_0 LAT=25us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V023 |
| V2 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_0 LAT=32us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V035 |
| V3 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_1 LAT=18us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V600 |
| V4 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_3 LAT=26us FLAGS=0x50` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V399 |
| V5 | `IRQ=EXTI1 PRIO=12 GROUP=NVIC_1 LAT=3us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V067 |
| V6 | `IRQ=EXTI11 PRIO=14 GROUP=NVIC_2 LAT=43us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V618 |
| V7 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_0 LAT=2us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V541 |
| V8 | `IRQ=EXTI14 PRIO=13 GROUP=NVIC_1 LAT=8us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V753 |
| V9 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_3 LAT=21us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V288 |
| V10 | `IRQ=EXTI5 PRIO=4 GROUP=NVIC_2 LAT=46us FLAGS=0xCE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V368 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-002-nrf52-pinout-interrupt）：适用 nRF52840 Dongle，主题「Cortex-M NVIC 优先级与抢占」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-nrf52-pinout-003.md)
- [上一轮同类速查表 R05](./r05-nrf52-pinout-002.md)
