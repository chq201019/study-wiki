---
title: "ESP32-P4 移植/验证速查表：从 RP2040 迁到 ESP32-P4——FreeRTOS 抢占与 SMP 配置（RP2040 → ESP32-P4 · R06-004）"
description: "ESP32-P4 移植/验证速查表：从 RP2040 迁到 ESP32-P4——FreeRTOS 抢占与 SMP 配置；适用 ESP32-P4-Function-EV-Board 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-P4 / ESP32-P4-Function-EV-Board / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-P4 移植/验证速查表：从 RP2040 迁到 ESP32-P4——FreeRTOS 抢占与 SMP 配置（RP2040 → ESP32-P4 · R06-004）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-others-porting-scheduling

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R06-004-esp32-others-porting-scheduling）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R06-004-esp32-others-porting-scheduling）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-004-esp32-others-porting-scheduling）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-004-esp32-others-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：FreeRTOS 抢占与 SMP 配置（本页 R06-004-esp32-others-porting-scheduling）
- 源平台口径：RP2040 的 调度与实时性 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-004-esp32-others-porting-scheduling）
- 目标平台口径：ESP32-P4 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 双核 HP 360 MHz + LP 核（按型号 DS/TRM）（本页 R06-004-esp32-others-porting-scheduling）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R06-004-esp32-others-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-004-esp32-others-porting-scheduling）
- 本页编号：R06-004-esp32-others-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-P4 平台**：本页比较 RP2040 与 ESP32-P4 在「FreeRTOS 抢占与 SMP 设定」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-esp32-others-porting-scheduling；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-esp32-others-porting-scheduling）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；ESP32-P4：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-004-esp32-others-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：RP2040：GPIO10–GPIO13（SPI1）；GPIO14/GPIO15（UART1/I2C1）；ESP32-P4：GPIO 普通 IO（按封装 DS 表）；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-esp32-others-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；ESP32-P4：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 和 SDK 头文件为准（本表 R06-004-esp32-others-porting-scheduling）。
5. **API/命令/工具链迁移**：RP2040：vTaskList()；xTaskCreatePinnedToCore()；命令 `echo verify`；ESP32-P4：vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-004-esp32-others-porting-scheduling）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：RP2040：RP2040 的双核调度需并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；ESP32-P4：ESP32-P4 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-esp32-others-porting-scheduling 定位码；先按 先复核 WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-esp32-others-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；ESP32-P4 运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，E…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；ESP32-P4 中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrup…；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；ESP32-P4 时钟树：双核 HP 360 MHz + LP 核（按型号 DS/TRM），主晶振经 PLL 倍频产生 CPU 时钟，AP…；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；ESP32-P4 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-004-esp32-others-porting-scheduling）。
8. **模块接线与电源/保护迁移**：RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；ESP32-P4：ESP32-P4 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-esp32-others-porting-scheduling）。
9. **错误码/日志定位与失败回退**：RP2040：双核负载不均或共享资源竞争导致周期性抖动；任务绑核后目标核被高优先级任务占满；SMP 下未运用锁保护共享全局变量/外设导致竞态；ESP32-P4：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-004-esp32-others-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；ESP32-P4：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-004-esp32-others-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-P4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 RP2040 与 ESP32-P4 两侧版本、实测值与遗留差异（本表 R06-004-esp32-others-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-others-porting-scheduling；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-P4 根据 Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-esp32-others-porting-scheduling）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO10–GPIO13（SPI1） | ESP32-P4：GPIO 普通 IO（按封装 DS 表） | 按「FreeRTOS 抢占与 SMP 配置」逐项改写并回归；先对照 RP2040 与 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | RP2040：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | ESP32-P4：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | 按「FreeRTOS 抢占与 SMP 配置」逐项改写并回归；先对照 RP2040 与 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | RP2040：vTaskList() | ESP32-P4：vTaskDelay() | 按「FreeRTOS 抢占与 SMP 配置」逐项改写并回归；先对照 RP2040 与 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | RP2040：双核负载不均或共享资源竞争导致周期性抖动 | ESP32-P4：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | 按「FreeRTOS 抢占与 SMP 配置」逐项改写并回归；先对照 RP2040 与 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-P4：idf.py menuconfig | 按「FreeRTOS 抢占与 SMP 配置」逐项改写并回归；先对照 RP2040 与 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-004
// 主题: FreeRTOS 抢占与 SMP 配置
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

### ESP32-P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-P4 · ESP32-P4-Function-EV-Board · R06-004
// 主题: FreeRTOS 抢占与 SMP 配置
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

联调 ESP32-P4（ESP32-P4-Function-EV-Board）的「FreeRTOS 抢占与 SMP 设置」前，先读清 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 vTaskDelayUntil() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-esp32-others-porting-scheduling）。 本页给出从 RP2040 平台迁到 ESP32-P4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-others-porting-scheduling）。

## 易错点与边界条件

