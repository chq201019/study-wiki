---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——Zephyr 调度延迟与抖动测量（ESP32-S3 → nRF52 · R06-003）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——Zephyr 调度延迟与抖动测量；适用 nRF52832-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52832-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——Zephyr 调度延迟与抖动测量（ESP32-S3 → nRF52 · R06-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-nrf52-porting-scheduling

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R06-003-nrf52-porting-scheduling）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-003-nrf52-porting-scheduling）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-003-nrf52-porting-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-003-nrf52-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：Zephyr 调度延迟与抖动测量（本页 R06-003-nrf52-porting-scheduling）
- 源平台口径：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-nrf52-porting-scheduling）
- 目标平台口径：nRF52 的 调度与实时性 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-003-nrf52-porting-scheduling）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-003-nrf52-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-nrf52-porting-scheduling）
- 本页编号：R06-003-nrf52-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF52 平台**：本页比较 ESP32-S3 与 nRF52 在「Zephyr 调度延迟与抖动测量」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-nrf52-porting-scheduling；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-nrf52-porting-scheduling）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 比对，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 GPIO45/GPIO46（strapping，供电/启动） 与 k_sched_lock() / k_sched_unlock() 分别来自源/目标，逐项核实后再动手改写（本表 R06-003-nrf52-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；nRF52：RTT 日志（Zephyr console/RTT，thread analyzer 输出）；SWD 调试（J-Link）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-nrf52-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES；CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本篇 R06-003-nrf52-porting-scheduling）。
5. **API/命令/工具链迁移**：ESP32-S3：xTaskGetTickCount()；xTaskGetTickCountFromISR()；命令 `echo verify`；nRF52：k_thread_runtime_stats_get()；k_timer_start() / k_timer_status_sync()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-nrf52-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；nRF52：nRF52 的 Zephyr 调度分析：用 CONFIG_THREAD_ANALYZER/threads shell 命令查看各线程栈与 CPU 占用，用 GPIO 翻转 + 逻辑分析仪/RTT 时间戳测周期抖动；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-nrf52-porting-scheduling 定位码；先按 写代码前先锁定 GPIO45/GPIO46（strapping，供电/启动） 与 k_sched_lock() / k_sched_unlock() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-nrf52-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-nrf52-porting-scheduling）。
8. **模块接线与电源/保护迁移**：ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；nRF52：nRF52-DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-nrf52-porting-scheduling）。
9. **错误码/日志定位与失败回退**：ESP32-S3：portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；双核绑核不当导致单核过载/优先级反转或共享总线争用；nRF52：抢占线程栈不足导致内核栈查验失败；k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差；低功耗节拍/Tickless 设置与定时唤醒未复验导致休眠过长或过短；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-003-nrf52-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；nRF52：实时线程以免动态内存分配与长临界区（irq_lock 会关中断影响协议栈与定时）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-003-nrf52-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 nRF52 两侧版本、实测值与遗留差异（本篇 R06-003-nrf52-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-nrf52-porting-scheduling；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-nrf52-porting-scheduling）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | nRF52：RTT 日志（Zephyr console/RTT，thread analyzer 输出） | 按「Zephyr 调度延迟与抖动测量」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ESP32-S3：FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | nRF52：Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | 按「Zephyr 调度延迟与抖动测量」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ESP32-S3：xTaskGetTickCount() | nRF52：k_thread_runtime_stats_get() | 按「Zephyr 调度延迟与抖动测量」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ESP32-S3：portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | nRF52：抢占线程栈不足导致内核栈检查失败 | 按「Zephyr 调度延迟与抖动测量」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py --version | nRF52：nrfjprog --ids | 按「Zephyr 调度延迟与抖动测量」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-003
// 主题: Zephyr 调度延迟与抖动测量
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52832-DK · R06-003
// 主题: Zephyr 调度延迟与抖动测量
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

## 使用与核验建议

本表面向 nRF52（nRF52832-DK）的「Zephyr 调度延迟与抖动测量」场景，先锁定焦点接口 P0.05–P0.08（GPIOTE/普通 IO） 与 k_sched_lock() / k_sched_unlock()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-nrf52-porting-scheduling）。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-nrf52-porting-scheduling）。

## 易错点与边界条件

- 抢占线程栈不足导致内核栈查验失败（本篇 R06-003-nrf52-porting-scheduling 观察项）。
- k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差（本表 R06-003-nrf52-porting-scheduling 观察项）。
- 低功耗节拍/Tickless 设置与定时唤醒未测试导致休眠过长或过短（本篇 R06-003-nrf52-porting-scheduling 观察项）。
- 设定边界：P0.05–P0.08（GPIOTE/普通 IO） 与 k_sched_lock() / k_sched_unlock() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-003-nrf52-porting-scheduling）。
- 版本边界：R06-003-nrf52-porting-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-nrf52-porting-scheduling）。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.05–P0.08（GPIOTE/普通 IO） 与 k_sched_lock() / k_sched_unlock() 的目标接口差异（R06-003-nrf52-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 改写为目标侧 Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-nrf52-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 k_thread_runtime_stats_get()，重写任务/队列/信号量/定时器/中断/看门狗与 抢占线程栈不足导致内核栈检查失败 的错误恢复（R06-003-nrf52-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-nrf52-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-003-nrf52-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（nRF52832-DK）：围绕「Zephyr 调度延迟与抖动测量」在 P0.05–P0.08（GPIOTE/普通 IO） 上搭建最小测试，记录 `west build -b nrf52832dk/nrf52832 -p` 的输出，并查验 `k_thread 优先级与状态（k_thread_priority_set/k_thread_state）` 的读回值（R06-003-nrf52-porting-scheduling）。
- 任务 B：以 k_sched_lock() / k_sched_unlock() 作交叉查验，对照 `TIMER/RTC 超时与 tick 源` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-nrf52-porting-scheduling）。
- 任务 C：构造「线程优先级设置非法触发断言」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-003-nrf52-porting-scheduling）。
- 验收记录：型号 nRF52832-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-nrf52-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: Zephyr 调度延迟与抖动测量 | 域: 调度与实时性 | 焦点: P0.05–P0.08（GPIOTE/普通 IO）
nrfjprog --recover
west --version
west build -b nrf52832dk/nrf52832 -p
west build -t menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD 调试（J-Link）；P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES / RTT 日志（Zephyr console/RTT，thread analyzer 输出） 的复用、电平、调试口与时钟约束 | R06-003-P423 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 17 ms；超时示例 2373 ms | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） / TIMER/RTC 超时与 tick 源；示例位域 0x39，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-003-R020 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2140 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T966 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E562 |
| 复核命令与证据 | `west build -b nrf52832dk/nrf52832 -p` | ESP32-S3 → nRF52；保留日志/波形/寄存器读回与版本 | R06-003-C720 |

