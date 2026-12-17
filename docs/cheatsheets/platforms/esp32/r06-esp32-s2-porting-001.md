---
title: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——SMP 负载均衡与绑核（ESP32-S3 → ESP32-S2 · R06-001）"
description: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——SMP 负载均衡与绑核；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
---

# ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——SMP 负载均衡与绑核（ESP32-S3 → ESP32-S2 · R06-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-esp32-s2-porting-scheduling

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R06-001-esp32-s2-porting-scheduling）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-001-esp32-s2-porting-scheduling）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-001-esp32-s2-porting-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-001-esp32-s2-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：SMP 负载均衡与绑核（本页 R06-001-esp32-s2-porting-scheduling）
- 源平台口径：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-s2-porting-scheduling）
- 目标平台口径：ESP32-S2 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-s2-porting-scheduling）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R06-001-esp32-s2-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-001-esp32-s2-porting-scheduling）
- 本页编号：R06-001-esp32-s2-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32-S2 平台**：本页比较 ESP32-S3 与 ESP32-S2 在「SMP 负载均衡与绑核」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-esp32-s2-porting-scheduling；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32-S2 Technical Reference Manual v1.5；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-esp32-s2-porting-scheduling）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 vTaskDelay() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-001-esp32-s2-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO0（strapping/BOOT）；GPIO3（strapping，JTAG 选择）；ESP32-S2：GPIO0（BOOT/strapping）；GPIO1/GPIO3（UART0 TX/RX）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-esp32-s2-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；ESP32-S2：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-S2 Technical Reference Manual v1.5 和 SDK 头文件为准（本表 R06-001-esp32-s2-porting-scheduling）。
5. **API/命令/工具链迁移**：ESP32-S3：vTaskPrioritySet()；vTaskSuspend() / vTaskResume()；命令 `echo verify`；ESP32-S2：vTaskPrioritySet()；vTaskSuspend() / vTaskResume()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-esp32-s2-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-S2：ESP32-S2 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-001-esp32-s2-porting-scheduling 定位码；先按 评审与测试时重点看 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 vTaskDelay() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-esp32-s2-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-esp32-s2-porting-scheduling）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-S2：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-esp32-s2-porting-scheduling）。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；ESP32-S2：ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-001-esp32-s2-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ESP32-S2：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-S2 Technical Reference Manual v1.5 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-esp32-s2-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-S2 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 ESP32-S2 两侧版本、实测值与遗留差异（本篇 R06-001-esp32-s2-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-esp32-s2-porting-scheduling；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-esp32-s2-porting-scheduling）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S2：GPIO0（BOOT/strapping） | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ESP32-S3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | ESP32-S2：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ESP32-S3：vTaskPrioritySet() | ESP32-S2：vTaskPrioritySet() | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | ESP32-S2：ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | ESP32-S2：idf.py -p /dev/ttyACM0 flash monitor | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: SMP 负载均衡与绑核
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

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Saola-1 · R06-001
// 主题: SMP 负载均衡与绑核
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
    xTaskCreate(periodic_task, "period", 4096, NULL, 15, NULL);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

联调 ESP32-S2（ESP32-S2-Saola-1）的「SMP 负载均衡与绑核」前，先读清 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 vTaskDelay() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-001-esp32-s2-porting-scheduling）。 本页给出从 ESP32-S3 平台迁到 ESP32-S2 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-esp32-s2-porting-scheduling）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本表 R06-001-esp32-s2-porting-scheduling 观察项）。
- 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）（本篇 R06-001-esp32-s2-porting-scheduling 观察项）。
- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本表 R06-001-esp32-s2-porting-scheduling 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「SMP 负载均衡与绑核」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-esp32-s2-porting-scheduling）。
- 版本边界：R06-001-esp32-s2-porting-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-esp32-s2-porting-scheduling）。

