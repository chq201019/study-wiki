---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——中断优先级反转与屏蔽（nRF52 → RP2040 · R06-009）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——中断优先级反转与屏蔽；适用 Pico WH 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Pico WH / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——中断优先级反转与屏蔽（nRF52 → RP2040 · R06-009）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-rp2040-porting-interrupt

## 适用范围与版本

- 适用型号：Pico WH（本页 R06-009-rp2040-porting-interrupt）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-009-rp2040-porting-interrupt）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-009-rp2040-porting-interrupt）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-009-rp2040-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级反转与屏蔽（本页 R06-009-rp2040-porting-interrupt）
- 源平台口径：nRF52 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-009-rp2040-porting-interrupt）
- 目标平台口径：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-009-rp2040-porting-interrupt）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-009-rp2040-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-009-rp2040-porting-interrupt）
- 本页编号：R06-009-rp2040-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2040 平台**：本页比较 nRF52 与 RP2040 在「中断优先级反转与屏蔽」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-009-rp2040-porting-interrupt；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-009-rp2040-porting-interrupt）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 TIMER_MODE 与 irq_set_exclusive_handler() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-009-rp2040-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：nRF52：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；SWD/RTT 调试（保留）；RP2040：调试测试点：ISR 入口/出口翻转 GPIO 测延迟；SWD/USB 调试与日志（保留）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-009-rp2040-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）；GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS）；RP2040：IO_IRQ_BANK0；TIMER_IRQ_0；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-009-rp2040-porting-interrupt）。
5. **API/命令/工具链迁移**：nRF52：gpio_add_callback()；nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable()；命令 `echo verify`；RP2040：portYIELD_FROM_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-009-rp2040-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：nRF52：修改中断设定后需并且查验 devicetree 的 interrupts 属性与驱动初始化顺序；RP2040：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-009-rp2040-porting-interrupt 定位码；先按 记录与复现时保留 TIMER_MODE 与 irq_set_exclusive_handler() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-009-rp2040-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-009-rp2040-porting-interrupt）。
8. **模块接线与电源/保护迁移**：nRF52：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-009-rp2040-porting-interrupt）。
9. **错误码/日志定位与失败回退**：nRF52：GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM）；中断优先级非法或高于 Zephyr 允许值触发断言；ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言；RP2040：中断反复进入（未清 IO_BANK0 INTRx 状态）；GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）；ISR 中调用非 FromISR API 触发 configASSERT；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-009-rp2040-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：nRF52 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；RP2040：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-009-rp2040-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 RP2040 两侧版本、实测值与遗留差异（本表 R06-009-rp2040-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-009-rp2040-porting-interrupt；源侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-009-rp2040-porting-interrupt）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | RP2040：调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | 按「中断优先级反转与屏蔽」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 控制器/寄存器/中断优先级 | nRF52：NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | RP2040：IO_IRQ_BANK0 | 按「中断优先级反转与屏蔽」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| RTOS API/命令/工具链 | nRF52：gpio_add_callback() | RP2040：portYIELD_FROM_ISR() | 按「中断优先级反转与屏蔽」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 错误码/喂狗/日志定位 | nRF52：GPIOTE/PPI 通道耗尽（NRF_ERROR_NO_MEM） | RP2040：中断反复进入（未清 IO_BANK0 INTRx 状态） | 按「中断优先级反转与屏蔽」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |
| 验证/回归/迁移清单 | nRF52：west --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「中断优先级反转与屏蔽」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-009） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-009
// 主题: 中断优先级反转与屏蔽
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Pico WH · R06-009
// 主题: 中断优先级反转与屏蔽
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

## 使用与核验建议

围绕 RP2040 的「中断优先级反转与屏蔽」，先在实板或仿真中测试 GPIO14/GPIO15（UART1/I2C1），再对照 irq_set_exclusive_handler() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-009-rp2040-porting-interrupt）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-rp2040-porting-interrupt）。

## 易错点与边界条件