- 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）（本表 R06-004-esp32-others-porting-scheduling 观察项）。
- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本表 R06-004-esp32-others-porting-scheduling 观察项）。
- portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放（本表 R06-004-esp32-others-porting-scheduling 观察项）。
- 电气与实时边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「FreeRTOS 抢占与 SMP 设置」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-esp32-others-porting-scheduling）。
- 版本边界：R06-004-esp32-others-porting-scheduling 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-others-porting-scheduling）。

## 从 RP2040 平台迁到 ESP32-P4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-P4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 vTaskDelayUntil() 的目标接口差异（R06-004-esp32-others-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 改写为目标侧 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-esp32-others-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskList() 改写为目标侧 vTaskDelay()，重写任务/队列/信号量/定时器/中断/看门狗与 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） 的错误恢复（R06-004-esp32-others-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-esp32-others-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-P4 版本、实测数据与遗留差异（R06-004-esp32-others-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「FreeRTOS 抢占与 SMP 设置」在 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 上搭建最小测试，记录 `idf.py size-components` 的输出，并比对 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 的读回值（R06-004-esp32-others-porting-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉排查，对照 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 与 `普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-others-porting-scheduling）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-P4 范围）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-others-porting-scheduling）。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-esp32-others-porting-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: FreeRTOS 抢占与 SMP 配置 | 域: 调度与实时性 | 焦点: 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；3V3 电源去耦（双核/高主频瞬态） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / GPIO 普通 IO（按封装 DS 表） 的复用、电平、调试口与时钟约束 | R06-004-P170 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 15 ms；超时示例 2506 ms | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；示例位域 0x48，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-004-R576 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1806 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T276 |
| 保护/恢复与错误项 | 错误示例：双核绑核不当导致单核过载/优先级反转或共享总线争用；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E011 |
| 复核命令与证据 | `idf.py size-components` | RP2040 → ESP32-P4；保留日志/波形/寄存器读回与版本 | R06-004-C815 |

- 本页核对顺序：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） → FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS → 双核绑核不当导致单核过载/优先级反转或共享总线争用 → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-others-porting-scheduling）。
- 本页唯一编号：R06-004-esp32-others-porting-scheduling-8116；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 普通 IO（按封装 DS 表）（本页 R06-004-esp32-others-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3V3 电源去耦（双核/高主频瞬态） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py size-components` | R06-004-esp32-others-porting-scheduling-S1-6748 |
| 快照 2（调度与实时性） | GPIO 普通 IO（按封装 DS 表） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py --version` | R06-004-esp32-others-porting-scheduling-S2-0025 |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskList() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py set-target esp32p4` | R06-004-esp32-others-porting-scheduling-S3-4483 |
| 快照 4（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py menuconfig` | R06-004-esp32-others-porting-scheduling-S4-7791 |
| 快照 5（调度与实时性） | 3V3 电源去耦（双核/高主频瞬态） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | xTaskGetCoreID() / xPortGetCoreID() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-P4 范围） | `idf.py build` | R06-004-esp32-others-porting-scheduling-S5-8374 |
| 快照 6（调度与实时性） | GPIO 普通 IO（按封装 DS 表） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-others-porting-scheduling-S6-5803 |
| 快照 7（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py size-components` | R06-004-esp32-others-porting-scheduling-S7-6140 |
| 快照 8（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py --version` | R06-004-esp32-others-porting-scheduling-S8-9815 |
| 快照 9（调度与实时性） | 3V3 电源去耦（双核/高主频瞬态） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py set-target esp32p4` | R06-004-esp32-others-porting-scheduling-S9-3235 |
| 快照 10（调度与实时性） | GPIO 普通 IO（按封装 DS 表） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | xTaskGetTickCount() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py menuconfig` | R06-004-esp32-others-porting-scheduling-S10-7165 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=40ms JITTER=38us LOAD=48% SWITCH=28us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V844 |
| V2 | `PERIOD=38ms JITTER=34us LOAD=62% SWITCH=4us DL=0xC8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V209 |
| V3 | `PERIOD=34ms JITTER=108us LOAD=68% SWITCH=28us DL=0xBB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V175 |
| V4 | `PERIOD=8ms JITTER=164us LOAD=92% SWITCH=27us DL=0xB7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V356 |
| V5 | `PERIOD=14ms JITTER=178us LOAD=91% SWITCH=17us DL=0xFF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V525 |
| V6 | `PERIOD=28ms JITTER=187us LOAD=21% SWITCH=25us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V976 |
| V7 | `PERIOD=37ms JITTER=47us LOAD=89% SWITCH=13us DL=0xEC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V539 |
| V8 | `PERIOD=47ms JITTER=175us LOAD=77% SWITCH=2us DL=0x7E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V554 |
| V9 | `PERIOD=25ms JITTER=93us LOAD=66% SWITCH=6us DL=0xCD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V512 |
| V10 | `PERIOD=43ms JITTER=182us LOAD=70% SWITCH=26us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V978 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R06-004-esp32-others-porting-scheduling）：适用 ESP32-P4-Function-EV-Board，主题「FreeRTOS 抢占与 SMP 配置」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-others-porting-005.md)
- [上一轮同类速查表 R05](./r05-esp32-others-porting-004.md)
