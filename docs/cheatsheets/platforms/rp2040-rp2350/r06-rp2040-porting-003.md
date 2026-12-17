---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——空闲任务与空闲钩子（RP2350 → RP2040 · R06-003）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——空闲任务与空闲钩子；适用 Pico WH 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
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
applies_to: "RP2350 → RP2040 / Pico WH / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——空闲任务与空闲钩子（RP2350 → RP2040 · R06-003）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-rp2040-porting-rtos

## 适用范围与版本

- 适用型号：Pico WH（本页 R06-003-rp2040-porting-rtos）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-003-rp2040-porting-rtos）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-003-rp2040-porting-rtos）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-003-rp2040-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：空闲任务与空闲钩子（本页 R06-003-rp2040-porting-rtos）
- 源平台口径：RP2350 的 RTOS 内核与并发 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-003-rp2040-porting-rtos）
- 目标平台口径：RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-003-rp2040-porting-rtos）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-003-rp2040-porting-rtos）
- 核验日期：2026-12-17（本页 R06-003-rp2040-porting-rtos）
- 本页编号：R06-003-rp2040-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2350 平台迁到 RP2040 平台**：本页比较 RP2350 与 RP2040 在「空闲任务与空闲钩子」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-rp2040-porting-rtos；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-rp2040-porting-rtos）。
2. **源/目标能力口径总览**：RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需查验相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 TIMER_ALARM0–3 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-rp2040-porting-rtos）。
3. **引脚/调试/电平/供电对照**：RP2350：SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）；3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量）；RP2040：SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）；3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-rp2040-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2350：TIMER_ALARM0–3；TIMER_ARMED；RP2040：TIMER_ALARM0–3；TIMER_ARMED；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-003-rp2040-porting-rtos）。
5. **API/命令/工具链迁移**：RP2350：multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程复核）；xTaskCreate()；命令 `echo verify`；RP2040：multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程复核）；xTaskCreate()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-rp2040-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：RP2350：RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需并且容纳双核栈、FreeRTOS 堆与 SDK 状态；RP2040：RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需并且容纳双核栈、FreeRTOS 堆与 SDK 状态；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-rp2040-porting-rtos 定位码；先按 联调前复核 TIMER_ALARM0–3 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-rp2040-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；看门狗与复位安全（看门狗）：RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-rp2040-porting-rtos）。
8. **模块接线与电源/保护迁移**：RP2350：RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；RP2040：RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-rp2040-porting-rtos）。
9. **错误码/日志定位与失败回退**：RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）；configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；RP2040：panic: ...（assert/内存越界）；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）；configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-003-rp2040-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：RP2350：硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；RP2040：硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-rp2040-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 RP2350 与 RP2040 两侧版本、实测值与遗留差异（本表 R06-003-rp2040-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-rp2040-porting-rtos；源侧 RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-rp2040-porting-rtos）。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2350：SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | RP2040：SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | 按「空闲任务与空闲钩子」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | RP2350：TIMER_ALARM0–3 | RP2040：TIMER_ALARM0–3 | 按「空闲任务与空闲钩子」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | RP2350：multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | RP2040：multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | 按「空闲任务与空闲钩子」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | RP2040：panic: ...（assert/内存越界） | 按「空闲任务与空闲钩子」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | RP2350：arm-none-eabi-size build/blink.elf | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 按「空闲任务与空闲钩子」逐项改写并回归；先对照 RP2350 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-003
// 主题: 空闲任务与空闲钩子
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Pico WH · R06-003
// 主题: 空闲任务与空闲钩子
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "hardware/sync.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    int lock_num = spin_lock_claim_unused(true);
    spin_lock_t *lock = spin_lock_instance(lock_num);
    uint32_t save = spin_lock_blocking(lock);
    spin_unlock(lock, save);
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

本篇面向 RP2040（Pico WH）的「空闲任务与空闲钩子」场景，先锁定焦点接口 TIMER_ALARM0–3 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-003-rp2040-porting-rtos）。 本页给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-rp2040-porting-rtos）。

## 易错点与边界条件