- 中断反复进入（未清 IO_BANK0 INTRx 状态）（本篇 R06-009-rp2040-porting-interrupt 观察项）。
- GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）（本表 R06-009-rp2040-porting-interrupt 观察项）。
- ISR 中调用非 FromISR API 触发 configASSERT（本表 R06-009-rp2040-porting-interrupt 观察项）。
- 设置边界：GPIO14/GPIO15（UART1/I2C1） 与 irq_set_exclusive_handler() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-009-rp2040-porting-interrupt）。
- 版本边界：R06-009-rp2040-porting-interrupt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-rp2040-porting-interrupt）。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO14/GPIO15（UART1/I2C1） 与 irq_set_exclusive_handler() 的目标接口差异（R06-009-rp2040-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 改写为目标侧 IO_IRQ_BANK0，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-rp2040-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gpio_add_callback() 改写为目标侧 portYIELD_FROM_ISR()，重写任务/队列/信号量/定时器/中断/看门狗与 中断反复进入（未清 IO_BANK0 INTRx 状态） 的错误恢复（R06-009-rp2040-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-rp2040-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-009-rp2040-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Pico WH）：围绕「中断优先级反转与屏蔽」在 GPIO14/GPIO15（UART1/I2C1） 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并复核 `PIO->IRQ（PIO 中断，按 PIO 实例）` 的读回值（R06-009-rp2040-porting-interrupt）。
- 任务 B：以 irq_set_exclusive_handler() 作交叉查验，对照 `IO_IRQ_BANK0` 与 `GPIO6–GPIO9（SPI0 常用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-rp2040-porting-interrupt）。
- 任务 C：构造「panic: ...（assert/内存越界）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图（R06-009-rp2040-porting-interrupt）。
- 验收记录：型号 Pico WH｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-rp2040-porting-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | RP2040 | Pico WH
# 主题: 中断优先级反转与屏蔽 | 域: 中断优先级与响应 | 焦点: GPIO14/GPIO15（UART1/I2C1）
arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO14/GPIO15（UART1/I2C1）；GPIO 中断输入（普通 GPIO，边沿/电平触发） | IO_IRQ_BANK0 / 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 的复用、电平、调试口与时钟约束 | R06-009-P139 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 7 ms；超时示例 189 ms | TIMER->INTR / INTE / INTF（alarm 中断） / PIO->IRQ（PIO 中断，按 PIO 实例）；示例位域 0x1F，按 nRF52840 Product Specification v1.11 读回 | R06-009-R996 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 886 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T359 |
| 保护/恢复与错误项 | 错误示例：GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E484 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | nRF52 → RP2040；保留日志/波形/寄存器读回与版本 | R06-009-C294 |

- 本页核对顺序：GPIO14/GPIO15（UART1/I2C1） → TIMER->INTR / INTE / INTF（alarm 中断） → GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-rp2040-porting-interrupt）。
- 本页唯一编号：R06-009-rp2040-porting-interrupt-2544；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试测试点：ISR 入口/出口翻转 GPIO 测延迟（本页 R06-009-rp2040-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | SWD/USB 调试与日志（保留） | TIMER_IRQ_0 | gpio_set_irq_enabled() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-009-rp2040-porting-interrupt-S1-3706 |
| 快照 2（中断优先级与响应） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-009-rp2040-porting-interrupt-S2-0148 |
| 快照 3（中断优先级与响应） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-009-rp2040-porting-interrupt-S3-0965 |
| 快照 4（中断优先级与响应） | GPIO4/GPIO5（I2C0 SDA/SCL） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-009-rp2040-porting-interrupt-S4-6107 |
| 快照 5（中断优先级与响应） | GPIO6–GPIO9（SPI0 常用） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | panic: ...（assert/内存越界） | `ninja -C build` | R06-009-rp2040-porting-interrupt-S5-9137 |
| 快照 6（中断优先级与响应） | GPIO10–GPIO13（SPI1） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-009-rp2040-porting-interrupt-S6-7376 |
| 快照 7（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-009-rp2040-porting-interrupt-S7-6443 |
| 快照 8（中断优先级与响应） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-009-rp2040-porting-interrupt-S8-1360 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | TIMER_IRQ_0 | gpio_set_irq_enabled() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-009-rp2040-porting-interrupt-S9-0107 |
| 快照 10（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-009-rp2040-porting-interrupt-S10-5394 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_2 LAT=10us FLAGS=0xED` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V994 |
| V2 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_3 LAT=33us FLAGS=0x28` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V707 |
| V3 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_0 LAT=27us FLAGS=0xD6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V014 |
| V4 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_2 LAT=39us FLAGS=0x8C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V058 |
| V5 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_0 LAT=25us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V532 |
| V6 | `IRQ=EXTI14 PRIO=9 GROUP=NVIC_2 LAT=39us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V841 |
| V7 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_0 LAT=35us FLAGS=0xFD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V502 |
| V8 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_0 LAT=13us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V602 |
| V9 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_0 LAT=28us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V127 |
| V10 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_1 LAT=32us FLAGS=0x16` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V750 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-009-rp2040-porting-interrupt）：适用 Pico WH，主题「中断优先级反转与屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-rp2040-porting-010.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-009.md)
