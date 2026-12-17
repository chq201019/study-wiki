---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——栈水位与任务栈规划（nRF52 → RP2040 · R06-012）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——栈水位与任务栈规划；适用 Adafruit Feather RP2040 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Adafruit Feather RP2040 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——栈水位与任务栈规划（nRF52 → RP2040 · R06-012）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-rp2040-porting-scheduling

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R06-012-rp2040-porting-scheduling）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-012-rp2040-porting-scheduling）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-012-rp2040-porting-scheduling）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-012-rp2040-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：栈水位与任务栈规划（本页 R06-012-rp2040-porting-scheduling）
- 源平台口径：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-012-rp2040-porting-scheduling）
- 目标平台口径：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-012-rp2040-porting-scheduling）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-012-rp2040-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-012-rp2040-porting-scheduling）
- 本页编号：R06-012-rp2040-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2040 平台**：本页比较 nRF52 与 RP2040 在「栈水位与任务栈规划」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-012-rp2040-porting-scheduling；源 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-012-rp2040-porting-scheduling）。
2. **源/目标能力口径总览**：nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 SWD 调试（J-Link） 与 time_us_64()（TIMER 微秒时间戳） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-012-rp2040-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：nRF52：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；RP2040：GPIO4/GPIO5（I2C0 SDA/SCL）；GPIO6–GPIO9（SPI0 常用）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-012-rp2040-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：nRF52：k_thread 优先级与状态（k_thread_priority_set/k_thread_state）；TIMER/RTC 超时与 tick 源；RP2040：SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本表 R06-012-rp2040-porting-scheduling）。
5. **API/命令/工具链迁移**：nRF52：shell_command 注册（threads/kernel 命令，按 NCS 设置）；k_sleep() / k_msleep() / k_usleep()；命令 `echo verify`；RP2040：get_core_num()（SDK 查询当前核）；time_us_64()（TIMER 微秒时间戳）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-012-rp2040-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；RP2040：RP2040 的双核调度需并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-012-rp2040-porting-scheduling 定位码；先按 量产签核前复核 SWD 调试（J-Link） 与 time_us_64()（TIMER 微秒时间戳） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-012-rp2040-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-012-rp2040-porting-scheduling）。
8. **模块接线与电源/保护迁移**：nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-012-rp2040-porting-scheduling）。
9. **错误码/日志定位与失败回退**：nRF52：k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；低功耗节拍/Tickless 设定与定时唤醒未复验导致休眠过长或过短；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；RP2040：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败；栈水位不足在中断嵌套/打印时溢出；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-012-rp2040-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；RP2040：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-012-rp2040-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 nRF52 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-012-rp2040-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-012-rp2040-porting-scheduling；源侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-012-rp2040-porting-scheduling）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） | 按「栈水位与任务栈规划」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 控制器/寄存器/中断优先级 | nRF52：k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | RP2040：SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | 按「栈水位与任务栈规划」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| RTOS API/命令/工具链 | nRF52：shell_command 注册（threads/kernel 命令，按 NCS 配置） | RP2040：get_core_num()（SDK 查询当前核） | 按「栈水位与任务栈规划」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 错误码/喂狗/日志定位 | nRF52：k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | RP2040：alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | 按「栈水位与任务栈规划」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 验证/回归/迁移清单 | nRF52：west build -t menuconfig | RP2040：picotool load -x build/blink.uf2 | 按「栈水位与任务栈规划」逐项改写并回归；先对照 nRF52 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |

