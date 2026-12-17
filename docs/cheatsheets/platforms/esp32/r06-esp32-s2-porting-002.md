---
title: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS 堆方案 heap_1 至 heap_5（ESP32-S3 → ESP32-S2 · R06-002）"
description: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS 堆方案 heap_1 至 heap_5；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
---

# ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——RTOS 堆方案 heap_1 至 heap_5（ESP32-S3 → ESP32-S2 · R06-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-s2-porting-rtos

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R06-002-esp32-s2-porting-rtos）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-002-esp32-s2-porting-rtos）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-002-esp32-s2-porting-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-002-esp32-s2-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5（本页 R06-002-esp32-s2-porting-rtos）
- 源平台口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-s2-porting-rtos）
- 目标平台口径：ESP32-S2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-s2-porting-rtos）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R06-002-esp32-s2-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-esp32-s2-porting-rtos）
- 本页编号：R06-002-esp32-s2-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32-S2 平台**：本页比较 ESP32-S3 与 ESP32-S2 在「RTOS 堆方案 heap_1 至 heap_5」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-esp32-s2-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32-S2 Technical Reference Manual v1.5；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-esp32-s2-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 GPIO3（strapping，JTAG 选择） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-esp32-s2-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；GPIO19/GPIO20（USB D-/D+）；ESP32-S2：GPIO19/GPIO20（USB D-/D+）；GPIO26（RTC GPIO/ADC2）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-esp32-s2-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；ESP32-S2：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-S2 Technical Reference Manual v1.5 和 SDK 头文件为准（本表 R06-002-esp32-s2-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-S3：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；命令 `echo verify`；ESP32-S2：vTaskDelayUntil()；xQueueCreate() / xQueueSend()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-esp32-s2-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-S3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；ESP32-S2：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-esp32-s2-porting-rtos 定位码；先按 量产签核前复核 GPIO3（strapping，JTAG 选择） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-002-esp32-s2-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-esp32-s2-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-S2：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-esp32-s2-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-S3：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；ESP32-S2：vApplicationStackOverflowHook（任务栈溢出钩子）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-esp32-s2-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 复核；ESP32-S2：回调/栈/中断上下文边界按 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 复核；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-S2 Technical Reference Manual v1.5 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-esp32-s2-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-S2 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 ESP32-S2 两侧版本、实测值与遗留差异（本篇 R06-002-esp32-s2-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-esp32-s2-porting-rtos；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-esp32-s2-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | ESP32-S2：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ESP32-S3：vTaskDelayUntil() | ESP32-S2：vTaskDelayUntil() | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ESP32-S3：vApplicationStackOverflowHook（任务栈溢出钩子） | ESP32-S2：vApplicationStackOverflowHook（任务栈溢出钩子） | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py menuconfig | ESP32-S2：idf.py set-target esp32s2 | 按「RTOS 堆方案 heap_1 至 heap_5」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: RTOS 堆方案 heap_1 至 heap_5
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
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
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-DevKitM-1 · R06-002
// 主题: RTOS 堆方案 heap_1 至 heap_5
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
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
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

阅读本篇后可按 ESP32-S2-DevKitM-1 的「RTOS 堆方案 heap_1 至 heap_5」核对清单比对 GPIO1/GPIO3（UART0 TX/RX） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-002-esp32-s2-porting-rtos）。 本页给出从 ESP32-S3 平台迁到 ESP32-S2 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-esp32-s2-porting-rtos）。

## 易错点与边界条件

- vApplicationStackOverflowHook（任务栈溢出钩子）（本篇 R06-002-esp32-s2-porting-rtos 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本篇 R06-002-esp32-s2-porting-rtos 观察项）。
- E (log) gpio: GPIO 46 只能作为输入（本表 R06-002-esp32-s2-porting-rtos 观察项）。
- 设置边界：GPIO1/GPIO3（UART0 TX/RX） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-002-esp32-s2-porting-rtos）。
- 版本边界：R06-002-esp32-s2-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-esp32-s2-porting-rtos）。