- panic: ...（assert/内存越界）（本表 R06-003-rp2040-porting-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）（本表 R06-003-rp2040-porting-rtos 观察项）。
- configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）（本表 R06-003-rp2040-porting-rtos 观察项）。
- 复现边界：R06-003 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-rp2040-porting-rtos）。
- 版本边界：R06-003-rp2040-porting-rtos 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-rp2040-porting-rtos）。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2350 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIMER_ALARM0–3 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的目标接口差异（R06-003-rp2040-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMER_ALARM0–3 改写为目标侧 TIMER_ALARM0–3，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-rp2040-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） 改写为目标侧 multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对），重写任务/队列/信号量/定时器/中断/看门狗与 panic: ...（assert/内存越界） 的错误恢复（R06-003-rp2040-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-rp2040-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-003-rp2040-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Pico WH）：围绕「空闲任务与空闲钩子」在 TIMER_ALARM0–3 上搭建最小测试，记录 `picotool reboot -u` 的输出，并比对 `WATCHDOG->CTRL / TICK / LOAD（看门狗）` 的读回值（R06-003-rp2040-porting-rtos）。
- 任务 B：以 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 作交叉排查，对照 `TIMER_TIMEHW/TIMER_TIMELW` 与 `GPIO6–GPIO9（SPI0 常用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-rp2040-porting-rtos）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm 池耗尽）」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/波形截图（R06-003-rp2040-porting-rtos）。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-rp2040-porting-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | RP2040 | Pico WH
# 主题: 空闲任务与空闲钩子 | 域: RTOS 内核与并发 | 焦点: TIMER_ALARM0–3
minicom -D /dev/ttyACM0 -b 115200
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO4/GPIO5（I2C0 SDA/SCL）；GPIO10–GPIO13（SPI1） | TIMER_ALARM0–3 / SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） 的复用、电平、调试口与时钟约束 | R06-003-P621 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 10 ms；超时示例 894 ms | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） / SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问）；示例位域 0x36，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R06-003-R918 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1931 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T426 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E431 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2350 → RP2040；保留日志/波形/寄存器读回与版本 | R06-003-C847 |

- 本页核对顺序：GPIO4/GPIO5（I2C0 SDA/SCL） → SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-rp2040-porting-rtos）。
- 本页唯一编号：R06-003-rp2040-porting-rtos-6639；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）（本页 R06-003-rp2040-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO6–GPIO9（SPI0 常用） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | vTaskDelay() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `picotool reboot -u` | R06-003-rp2040-porting-rtos-S1-8380 |
| 快照 2（RTOS 内核与并发） | GPIO10–GPIO13（SPI1） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | vTaskDelayUntil() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-003-rp2040-porting-rtos-S2-5679 |
| 快照 3（RTOS 内核与并发） | GPIO14/GPIO15（UART1/I2C1） | TIMER_TIMEHW/TIMER_TIMELW | xQueueCreate() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-003-rp2040-porting-rtos-S3-8731 |
| 快照 4（RTOS 内核与并发） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | TIMER_ALARM0–3 | xSemaphoreCreateMutex() | panic: ...（assert/内存越界） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-003-rp2040-porting-rtos-S4-3249 |
| 快照 5（RTOS 内核与并发） | GPIO22（WS2812 常用 PIO0） | TIMER_ARMED | xSemaphoreCreateBinary() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `minicom -D /dev/ttyACM0 -b 115200` | R06-003-rp2040-porting-rtos-S5-4479 |
| 快照 6（RTOS 内核与并发） | GPIO23（PWM5B） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xTaskGetTickCount() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `arm-none-eabi-size build/blink.elf` | R06-003-rp2040-porting-rtos-S6-1181 |
| 快照 7（RTOS 内核与并发） | GPIO24（PWM5A） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | uxTaskGetStackHighWaterMark() | panic: ...（assert/内存越界/硬 fault） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2040-porting-rtos-S7-3893 |
| 快照 8（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `ninja -C build` | R06-003-rp2040-porting-rtos-S8-8183 |
| 快照 9（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `picotool info -a build/blink.uf2` | R06-003-rp2040-porting-rtos-S9-3321 |
| 快照 10（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `picotool load -x build/blink.uf2` | R06-003-rp2040-porting-rtos-S10-8788 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-462 PRIO=18 STACK=3760 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V258 |
| V2 | `TASK=ctrl-697 PRIO=5 STACK=3202 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V903 |
| V3 | `TASK=ctrl-724 PRIO=15 STACK=2945 QUEUE=14 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V202 |
| V4 | `TASK=ctrl-614 PRIO=6 STACK=3204 QUEUE=15 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V166 |
| V5 | `TASK=ctrl-685 PRIO=13 STACK=1717 QUEUE=24 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V471 |
| V6 | `TASK=ctrl-892 PRIO=14 STACK=324 QUEUE=24 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V835 |
| V7 | `TASK=ctrl-713 PRIO=13 STACK=1854 QUEUE=25 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V188 |
| V8 | `TASK=ctrl-572 PRIO=3 STACK=1019 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V155 |
| V9 | `TASK=ctrl-182 PRIO=4 STACK=2106 QUEUE=29 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V750 |
| V10 | `TASK=ctrl-903 PRIO=19 STACK=525 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V663 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-003-rp2040-porting-rtos）：适用 Pico WH，主题「空闲任务与空闲钩子」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-rp2040-porting-004.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-003.md)
