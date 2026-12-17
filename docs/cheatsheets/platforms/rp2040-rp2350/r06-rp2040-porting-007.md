---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——任务绑核与中断亲和（RP2350 → RP2040 · R06-007）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——任务绑核与中断亲和；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "RP2350 → RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——任务绑核与中断亲和（RP2350 → RP2040 · R06-007）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-rp2040-porting-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi Pico（本页 R06-007-rp2040-porting-scheduling）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-007-rp2040-porting-scheduling）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-007-rp2040-porting-scheduling）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-007-rp2040-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：任务绑核与中断亲和（本页 R06-007-rp2040-porting-scheduling）
- 源平台口径：RP2350 的 调度与实时性 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-007-rp2040-porting-scheduling）
- 目标平台口径：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-007-rp2040-porting-scheduling）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-007-rp2040-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-007-rp2040-porting-scheduling）
- 本页编号：R06-007-rp2040-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2350 平台迁到 RP2040 平台**：本页比较 RP2350 与 RP2040 在「任务绑核与中断亲和」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-007-rp2040-porting-scheduling；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-007-rp2040-porting-scheduling）。
2. **源/目标能力口径总览**：RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 GPIO10–GPIO13（SPI1/HSTX 复用） 与 xTaskGetTickCount() 分别来自源/目标，逐项校验后再动手改写（本表 R06-007-rp2040-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：RP2350：GPIO6–GPIO9（SPI0）；GPIO10–GPIO13（SPI1/HSTX 复用）；RP2040：GPIO6–GPIO9（SPI0 常用）；GPIO10–GPIO13（SPI1）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-007-rp2040-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2350：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；RP2040：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本表 R06-007-rp2040-porting-scheduling）。
5. **API/命令/工具链迁移**：RP2350：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；命令 `echo verify`；RP2040：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-007-rp2040-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：RP2350：RP2350 的双核调度需并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；RP2040：RP2040 的双核调度需并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-007-rp2040-porting-scheduling 定位码；先按 设定前查验 GPIO10–GPIO13（SPI1/HSTX 复用） 与 xTaskGetTickCount() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-007-rp2040-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-007-rp2040-porting-scheduling）。
8. **模块接线与电源/保护迁移**：RP2350：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-007-rp2040-porting-scheduling）。
9. **错误码/日志定位与失败回退**：RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；双核负载不均或共享资源竞争导致周期性抖动；RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；双核负载不均或共享资源竞争导致周期性抖动；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-007-rp2040-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：RP2350：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；RP2040：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-007-rp2040-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 RP2350 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-007-rp2040-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-rp2040-porting-scheduling；源侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），目标侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-rp2040-porting-scheduling）。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2350：GPIO6–GPIO9（SPI0） | RP2040：GPIO6–GPIO9（SPI0 常用） | 按「任务绑核与中断亲和」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | RP2350：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | RP2040：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | 按「任务绑核与中断亲和」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | RP2350：xTaskGetTickCount() | RP2040：xTaskGetTickCount() | 按「任务绑核与中断亲和」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | RP2350：RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | 按「任务绑核与中断亲和」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 按「任务绑核与中断亲和」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-007
// 主题: 任务绑核与中断亲和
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-007
// 主题: 任务绑核与中断亲和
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

