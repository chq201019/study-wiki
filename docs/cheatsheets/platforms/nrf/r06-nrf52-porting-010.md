---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——Cortex-M NVIC 优先级与抢占（nRF54L15 → nRF52 · R06-010）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——Cortex-M NVIC 优先级与抢占；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——Cortex-M NVIC 优先级与抢占（nRF54L15 → nRF52 · R06-010）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-nrf52-porting-interrupt

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R06-010-nrf52-porting-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-010-nrf52-porting-interrupt）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-010-nrf52-porting-interrupt）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-010-nrf52-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：Cortex-M NVIC 优先级与抢占（本页 R06-010-nrf52-porting-interrupt）
- 源平台口径：nRF54L15 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-010-nrf52-porting-interrupt）
- 目标平台口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-010-nrf52-porting-interrupt）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-010-nrf52-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-010-nrf52-porting-interrupt）
- 本页编号：R06-010-nrf52-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF54L15 平台迁到 nRF52 平台**：本页比较 nRF54L15 与 nRF52 在「Cortex-M NVIC 优先级与抢占」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-010-nrf52-porting-interrupt；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 Nordic nRF54L15 Product Specification（2026-12 核验），目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-010-nrf52-porting-interrupt）。
2. **源/目标能力口径总览**：nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 分别来自源/目标，逐项校验后再动手改写（本表 R06-010-nrf52-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：nRF54L15：GPIO 复位后默认输入高阻（按 PS）；GPIOTE 输入/输出通道引脚；nRF52：P0.17–P0.20（P0.18 RESET 复用）；GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-010-nrf52-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF54L15：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS）；nRF52：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本表 R06-010-nrf52-porting-interrupt）。
5. **API/命令/工具链迁移**：nRF54L15：IRQ_CONNECT() / irq_connect_static()；irq_enable() / irq_disable()；命令 `echo verify`；nRF52：IRQ_CONNECT() / irq_connect_static()；irq_enable() / irq_disable()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-010-nrf52-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：nRF54L15：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；nRF52：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-010-nrf52-porting-interrupt 定位码；先按 实板测试重点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-010-nrf52-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；时钟树与定时源（时钟）：nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RR…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-010-nrf52-porting-interrupt）。
8. **模块接线与电源/保护迁移**：nRF54L15：逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；nRF52：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-010-nrf52-porting-interrupt）。
9. **错误码/日志定位与失败回退**：nRF54L15：中断优先级非法或高于 Zephyr 允许值触发断言；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；nRF52：中断优先级非法或高于 Zephyr 允许值触发断言；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；中断标志/事件未清导致反复进入；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-010-nrf52-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：nRF54L15：修改中断设置后需并查验 devicetree 的 interrupts 属性与驱动初始化顺序；nRF52：修改中断设置后需并查验 devicetree 的 interrupts 属性与驱动初始化顺序；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-010-nrf52-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF54L15 与 nRF52 两侧版本、实测值与遗留差异（本表 R06-010-nrf52-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-010-nrf52-porting-interrupt；源侧 nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，目标侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-010-nrf52-porting-interrupt）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：GPIO 复位后默认输入高阻（按 PS） | nRF52：P0.17–P0.20（P0.18 RESET 复用） | 按「Cortex-M NVIC 优先级与抢占」逐项改写并回归；先对照 nRF54L15 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 控制器/寄存器/中断优先级 | nRF54L15：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | nRF52：GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | 按「Cortex-M NVIC 优先级与抢占」逐项改写并回归；先对照 nRF54L15 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| RTOS API/命令/工具链 | nRF54L15：IRQ_CONNECT() / irq_connect_static() | nRF52：IRQ_CONNECT() / irq_connect_static() | 按「Cortex-M NVIC 优先级与抢占」逐项改写并回归；先对照 nRF54L15 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 错误码/喂狗/日志定位 | nRF54L15：中断优先级非法或高于 Zephyr 允许值触发断言 | nRF52：中断优先级非法或高于 Zephyr 允许值触发断言 | 按「Cortex-M NVIC 优先级与抢占」逐项改写并回归；先对照 nRF54L15 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 验证/回归/迁移清单 | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | nRF52：west build -b nrf52833dk/nrf52833 -p | 按「Cortex-M NVIC 优先级与抢占」逐项改写并回归；先对照 nRF54L15 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-010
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52833-DK · R06-010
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

处理 nRF52（nRF52833-DK）的「Cortex-M NVIC 优先级与抢占」时，把 TIMER_BITMODE 作为入口、nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-010-nrf52-porting-interrupt）。 本页给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-nrf52-porting-interrupt）。

## 易错点与边界条件