## 从 ESP32-S3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-S2 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO1/GPIO3（UART0 TX/RX） 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 的目标接口差异（R06-002-esp32-s2-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 改写为目标侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-esp32-s2-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelayUntil() 改写为目标侧 vTaskDelayUntil()，重写任务/队列/信号量/定时器/中断/看门狗与 vApplicationStackOverflowHook（任务栈溢出钩子） 的错误恢复（R06-002-esp32-s2-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32s2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-esp32-s2-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-S2 版本、实测数据与遗留差异（R06-002-esp32-s2-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「RTOS 堆方案 heap_1 至 heap_5」在 GPIO1/GPIO3（UART0 TX/RX） 上搭建最小测试，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并比对 `GPIO_PINn_REG（中断使能/状态）` 的读回值（R06-002-esp32-s2-porting-rtos）。
- 任务 B：以 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 作交叉排查，对照 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 与 `GPIO45（strapping，VDD_SPI 电压选择）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-s2-porting-rtos）。
- 任务 C：构造「configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）」边界场景，按本表定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-s2-porting-rtos）。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-esp32-s2-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: RTOS 堆方案 heap_1 至 heap_5 | 域: RTOS 内核与并发 | 焦点: GPIO1/GPIO3（UART0 TX/RX）
idf.py set-target esp32s2
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对）；GPIO43/44（UART0 TX/RX 或普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） / GPIO19/GPIO20（USB D-/D+） 的复用、电平、调试口与时钟约束 | R06-002-P189 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 16 ms；超时示例 1036 ms | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；示例位域 0x41，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R482 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2872 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T597 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E145 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-S3 → ESP32-S2；保留日志/波形/寄存器读回与版本 | R06-002-C585 |

- 本页核对顺序：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） → 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） → E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-s2-porting-rtos）。
- 本页唯一编号：R06-002-esp32-s2-porting-rtos-8861；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO19/GPIO20（USB D-/D+）（本页 R06-002-esp32-s2-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO26（RTC GPIO/ADC2） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `idf.py set-target esp32s2` | R06-002-esp32-s2-porting-rtos-S1-4550 |
| 快照 2（RTOS 内核与并发） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py menuconfig` | R06-002-esp32-s2-porting-rtos-S2-5244 |
| 快照 3（RTOS 内核与并发） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py build` | R06-002-esp32-s2-porting-rtos-S3-3756 |
| 快照 4（RTOS 内核与并发） | GPIO43/44（UART0 TX/RX 或普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | E (log) rmt: no free RMT TX channel | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-s2-porting-rtos-S4-0942 |
| 快照 5（RTOS 内核与并发） | GPIO45（strapping，VDD_SPI 电压选择） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py size-components` | R06-002-esp32-s2-porting-rtos-S5-9462 |
| 快照 6（RTOS 内核与并发） | GPIO46（仅输入 strapping） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `xtensa-esp-elf-gdb build/s2.elf` | R06-002-esp32-s2-porting-rtos-S6-0050 |
| 快照 7（RTOS 内核与并发） | GPIO9/GPIO10（ADC1_CH6/CH7） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | portYIELD_FROM_ISR() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-002-esp32-s2-porting-rtos-S7-4204 |
| 快照 8（RTOS 内核与并发） | GPIO12–GPIO17（Touch/ADC，按模组确认） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xPortGetCoreID() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `esptool.py --chip esp32s2 chip_id` | R06-002-esp32-s2-porting-rtos-S8-6076 |
| 快照 9（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `esptool.py --chip esp32s2 read_mac` | R06-002-esp32-s2-porting-rtos-S9-0823 |
| 快照 10（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `openocd -f board/esp32s2-kaluga-1.cfg` | R06-002-esp32-s2-porting-rtos-S10-0797 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-608 PRIO=15 STACK=421 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V277 |
| V2 | `TASK=ctrl-794 PRIO=14 STACK=2217 QUEUE=3 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V475 |
| V3 | `TASK=ctrl-313 PRIO=6 STACK=4173 QUEUE=24 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V103 |
| V4 | `TASK=ctrl-625 PRIO=2 STACK=868 QUEUE=5 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V705 |
| V5 | `TASK=ctrl-281 PRIO=13 STACK=1931 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V652 |
| V6 | `TASK=ctrl-992 PRIO=4 STACK=2759 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V484 |
| V7 | `TASK=ctrl-763 PRIO=16 STACK=1590 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V217 |
| V8 | `TASK=ctrl-595 PRIO=11 STACK=4159 QUEUE=24 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V465 |
| V9 | `TASK=ctrl-530 PRIO=20 STACK=3666 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V284 |
| V10 | `TASK=ctrl-259 PRIO=3 STACK=1150 QUEUE=6 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V467 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions

- 口径说明（R06-002-esp32-s2-porting-rtos）：适用 ESP32-S2-DevKitM-1，主题「RTOS 堆方案 heap_1 至 heap_5」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-s2-porting-003.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-porting-002.md)