联调 RP2040（Raspberry Pi Pico）的「任务绑核与中断亲和」前，先读清 GPIO10–GPIO13（SPI1） 与 xTaskGetTickCount() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-007-rp2040-porting-scheduling）。 本页给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-rp2040-porting-scheduling）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-007-rp2040-porting-scheduling 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-007-rp2040-porting-scheduling 观察项）。
- 双核负载不均或共享资源竞争导致周期性抖动（本表 R06-007-rp2040-porting-scheduling 观察项）。
- 复现边界：R06-007 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-rp2040-porting-scheduling）。
- 版本边界：R06-007-rp2040-porting-scheduling 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-rp2040-porting-scheduling）。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2350 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO10–GPIO13（SPI1） 与 xTaskGetTickCount() 的目标接口差异（R06-007-rp2040-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW 改写为目标侧 configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-rp2040-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 xTaskGetTickCount()，重写任务/队列/信号量/定时器/中断/看门狗与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的错误恢复（R06-007-rp2040-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-rp2040-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-007-rp2040-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Raspberry Pi Pico）：围绕「任务绑核与中断亲和」在 GPIO10–GPIO13（SPI1） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 的读回值（R06-007-rp2040-porting-scheduling）。
- 任务 B：以 xTaskGetTickCount() 作交叉核对，对照 `TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量）` 与 `GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-rp2040-porting-scheduling）。
- 任务 C：构造「栈水位不足在中断嵌套/打印时溢出」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-007-rp2040-porting-scheduling）。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：调度与实时性（交叉五类）｜R06-007｜本表 R06-007-rp2040-porting-scheduling｜核验人/日期：______。

```bash
# R06-007 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 任务绑核与中断亲和 | 域: 调度与实时性 | 焦点: GPIO10–GPIO13（SPI1）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO10–GPIO13（SPI1）；普通 GPIO 心跳/切换测试点（两核各一个测试点） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW / GPIO6–GPIO9（SPI0 常用） 的复用、电平、调试口与时钟约束 | R06-007-P642 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 19 ms；超时示例 1618 ms | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） / FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；示例位域 0x64，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R06-007-R031 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 966 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T064 |
| 保护/恢复与错误项 | 错误示例：SMP 下未使用锁保护共享全局变量/外设导致竞态；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E656 |
| 复核命令与证据 | `picotool reboot -u` | RP2350 → RP2040；保留日志/波形/寄存器读回与版本 | R06-007-C838 |

- 本页核对顺序：GPIO10–GPIO13（SPI1） → SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） → SMP 下未使用锁保护共享全局变量/外设导致竞态 → `picotool reboot -u`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-rp2040-porting-scheduling）。
- 本页唯一编号：R06-007-rp2040-porting-scheduling-5997；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO6–GPIO9（SPI0 常用）（本页 R06-007-rp2040-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskGetRunTimeStats() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-007-rp2040-porting-scheduling-S1-6879 |
| 快照 2（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskList() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-007-rp2040-porting-scheduling-S2-8256 |
| 快照 3（调度与实时性） | GPIO10–GPIO13（SPI1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskCreatePinnedToCore() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-007-rp2040-porting-scheduling-S3-7213 |
| 快照 4（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | taskYIELD() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-007-rp2040-porting-scheduling-S4-5454 |
| 快照 5（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | get_core_num()（SDK 查询当前核） | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-007-rp2040-porting-scheduling-S5-9293 |
| 快照 6（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | time_us_64()（TIMER 微秒时间戳） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-007-rp2040-porting-scheduling-S6-8600 |
| 快照 7（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | multicore_fifo_push_blocking() | panic: ...（assert/内存越界） | `ninja -C build` | R06-007-rp2040-porting-scheduling-S7-4799 |
| 快照 8（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskDelay() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-007-rp2040-porting-scheduling-S8-2458 |
| 快照 9（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | vTaskDelayUntil() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-007-rp2040-porting-scheduling-S9-3058 |
| 快照 10（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | xTaskGetTickCount() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-007-rp2040-porting-scheduling-S10-6519 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=31ms JITTER=5us LOAD=13% SWITCH=18us DL=0xC9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V516 |
| V2 | `PERIOD=5ms JITTER=139us LOAD=82% SWITCH=22us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V632 |
| V3 | `PERIOD=39ms JITTER=48us LOAD=86% SWITCH=30us DL=0xF9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V769 |
| V4 | `PERIOD=48ms JITTER=82us LOAD=34% SWITCH=26us DL=0xA6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V925 |
| V5 | `PERIOD=32ms JITTER=70us LOAD=90% SWITCH=10us DL=0x4D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V735 |
| V6 | `PERIOD=20ms JITTER=106us LOAD=44% SWITCH=10us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V833 |
| V7 | `PERIOD=6ms JITTER=100us LOAD=44% SWITCH=17us DL=0x45` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V674 |
| V8 | `PERIOD=50ms JITTER=10us LOAD=21% SWITCH=13us DL=0x04` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V326 |
| V9 | `PERIOD=10ms JITTER=57us LOAD=17% SWITCH=3us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V086 |
| V10 | `PERIOD=7ms JITTER=133us LOAD=7% SWITCH=2us DL=0x90` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-007-V679 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-007-rp2040-porting-scheduling）：适用 Raspberry Pi Pico，主题「任务绑核与中断亲和」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-rp2040-porting-008.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-007.md)