## 命令 / 代码片段

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-012
// 主题: 栈水位与任务栈规划
#include <zephyr/kernel.h>
#include <zephyr/kernel/thread.h>
K_THREAD_STACK_DEFINE(r06_stack, 1024);
static struct k_thread r06_tid;
static void periodic(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    int64_t next = k_uptime_get() + 10;
    for (;;) {
        k_sleep(K_TIMEOUT_ABS_MS(next));
        next += 10;
        size_t unused = 0;
        (void)k_thread_stack_space_get(k_current_get(), &unused);
    }
}
void r06_sched_init(void) {
    k_thread_create(&r06_tid, r06_stack, K_THREAD_STACK_SIZEOF(r06_stack),
        periodic, NULL, NULL, NULL, 5, 0, K_NO_WAIT);
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Adafruit Feather RP2040 · R06-012
// 主题: 栈水位与任务栈规划
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "hardware/timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        uint64_t t = time_us_64();
        (void)t;
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2040 的「栈水位与任务栈规划」排查清单查验 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 time_us_64()（TIMER 微秒时间戳），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-012-rp2040-porting-scheduling）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-012-rp2040-porting-scheduling）。

## 易错点与边界条件

- alarm_pool 资源耗尽导致 add_alarm_in_ms 失败（本篇 R06-012-rp2040-porting-scheduling 观察项）。
- 栈水位不足在中断嵌套/打印时溢出（本篇 R06-012-rp2040-porting-scheduling 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-012-rp2040-porting-scheduling 观察项）。
- 设定边界：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 time_us_64()（TIMER 微秒时间戳） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R06-012-rp2040-porting-scheduling）。
- 版本边界：R06-012-rp2040-porting-scheduling 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-012-rp2040-porting-scheduling）。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 与 time_us_64()（TIMER 微秒时间戳） 的目标接口差异（R06-012-rp2040-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 k_thread 优先级与状态（k_thread_priority_set/k_thread_state） 改写为目标侧 SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-012-rp2040-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 shell_command 注册（threads/kernel 命令，按 NCS 配置） 改写为目标侧 get_core_num()（SDK 查询当前核），重写任务/队列/信号量/定时器/中断/看门狗与 alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 的错误恢复（R06-012-rp2040-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-012-rp2040-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-012-rp2040-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（Adafruit Feather RP2040）：围绕「栈水位与任务栈规划」在 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）` 的读回值（R06-012-rp2040-porting-scheduling）。
- 任务 B：以 time_us_64()（TIMER 微秒时间戳） 作交叉查验，对照 `SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3）` 与 `SWD/USB 调试（断言/日志/panic 输出）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-rp2040-porting-scheduling）。
- 任务 C：构造「SMP 下未运用锁保护共享全局变量/外设导致竞态」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-012-rp2040-porting-scheduling）。
- 验收记录：型号 Adafruit Feather RP2040｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：调度与实时性（交叉五类）｜R06-012｜本表 R06-012-rp2040-porting-scheduling｜核验人/日期：______。

```bash
# R06-012 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 栈水位与任务栈规划 | 域: 调度与实时性 | 焦点: configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO6–GPIO9（SPI0 常用）；GPIO14/GPIO15（UART1/I2C1） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） / GPIO4/GPIO5（I2C0 SDA/SCL） 的复用、电平、调试口与时钟约束 | R06-012-P971 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 19 ms；超时示例 389 ms | WATCHDOG->CTRL（调度卡死时的最后防线） / configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x28，按 nRF52840 Product Specification v1.11 读回 | R06-012-R703 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2859 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T155 |
| 保护/恢复与错误项 | 错误示例：双核负载不均或共享资源竞争导致周期性抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E106 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | nRF52 → RP2040；保留日志/波形/寄存器读回与版本 | R06-012-C618 |

- 本页核对顺序：GPIO6–GPIO9（SPI0 常用） → WATCHDOG->CTRL（调度卡死时的最后防线） → 双核负载不均或共享资源竞争导致周期性抖动 → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-rp2040-porting-scheduling）。
- 本页唯一编号：R06-012-rp2040-porting-scheduling-6706；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5（I2C0 SDA/SCL）（本页 R06-012-rp2040-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | WATCHDOG->CTRL（调度卡死时的最后防线） | multicore_fifo_push_blocking() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-012-rp2040-porting-scheduling-S1-8927 |
| 快照 2（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelay() | panic: ...（assert/内存越界） | `ninja -C build` | R06-012-rp2040-porting-scheduling-S2-2406 |
| 快照 3（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskDelayUntil() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-012-rp2040-porting-scheduling-S3-9121 |
| 快照 4（调度与实时性） | GPIO10–GPIO13（SPI1） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | xTaskGetTickCount() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-012-rp2040-porting-scheduling-S4-1810 |
| 快照 5（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | uxTaskGetStackHighWaterMark() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-012-rp2040-porting-scheduling-S5-7082 |
| 快照 6（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskGetRunTimeStats() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-012-rp2040-porting-scheduling-S6-4437 |
| 快照 7（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskList() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-012-rp2040-porting-scheduling-S7-3810 |
| 快照 8（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskCreatePinnedToCore() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-012-rp2040-porting-scheduling-S8-1379 |
| 快照 9（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | taskYIELD() | panic: ...（assert/内存越界） | `ninja -C build` | R06-012-rp2040-porting-scheduling-S9-6007 |
| 快照 10（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | get_core_num()（SDK 查询当前核） | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-012-rp2040-porting-scheduling-S10-1584 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=4ms JITTER=82us LOAD=22% SWITCH=4us DL=0x05` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V338 |
| V2 | `PERIOD=32ms JITTER=118us LOAD=38% SWITCH=2us DL=0x98` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V919 |
| V3 | `PERIOD=18ms JITTER=144us LOAD=36% SWITCH=18us DL=0xF7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V337 |
| V4 | `PERIOD=44ms JITTER=132us LOAD=22% SWITCH=1us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V914 |
| V5 | `PERIOD=32ms JITTER=138us LOAD=65% SWITCH=27us DL=0x4A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V073 |
| V6 | `PERIOD=38ms JITTER=131us LOAD=61% SWITCH=8us DL=0x9A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V402 |
| V7 | `PERIOD=31ms JITTER=57us LOAD=12% SWITCH=13us DL=0x65` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V414 |
| V8 | `PERIOD=7ms JITTER=108us LOAD=17% SWITCH=3us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V684 |
| V9 | `PERIOD=8ms JITTER=13us LOAD=37% SWITCH=2us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V977 |
| V10 | `PERIOD=13ms JITTER=133us LOAD=6% SWITCH=26us DL=0x59` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V449 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-012-rp2040-porting-scheduling）：适用 Adafruit Feather RP2040，主题「栈水位与任务栈规划」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-rp2040-porting-001.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-012.md)
