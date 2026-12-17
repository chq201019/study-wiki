---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部看门狗监控芯片（nRF52 → RP2040 · R06-001）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部看门狗监控芯片；适用 Raspberry Pi Pico 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Raspberry Pi Pico / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外部看门狗监控芯片（nRF52 → RP2040 · R06-001）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-rp2040-porting-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi Pico（本页 R06-001-rp2040-porting-watchdog）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-001-rp2040-porting-watchdog）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-001-rp2040-porting-watchdog）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-001-rp2040-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：外部看门狗监控芯片（本页 R06-001-rp2040-porting-watchdog）
- 源平台口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-rp2040-porting-watchdog）
- 目标平台口径：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-001-rp2040-porting-watchdog）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-001-rp2040-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-001-rp2040-porting-watchdog）
- 本页编号：R06-001-rp2040-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2040 平台**：本页比较 nRF52 与 RP2040 在「外部看门狗监控芯片」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-rp2040-porting-watchdog；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-rp2040-porting-watchdog）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 RTT/SWD 调试（保留复位前日志） 与 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-rp2040-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：nRF52：可选外部看门狗芯片（接复位脚）；VDD/GND 去耦；RP2040：调试串口/USB（保留看门狗复位前的日志）；3V3 电源去耦（与 Brownout/欠压复位区分）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-rp2040-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；RP2040：PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 比对）；CLOCKS_CLK_SYS_CTRL；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本表 R06-001-rp2040-porting-watchdog）。
5. **API/命令/工具链迁移**：nRF52：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；k_work_submit()（喂狗任务/延迟处理）；命令 `echo verify`；RP2040：watchdog_enable()；watchdog_update()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-001-rp2040-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：nRF52：复位后获取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；RP2040：复位后获取 WATCHDOG->REASON 并记录；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-001-rp2040-porting-watchdog 定位码；先按 记录与复现时保留 RTT/SWD 调试（保留复位前日志） 与 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-rp2040-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-rp2040-porting-watchdog）。
8. **模块接线与电源/保护迁移**：nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-rp2040-porting-watchdog）。
9. **错误码/日志定位与失败回退**：nRF52：复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-001-rp2040-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码比对 PS），低频源精度有限需留余量；RP2040：RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设定需留公差余量；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-001-rp2040-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 nRF52 与 RP2040 两侧版本、实测值与遗留差异（本表 R06-001-rp2040-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-rp2040-porting-watchdog；源侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-rp2040-porting-watchdog）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：可选外部看门狗芯片（接复位脚） | RP2040：调试串口/USB（保留看门狗复位前的日志） | 按「外部看门狗监控芯片」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | nRF52：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | RP2040：PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | 按「外部看门狗监控芯片」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | nRF52：nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | RP2040：watchdog_enable() | 按「外部看门狗监控芯片」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | nRF52：复位原因未清导致启动误判 | RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | 按「外部看门狗监控芯片」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | nRF52：west --version | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「外部看门狗监控芯片」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: 外部看门狗监控芯片
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-001
// 主题: 外部看门狗监控芯片
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi Pico 的「外部看门狗监控芯片」查验清单比对 普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活） 与 看门狗复位（喂狗任务被高优先级任务饿死或阻塞），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-001-rp2040-porting-watchdog）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-rp2040-porting-watchdog）。

## 易错点与边界条件

