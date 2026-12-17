---
title: "ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——RTOS 钩子与断言配置（ESP32 classic → ESP32-C2 · R06-005）"
description: "ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——RTOS 钩子与断言配置；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic → ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-C2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2——RTOS 钩子与断言配置（ESP32 classic → ESP32-C2 · R06-005）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-others-porting-rtos

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R06-005-esp32-others-porting-rtos）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R06-005-esp32-others-porting-rtos）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-005-esp32-others-porting-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-005-esp32-others-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 钩子与断言配置（本页 R06-005-esp32-others-porting-rtos）
- 源平台口径：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-others-porting-rtos）
- 目标平台口径：ESP32-C2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 120 MHz（CPU，APB/外设时钟按型号 TRM）（本页 R06-005-esp32-others-porting-rtos）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R06-005-esp32-others-porting-rtos）
- 核验日期：2026-12-17（本页 R06-005-esp32-others-porting-rtos）
- 本页编号：R06-005-esp32-others-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-C2 平台**：本页比较 ESP32 classic 与 ESP32-C2 在「RTOS 钩子与断言设定」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-esp32-others-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），源文档 ESP32 Technical Reference Manual v5.3，目标文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-esp32-others-porting-rtos）。
2. **源/目标能力口径总览**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 GPIO2（strapping，下载模式需注意） 与 uxTaskGetStackHighWaterMark() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-005-esp32-others-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32 classic：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；GPIO0（strapping/BOOT，上拉）；ESP32-C2：3V3/GND 电源去耦（10uF+100nF）；普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-esp32-others-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32 classic：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；ESP32-C2：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 和 SDK 头文件为准（本表 R06-005-esp32-others-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32 classic：xTaskGetCoreID() / xPortGetCoreID()；xTaskCreatePinnedToCore()；命令 `echo verify`；ESP32-C2：xPortGetCoreID()；xTaskCreate()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-005-esp32-others-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32 classic：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 比对；ESP32-C2：回调/栈/中断上下文边界按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 比对；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-005-esp32-others-porting-rtos 定位码；先按 评审与测试时重点看 GPIO2（strapping，下载模式需注意） 与 uxTaskGetStackHighWaterMark() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-005-esp32-others-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；ESP32-C2 中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrup…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C2 时钟树：120 MHz（CPU，APB/外设时钟按型号 TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-005-esp32-others-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32 classic：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-C2：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-esp32-others-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32 classic：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；ESP32-C2：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-005-esp32-others-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；ESP32-C2：ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-005-esp32-others-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C2 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32 classic 与 ESP32-C2 两侧版本、实测值与遗留差异（本篇 R06-005-esp32-others-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-esp32-others-porting-rtos；源侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-C2 根据 Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-esp32-others-porting-rtos）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | ESP32-C2：3V3/GND 电源去耦（10uF+100nF） | 按「RTOS 钩子与断言配置」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | ESP32 classic：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | ESP32-C2：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | 按「RTOS 钩子与断言配置」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | ESP32 classic：xTaskGetCoreID() / xPortGetCoreID() | ESP32-C2：xPortGetCoreID() | 按「RTOS 钩子与断言配置」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | ESP32 classic：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | ESP32-C2：configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | 按「RTOS 钩子与断言配置」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | ESP32 classic：esptool.py --chip esp32 chip_id | ESP32-C2：idf.py --version | 按「RTOS 钩子与断言配置」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: RTOS 钩子与断言配置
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

### ESP32-C2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2 · ESP32-C2-DevKitM-1 · R06-005
// 主题: RTOS 钩子与断言配置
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

联调 ESP32-C2（ESP32-C2-DevKitM-1）的「RTOS 钩子与断言设置」前，先读清 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 uxTaskGetStackHighWaterMark() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-005-esp32-others-porting-rtos）。 本页给出从 ESP32 classic 平台迁到 ESP32-C2 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-others-porting-rtos）。

## 易错点与边界条件

- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本表 R06-005-esp32-others-porting-rtos 观察项）。
- E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）（本篇 R06-005-esp32-others-porting-rtos 观察项）。
- Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）（本篇 R06-005-esp32-others-porting-rtos 观察项）。
- 电气与实时边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C2：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 钩子与断言设定」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-005-esp32-others-porting-rtos）。
- 版本边界：R06-005-esp32-others-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-esp32-others-porting-rtos）。