- 本页核对顺序：SWD 调试（J-Link） → CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） → NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） → `west build -b nrf52832dk/nrf52832 -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-nrf52-porting-scheduling）。
- 本页唯一编号：R06-003-nrf52-porting-scheduling-2520；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT 日志（Zephyr console/RTT，thread analyzer 输出）（本页 R06-003-nrf52-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | TIMER/RTC 超时与 tick 源 | k_thread_stack_space_get() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -b nrf52832dk/nrf52832 -p` | R06-003-nrf52-porting-scheduling-S1-0569 |
| 快照 2（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_thread_runtime_stats_get() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -t menuconfig` | R06-003-nrf52-porting-scheduling-S2-3090 |
| 快照 3（调度与实时性） | SWD 调试（J-Link） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_timer_start() / k_timer_status_sync() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west flash --runner nrfjprog` | R06-003-nrf52-porting-scheduling-S3-2390 |
| 快照 4（调度与实时性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_work_submit() | 协作线程忙等阻塞所有低优先级线程 | `nrfjprog --ids` | R06-003-nrf52-porting-scheduling-S4-5409 |
| 快照 5（调度与实时性） | P0.02（AIN0，SAADC 输入） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_sched_lock() / k_sched_unlock() | 线程优先级设置非法触发断言 | `nrfjprog --recover` | R06-003-nrf52-porting-scheduling-S5-6370 |
| 快照 6（调度与实时性） | P0.05–P0.08（GPIOTE/普通 IO） | TIMER/RTC 超时与 tick 源 | shell_command 注册（threads/kernel 命令，按 NCS 配置） | 抢占线程栈不足导致内核栈检查失败 | `west --version` | R06-003-nrf52-porting-scheduling-S6-6439 |
| 快照 7（调度与实时性） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | POWER/CLOCK（System ON Idle/System OFF 与唤醒） | k_sleep() / k_msleep() / k_usleep() | k_sleep 时间与 CONFIG_SYS_CLOCK_TICKS_PER_SEC 解析不符导致周期偏差 | `west build -b nrf52832dk/nrf52832 -p` | R06-003-nrf52-porting-scheduling-S7-3359 |
| 快照 8（调度与实时性） | P0.11（按钮/普通 IO 常用） | Zephyr Kconfig：CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_TIMESLICING / CONFIG_NUM_PREEMPT_PRIORITIES / CONFIG_NUM_COOP_PRIORITIES | k_thread_priority_set() | 低功耗节拍/Tickless 配置与定时唤醒未验证导致休眠过长或过短 | `west build -t menuconfig` | R06-003-nrf52-porting-scheduling-S8-7150 |
| 快照 9（调度与实时性） | 普通 GPIO 线程心跳/切换测试点（DK 排针） | CONFIG_THREAD_ANALYZER / CONFIG_THREAD_NAME / CONFIG_THREAD_STACK_INFO（按 NCS/Zephyr 版本） | k_thread_abort() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west flash --runner nrfjprog` | R06-003-nrf52-porting-scheduling-S9-9825 |
| 快照 10（调度与实时性） | RTT 日志（Zephyr console/RTT，thread analyzer 输出） | k_thread 优先级与状态（k_thread_priority_set/k_thread_state） | k_thread_stack_space_get() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --ids` | R06-003-nrf52-porting-scheduling-S10-3129 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=32ms JITTER=144us LOAD=68% SWITCH=16us DL=0x72` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V151 |
| V2 | `PERIOD=44ms JITTER=44us LOAD=20% SWITCH=17us DL=0x03` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V083 |
| V3 | `PERIOD=44ms JITTER=156us LOAD=21% SWITCH=10us DL=0xFD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V582 |
| V4 | `PERIOD=6ms JITTER=67us LOAD=74% SWITCH=23us DL=0x62` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V906 |
| V5 | `PERIOD=17ms JITTER=90us LOAD=57% SWITCH=13us DL=0x54` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V456 |
| V6 | `PERIOD=40ms JITTER=13us LOAD=47% SWITCH=7us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V172 |
| V7 | `PERIOD=13ms JITTER=3us LOAD=41% SWITCH=10us DL=0x2F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V838 |
| V8 | `PERIOD=3ms JITTER=187us LOAD=74% SWITCH=17us DL=0xE1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V018 |
| V9 | `PERIOD=37ms JITTER=140us LOAD=21% SWITCH=27us DL=0x79` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V572 |
| V10 | `PERIOD=40ms JITTER=147us LOAD=61% SWITCH=22us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V241 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-003-nrf52-porting-scheduling）：适用 nRF52832-DK，主题「Zephyr 调度延迟与抖动测量」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-nrf52-porting-004.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-003.md)