- 中断优先级非法或高于 Zephyr 允许值触发断言（本表 R06-010-nrf52-porting-interrupt 观察项）。
- ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本表 R06-010-nrf52-porting-interrupt 观察项）。
- 中断标志/事件未清导致反复进入（本篇 R06-010-nrf52-porting-interrupt 观察项）。
- 电气与实时边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「Cortex-M NVIC 优先级与抢占」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-010-nrf52-porting-interrupt）。
- 版本边界：R06-010-nrf52-porting-interrupt 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-010-nrf52-porting-interrupt）。

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIMER_BITMODE 与 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 的目标接口差异（R06-010-nrf52-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） 改写为目标侧 GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-010-nrf52-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 IRQ_CONNECT() / irq_connect_static() 改写为目标侧 IRQ_CONNECT() / irq_connect_static()，重写任务/队列/信号量/定时器/中断/看门狗与 中断优先级非法或高于 Zephyr 允许值触发断言 的错误恢复（R06-010-nrf52-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52833dk/nrf52833 -p` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-010-nrf52-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-010-nrf52-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（nRF52833-DK）：围绕「Cortex-M NVIC 优先级与抢占」在 TIMER_BITMODE 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）` 的读回值（R06-010-nrf52-porting-interrupt）。
- 任务 B：以 nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() 作交叉核对，对照 `GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS）` 与 `P0.02（AIN0，SAADC 输入）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-nrf52-porting-interrupt）。
- 任务 C：构造「GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover` 复验，保留修改前后寄存器/日志/波形截图（R06-010-nrf52-porting-interrupt）。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-010｜本表 R06-010-nrf52-porting-interrupt｜核验人/日期：______。

```bash
# R06-010 复核命令单 | nRF52 | nRF52833-DK
# 主题: Cortex-M NVIC 优先级与抢占 | 域: 中断优先级与响应 | 焦点: TIMER_BITMODE
west --version
west build -b nrf52833dk/nrf52833 -p
west build -t menuconfig
west flash --runner nrfjprog
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.13–P0.16（LED/按键/DK 外设） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / P0.17–P0.20（P0.18 RESET 复用） 的复用、电平、调试口与时钟约束 | R06-010-P832 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 14 ms；超时示例 2449 ms | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） / TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；示例位域 0x42，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-010-R605 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1879 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T632 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E978 |
| 复核命令与证据 | `west --version` | nRF54L15 → nRF52；保留日志/波形/寄存器读回与版本 | R06-010-C573 |

- 本页核对顺序：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） → NRF_ERROR_INVALID_PARAM（pin/通道号越界） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-nrf52-porting-interrupt）。
- 本页唯一编号：R06-010-nrf52-porting-interrupt-5132；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.17–P0.20（P0.18 RESET 复用）（本页 R06-010-nrf52-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | TIMER_BITMODE | k_work_submit()（ISR 延迟处理） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-010-nrf52-porting-interrupt-S1-2722 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | k_sem_give()（From ISR 可用） | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-010-nrf52-porting-interrupt-S2-0430 |
| 快照 3（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-010-nrf52-porting-interrupt-S3-8836 |
| 快照 4（中断优先级与响应） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 事件/中断 + PPI 通道（EVENTS_IN/EVENTS_PORT，PPI 按 PS） | gpio_add_callback() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52833dk/nrf52833 -p` | R06-010-nrf52-porting-interrupt-S4-4217 |
| 快照 5（中断优先级与响应） | P0.02（AIN0，SAADC 输入） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-010-nrf52-porting-interrupt-S5-5861 |
| 快照 6（中断优先级与响应） | P0.05–P0.08（GPIOTE/普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF52） | IRQ_CONNECT() / irq_connect_static() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-010-nrf52-porting-interrupt-S6-9757 |
| 快照 7（中断优先级与响应） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | TIMER_MODE | irq_enable() / irq_disable() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-010-nrf52-porting-interrupt-S7-2707 |
| 快照 8（中断优先级与响应） | P0.11（按钮/普通 IO 常用） | TIMER_BITMODE | irq_lock() / irq_unlock() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-010-nrf52-porting-interrupt-S8-9572 |
| 快照 9（中断优先级与响应） | P0.13–P0.16（LED/按键/DK 外设） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | k_work_submit()（ISR 延迟处理） | nRF52 GPIOTE/PPI 事件未清导致反复中断 | `nrfutil device list` | R06-010-nrf52-porting-interrupt-S9-3392 |
| 快照 10（中断优先级与响应） | P0.17–P0.20（P0.18 RESET 复用） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-010-nrf52-porting-interrupt-S10-3128 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=14 GROUP=NVIC_3 LAT=37us FLAGS=0x04` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V260 |
| V2 | `IRQ=EXTI5 PRIO=6 GROUP=NVIC_2 LAT=16us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V801 |
| V3 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_3 LAT=47us FLAGS=0x43` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V602 |
| V4 | `IRQ=EXTI6 PRIO=4 GROUP=NVIC_0 LAT=20us FLAGS=0xD3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V720 |
| V5 | `IRQ=EXTI11 PRIO=3 GROUP=NVIC_3 LAT=4us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V343 |
| V6 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_3 LAT=6us FLAGS=0x48` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V215 |
| V7 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_1 LAT=22us FLAGS=0xBE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V093 |
| V8 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_3 LAT=27us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V088 |
| V9 | `IRQ=EXTI1 PRIO=12 GROUP=NVIC_0 LAT=11us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V967 |
| V10 | `IRQ=EXTI11 PRIO=9 GROUP=NVIC_0 LAT=30us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V274 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-010-nrf52-porting-interrupt）：适用 nRF52833-DK，主题「Cortex-M NVIC 优先级与抢占」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-nrf52-porting-011.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-010.md)