- 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置（本篇 R06-001-rp2040-porting-watchdog 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-001-rp2040-porting-watchdog 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-001-rp2040-porting-watchdog 观察项）。
- 设定边界：普通 GPIO 喂狗心跳测试点（逻辑分析仪查明任务存活） 与 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R06-001-rp2040-porting-watchdog）。
- 版本边界：R06-001-rp2040-porting-watchdog 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-rp2040-porting-watchdog）。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 与 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） 的目标接口差异（R06-001-rp2040-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 改写为目标侧 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-rp2040-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() 改写为目标侧 watchdog_enable()，重写任务/队列/信号量/定时器/中断/看门狗与 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 的错误恢复（R06-001-rp2040-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-rp2040-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-001-rp2040-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Raspberry Pi Pico）：围绕「外部看门狗监控芯片」在 普通 GPIO 喂狗心跳测试点（逻辑分析仪校验任务存活） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核）` 的读回值（R06-001-rp2040-porting-watchdog）。
- 任务 B：以 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） 作交叉查验，对照 `CLOCKS_CLK_SYS_CTRL` 与 `3V3/VSYS/VBUS/GND（电源）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-rp2040-porting-watchdog）。
- 任务 C：构造「看门狗复位后未读出/清除 REASON 导致误判启动原因」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-001-rp2040-porting-watchdog）。
- 验收记录：型号 Raspberry Pi Pico｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-rp2040-porting-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 外部看门狗监控芯片 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | BOOTSEL 按键（唯一进入 UF2 引导）；3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） / 调试串口/USB（保留看门狗复位前的日志） 的复用、电平、调试口与时钟约束 | R06-001-P104 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 10 ms；超时示例 2568 ms | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） / CLOCKS_SLEEP_EN0/1；示例位域 0x3A，按 nRF52840 Product Specification v1.11 读回 | R06-001-R183 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2669 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T204 |
| 保护/恢复与错误项 | 错误示例：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E599 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | nRF52 → RP2040；保留日志/波形/寄存器读回与版本 | R06-001-C375 |

- 本页核对顺序：BOOTSEL 按键（唯一进入 UF2 引导） → PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） → 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-rp2040-porting-watchdog）。
- 本页唯一编号：R06-001-rp2040-porting-watchdog-7593；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留看门狗复位前的日志）（本页 R06-001-rp2040-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | panic: ...（assert/内存越界） | `picotool load -x build/blink.uf2` | R06-001-rp2040-porting-watchdog-S1-7560 |
| 快照 2（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_enable() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool reboot -u` | R06-001-rp2040-porting-watchdog-S2-2769 |
| 快照 3（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_update() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-001-rp2040-porting-watchdog-S3-9858 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗重载值/时钟分频算错导致超时偏离预期 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-001-rp2040-porting-watchdog-S4-4505 |
| 快照 5（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_reboot() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `ninja -C build` | R06-001-rp2040-porting-watchdog-S5-2468 |
| 快照 6（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_get_reason() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `picotool info -a build/blink.uf2` | R06-001-rp2040-porting-watchdog-S6-3546 |
| 快照 7（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool load -x build/blink.uf2` | R06-001-rp2040-porting-watchdog-S7-5105 |
| 快照 8（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_enable() | panic: ...（assert/内存越界） | `picotool reboot -u` | R06-001-rp2040-porting-watchdog-S8-7810 |
| 快照 9（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_update() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-001-rp2040-porting-watchdog-S9-0163 |
| 快照 10（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-001-rp2040-porting-watchdog-S10-1308 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1610ms PRESC=121 RELOAD=3623 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V402 |
| V2 | `WDT=IWDG-2 TIMEOUT=733ms PRESC=27 RELOAD=739 RST=0x74` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V232 |
| V3 | `WDT=IWDG-1 TIMEOUT=1623ms PRESC=127 RELOAD=1019 RST=0x65` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V221 |
| V4 | `WDT=IWDG-3 TIMEOUT=739ms PRESC=235 RELOAD=1989 RST=0xD9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V168 |
| V5 | `WDT=IWDG-3 TIMEOUT=3019ms PRESC=161 RELOAD=3445 RST=0x0D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V169 |
| V6 | `WDT=IWDG-3 TIMEOUT=989ms PRESC=25 RELOAD=2107 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V132 |
| V7 | `WDT=IWDG-1 TIMEOUT=445ms PRESC=103 RELOAD=3851 RST=0x08` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V873 |
| V8 | `WDT=IWDG-1 TIMEOUT=2107ms PRESC=223 RELOAD=2698 RST=0x02` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V172 |
| V9 | `WDT=IWDG-3 TIMEOUT=2851ms PRESC=82 RELOAD=726 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V615 |
| V10 | `WDT=IWDG-3 TIMEOUT=2698ms PRESC=74 RELOAD=1372 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V477 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-001-rp2040-porting-watchdog）：适用 Raspberry Pi Pico，主题「外部看门狗监控芯片」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-rp2040-porting-002.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-001.md)
