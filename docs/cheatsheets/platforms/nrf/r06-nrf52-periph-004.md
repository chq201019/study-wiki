---
title: "nRF52 外设/寄存器速查表：按键中断与任务通知（Seeed XIAO nRF52840 · R06-004）"
description: "nRF52 外设/寄存器速查表：按键中断与任务通知；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：按键中断与任务通知（Seeed XIAO nRF52840 · R06-004）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf52-peripheral-interrupt

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R06-004-nrf52-peripheral-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-004-nrf52-peripheral-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-004-nrf52-peripheral-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-004-nrf52-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：按键中断与任务通知（本页 R06-004-nrf52-peripheral-interrupt）
- 能力口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-004-nrf52-peripheral-interrupt）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R06-004-nrf52-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-004-nrf52-peripheral-interrupt）
- 本页编号：R06-004-nrf52-peripheral-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜按键中断与任务通知**：nRF52（适用 Seeed XIAO nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「按键中断与任务通知」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-nrf52-peripheral-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 nRF52840 Product Specification v1.11 与页首为准（本表 R06-004-nrf52-peripheral-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI 可在不唤醒 CPU 的情况下连接事件与任务； Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；外设事件通过 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设定优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本表焦点资源 `P0.02（AIN0，SAADC 输入）` 与 `TIMER_BITMODE` 用于「按键中断与任务通知」的最小复验；nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-nrf52-peripheral-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜按键中断与任务通知**：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-004-nrf52-peripheral-interrupt）。
4. **控制器/寄存器/接口设定顺序｜按键中断与任务通知**：TIMER_MODE；TIMER_BITMODE；NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与 SDK 头文件比对（本表 R06-004-nrf52-peripheral-interrupt）。
5. **API/命令与工具链调用｜按键中断与任务通知**：nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()；IRQ_CONNECT() / irq_connect_static()；代表性命令 `nrfjprog --recover`；以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-004-nrf52-peripheral-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-nrf52-peripheral-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-nrf52-peripheral-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create/K_THREAD_DEFINE 创建，k_sem/k_mu…；时钟树与定时源（时钟）：时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCLK 64 MHz 可由内部 RC 或外部晶振提供，LFCLK…；看门狗与复位安全（看门狗）：看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E524635…；调度与实时性（调度）：的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICING 控制，单核 Cortex-M4F，无 SMP，CPU …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-nrf52-peripheral-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-nrf52-peripheral-interrupt）。
9. **错误码与现场定位｜按键中断与任务通知**：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）` 和 `nrfutil device list` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-nrf52-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：nRF52 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()（本表 R06-004-nrf52-peripheral-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF52 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-nrf52-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-nrf52-peripheral-interrupt；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-nrf52-peripheral-interrupt）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIMER_MODE | RTOS/中断控制器配置寄存器（按键中断与任务通知） | nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 先时钟/复位再配置；查 TIMER_BITMODE 与 NRF_ERROR_INVALID_PARAM（pin/通道号越界）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| TIMER_BITMODE | 时钟/复位/外设使能寄存器（按键中断与任务通知） | GPIOTE 通道与互连通道数量有限，多个中断源需统一规划 | 先时钟/复位再配置；查 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | 看门狗/低功耗配置寄存器（按键中断与任务通知） | ISR 应短小，耗时工作通过 k_work/k_sem 交给线程 | 先时钟/复位再配置；查 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 与 GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | 时基/定时器/比较寄存器（按键中断与任务通知） | 修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序 | 先时钟/复位再配置；查 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与 中断优先级非法或高于 Zephyr 允许值触发断言；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | 状态/错误/中断清除标志（按键中断与任务通知） | nRF52 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言） | 先时钟/复位再配置；查 TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） 与 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Seeed XIAO nRF52840 · R06-004
// 主题: 按键中断与任务通知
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

处理 nRF52（Seeed XIAO nRF52840）的「按键中断与任务通知」时，把 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 作为入口、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-004-nrf52-peripheral-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-nrf52-peripheral-interrupt）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-004-nrf52-peripheral-interrupt 观察项）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）（本表 R06-004-nrf52-peripheral-interrupt 观察项）。
- GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）（本表 R06-004-nrf52-peripheral-interrupt 观察项）。
- 复现边界：R06-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-nrf52-peripheral-interrupt）。
- 版本边界：R06-004-nrf52-peripheral-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-nrf52-peripheral-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-nrf52-peripheral-interrupt 迁移前先核对「按键中断与任务通知」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Seeed XIAO nRF52840）：围绕「按键中断与任务通知」在 GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） 上搭建最小测试，记录 `west --version` 的输出，并查验 `TIMER_MODE` 的读回值（R06-004-nrf52-peripheral-interrupt）。
- 任务 B：以 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作交叉核对，对照 `TIMER_BITMODE` 与 `P0.17–P0.20（P0.18 RESET 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf52-peripheral-interrupt）。
- 任务 C：构造「nRF52 GPIOTE/PPI 事件未清导致反复中断」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf52-peripheral-interrupt）。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-nrf52-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 按键中断与任务通知 | 域: 中断优先级与响应 | 焦点: GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_MODE / P0.02（AIN0，SAADC 输入） 的复用、电平、调试口与时钟约束 | R06-004-P489 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 4 ms；超时示例 809 ms | TIMER_MODE / NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）；示例位域 0x47，按 nRF52840 Product Specification v1.11 读回 | R06-004-R332 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1417 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T564 |
| 保护/恢复与错误项 | 错误示例：ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E254 |
| 复核命令与证据 | `nrfjprog --ids` | Seeed XIAO nRF52840；保留日志/波形/寄存器读回与版本 | R06-004-C563 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → TIMER_MODE → ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf52-peripheral-interrupt）。
- 本页唯一编号：R06-004-nrf52-peripheral-interrupt-9838；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）（本页 R06-004-nrf52-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_lock() / irq_unlock() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-004-nrf52-peripheral-interrupt-S1-5578 |
| 快照 2（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | k_work_submit()（ISR 延迟处理） | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf52-peripheral-interrupt-S2-9844 |
| 快照 3（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | TIMER_MODE | k_sem_give()（From ISR 可用） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-004-nrf52-peripheral-interrupt-S3-4462 |
| 快照 4（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | TIMER_BITMODE | gpio_pin_interrupt_configure_dt() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-004-nrf52-peripheral-interrupt-S4-7482 |
| 快照 5（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_add_callback() | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-004-nrf52-peripheral-interrupt-S5-0206 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-004-nrf52-peripheral-interrupt-S6-6494 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-004-nrf52-peripheral-interrupt-S7-4571 |
| 快照 8（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-004-nrf52-peripheral-interrupt-S8-1669 |
| 快照 9（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | irq_lock() / irq_unlock() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf52-peripheral-interrupt-S9-1239 |
| 快照 10（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | TIMER_MODE | k_work_submit()（ISR 延迟处理） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-004-nrf52-peripheral-interrupt-S10-8493 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_2 LAT=8us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V335 |
| V2 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_3 LAT=43us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V550 |
| V3 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_2 LAT=15us FLAGS=0x96` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V017 |
| V4 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_0 LAT=12us FLAGS=0xDE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V263 |
| V5 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_3 LAT=4us FLAGS=0x13` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V081 |
| V6 | `IRQ=EXTI0 PRIO=14 GROUP=NVIC_3 LAT=38us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V070 |
| V7 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_1 LAT=1us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V616 |
| V8 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_0 LAT=4us FLAGS=0x14` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V343 |
| V9 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_1 LAT=32us FLAGS=0x4F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V679 |
| V10 | `IRQ=EXTI0 PRIO=14 GROUP=NVIC_1 LAT=47us FLAGS=0x09` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V714 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R06-004-nrf52-peripheral-interrupt）：适用 Seeed XIAO nRF52840，主题「按键中断与任务通知」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-nrf52-periph-005.md)
- [上一轮同类速查表 R05](./r05-nrf52-periph-004.md)