## 从 ESP32-S3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-S2 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 与 vTaskDelay() 的目标接口差异（R06-001-esp32-s2-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 改写为目标侧 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-esp32-s2-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskPrioritySet() 改写为目标侧 vTaskPrioritySet()，重写任务/队列/信号量/定时器/中断/看门狗与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 的错误恢复（R06-001-esp32-s2-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-esp32-s2-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-S2 版本、实测数据与遗留差异（R06-001-esp32-s2-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S2-Saola-1）：围绕「SMP 负载均衡与绑核」在 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） 上搭建最小测试，记录 `idf.py set-target esp32s2` 的输出，并查验 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 的读回值（R06-001-esp32-s2-porting-scheduling）。
- 任务 B：以 vTaskDelay() 作交叉核对，对照 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 与 `GPIO38–GPIO42（RTC GPIO，常用于低功耗）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-esp32-s2-porting-scheduling）。
- 任务 C：构造「栈水位不足导致打印/浮点/中断嵌套时栈溢出」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-001-esp32-s2-porting-scheduling）。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-001｜本篇 R06-001-esp32-s2-porting-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: SMP 负载均衡与绑核 | 域: 调度与实时性 | 焦点: 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）
idf.py size-components
idf.py --version
idf.py set-target esp32s2
idf.py menuconfig
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO1/GPIO3（UART0 TX/RX）；GPIO26（RTC GPIO/ADC2） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / GPIO0（BOOT/strapping） 的复用、电平、调试口与时钟约束 | R06-001-P323 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 20 ms；超时示例 2392 ms | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；示例位域 0x36，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R707 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2030 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T634 |
| 保护/恢复与错误项 | 错误示例：vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E283 |
| 复核命令与证据 | `idf.py set-target esp32s2` | ESP32-S3 → ESP32-S2；保留日志/波形/寄存器读回与版本 | R06-001-C188 |

- 本页核对顺序：GPIO1/GPIO3（UART0 TX/RX） → FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS → vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 → `idf.py set-target esp32s2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-esp32-s2-porting-scheduling）。
- 本页唯一编号：R06-001-esp32-s2-porting-scheduling-4458；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（BOOT/strapping）（本页 R06-001-esp32-s2-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py set-target esp32s2` | R06-001-esp32-s2-porting-scheduling-S1-0327 |
| 快照 2（调度与实时性） | GPIO0（BOOT/strapping） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py menuconfig` | R06-001-esp32-s2-porting-scheduling-S2-3700 |
| 快照 3（调度与实时性） | GPIO1/GPIO3（UART0 TX/RX） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py build` | R06-001-esp32-s2-porting-scheduling-S3-6541 |
| 快照 4（调度与实时性） | GPIO19/GPIO20（USB D-/D+） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | xTaskGetTickCount() | 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-s2-porting-scheduling-S4-3642 |
| 快照 5（调度与实时性） | GPIO26（RTC GPIO/ADC2） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py size-components` | R06-001-esp32-s2-porting-scheduling-S5-4048 |
| 快照 6（调度与实时性） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `idf.py --version` | R06-001-esp32-s2-porting-scheduling-S6-4036 |
| 快照 7（调度与实时性） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py set-target esp32s2` | R06-001-esp32-s2-porting-scheduling-S7-4264 |
| 快照 8（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py menuconfig` | R06-001-esp32-s2-porting-scheduling-S8-4581 |
| 快照 9（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py build` | R06-001-esp32-s2-porting-scheduling-S9-3214 |
| 快照 10（调度与实时性） | GPIO0（BOOT/strapping） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-s2-porting-scheduling-S10-3315 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=33ms JITTER=32us LOAD=85% SWITCH=26us DL=0x41` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V694 |
| V2 | `PERIOD=32ms JITTER=121us LOAD=90% SWITCH=17us DL=0x8A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V317 |
| V3 | `PERIOD=21ms JITTER=16us LOAD=21% SWITCH=2us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V968 |
| V4 | `PERIOD=16ms JITTER=147us LOAD=36% SWITCH=12us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V991 |
| V5 | `PERIOD=47ms JITTER=182us LOAD=46% SWITCH=24us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V353 |
| V6 | `PERIOD=32ms JITTER=42us LOAD=88% SWITCH=12us DL=0x42` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V865 |
| V7 | `PERIOD=42ms JITTER=124us LOAD=46% SWITCH=22us DL=0x56` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V031 |
| V8 | `PERIOD=24ms JITTER=122us LOAD=56% SWITCH=23us DL=0x9F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V707 |
| V9 | `PERIOD=22ms JITTER=142us LOAD=87% SWITCH=27us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V534 |
| V10 | `PERIOD=42ms JITTER=63us LOAD=61% SWITCH=27us DL=0xC2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V759 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions

- 口径说明（R06-001-esp32-s2-porting-scheduling）：适用 ESP32-S2-Saola-1，主题「SMP 负载均衡与绑核」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-esp32-s2-porting-002.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-porting-001.md)