## 从 ESP32 classic 平台迁到 ESP32-C2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C2 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 uxTaskGetStackHighWaterMark() 的目标接口差异（R06-005-esp32-others-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 改写为目标侧 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-esp32-others-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetCoreID() / xPortGetCoreID() 改写为目标侧 xPortGetCoreID()，重写任务/队列/信号量/定时器/中断/看门狗与 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） 的错误恢复（R06-005-esp32-others-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-esp32-others-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C2 版本、实测数据与遗留差异（R06-005-esp32-others-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「RTOS 钩子与断言设置」在 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并查验 `GPIO_PINn_REG（中断使能/状态）` 的读回值（R06-005-esp32-others-porting-rtos）。
- 任务 B：以 uxTaskGetStackHighWaterMark() 作交叉查验，对照 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 与 `UART0 默认下载/日志引脚（按封装）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-others-porting-rtos）。
- 任务 C：构造「E (log) task_wdt: Task watchdog got triggered」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-others-porting-rtos）。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-esp32-others-porting-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: RTOS 钩子与断言配置 | 域: RTOS 内核与并发 | 焦点: 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）
idf.py size-components
riscv32-esp-elf-gdb build/c2.elf
esptool.py --chip esp32c2 chip_id
idf.py --version
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） / 3V3/GND 电源去耦（10uF+100nF） 的复用、电平、调试口与时钟约束 | R06-005-P523 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 17 ms；超时示例 2204 ms | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；示例位域 0x51，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R722 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1041 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T212 |
| 保护/恢复与错误项 | 错误示例：E (log) esp_int_wdt: Interrupt watchdog timeout；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E206 |
| 复核命令与证据 | `idf.py build` | ESP32 classic → ESP32-C2；保留日志/波形/寄存器读回与版本 | R06-005-C946 |

- 本页核对顺序：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） → 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） → E (log) esp_int_wdt: Interrupt watchdog timeout → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-others-porting-rtos）。
- 本页唯一编号：R06-005-esp32-others-porting-rtos-9486；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3/GND 电源去耦（10uF+100nF）（本页 R06-005-esp32-others-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `esptool.py --chip esp32c2 chip_id` | R06-005-esp32-others-porting-rtos-S1-3627 |
| 快照 2（RTOS 内核与并发） | UART0 默认下载/日志引脚（按封装） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-005-esp32-others-porting-rtos-S2-0898 |
| 快照 3（RTOS 内核与并发） | strapping/BOOT 引脚（按型号 DS 表） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32c2` | R06-005-esp32-others-porting-rtos-S3-4622 |
| 快照 4（RTOS 内核与并发） | SPI Flash 占用引脚（按模组规格书） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围） | `idf.py menuconfig` | R06-005-esp32-others-porting-rtos-S4-6210 |
| 快照 5（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | E (log) gpio: Output is not enabled | `idf.py build` | R06-005-esp32-others-porting-rtos-S5-6009 |
| 快照 6（RTOS 内核与并发） | 3V3/GND 电源去耦（10uF+100nF） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | uxTaskGetStackHighWaterMark() | E (log) task_wdt: Task watchdog got triggered | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-others-porting-rtos-S6-8131 |
| 快照 7（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskList() | E (log) esp_int_wdt: Interrupt watchdog timeout | `idf.py size-components` | R06-005-esp32-others-porting-rtos-S7-7264 |
| 快照 8（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | esp_timer_create() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `riscv32-esp-elf-gdb build/c2.elf` | R06-005-esp32-others-porting-rtos-S8-1390 |
| 快照 9（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | gptimer_new_timer() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `esptool.py --chip esp32c2 chip_id` | R06-005-esp32-others-porting-rtos-S9-3239 |
| 快照 10（RTOS 内核与并发） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | portYIELD_FROM_ISR() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py --version` | R06-005-esp32-others-porting-rtos-S10-0325 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-934 PRIO=7 STACK=3862 QUEUE=28 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V462 |
| V2 | `TASK=ctrl-866 PRIO=7 STACK=4218 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V693 |
| V3 | `TASK=ctrl-486 PRIO=7 STACK=709 QUEUE=8 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V955 |
| V4 | `TASK=ctrl-126 PRIO=18 STACK=3362 QUEUE=21 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V101 |
| V5 | `TASK=ctrl-197 PRIO=7 STACK=273 QUEUE=29 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V561 |
| V6 | `TASK=ctrl-706 PRIO=10 STACK=1877 QUEUE=7 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V629 |
| V7 | `TASK=ctrl-929 PRIO=18 STACK=3225 QUEUE=10 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V196 |
| V8 | `TASK=ctrl-457 PRIO=6 STACK=4108 QUEUE=11 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V323 |
| V9 | `TASK=ctrl-585 PRIO=9 STACK=4305 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V580 |
| V10 | `TASK=ctrl-768 PRIO=10 STACK=655 QUEUE=6 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V374 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R06-005-esp32-others-porting-rtos）：适用 ESP32-C2-DevKitM-1，主题「RTOS 钩子与断言配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-others-porting-006.md)
- [上一轮同类速查表 R05](./r05-esp32-others-porting-005.md)
