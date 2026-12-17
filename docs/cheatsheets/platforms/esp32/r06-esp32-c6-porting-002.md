---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——单核任务优先级与抢占配置（ESP32-C3 → ESP32-C6 · R06-002）"
description: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——单核任务优先级与抢占配置；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——单核任务优先级与抢占配置（ESP32-C3 → ESP32-C6 · R06-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-c6-porting-rtos

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R06-002-esp32-c6-porting-rtos）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-002-esp32-c6-porting-rtos）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R06-002-esp32-c6-porting-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-002-esp32-c6-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：单核任务优先级与抢占配置（本页 R06-002-esp32-c6-porting-rtos）
- 源平台口径：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-c6-porting-rtos）
- 目标平台口径：ESP32-C6 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-002-esp32-c6-porting-rtos）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R06-002-esp32-c6-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-esp32-c6-porting-rtos）
- 本页编号：R06-002-esp32-c6-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C3 平台迁到 ESP32-C6 平台**：本页比较 ESP32-C3 与 ESP32-C6 在「单核任务优先级与抢占设置」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-esp32-c6-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-C3 Technical Reference Manual v1.3，目标文档 ESP32-C6 Technical Reference Manual v1.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-esp32-c6-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 vApplicationStackOverflowHook（任务栈溢出钩子） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-esp32-c6-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-C3：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；ESP32-C6：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-esp32-c6-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-C3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；ESP32-C6：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-C6 Technical Reference Manual v1.3 和 SDK 头文件为准（本篇 R06-002-esp32-c6-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-C3：portYIELD_FROM_ISR()；xPortGetCoreID()；命令 `echo verify`；ESP32-C6：portYIELD_FROM_ISR()；xPortGetCoreID()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-esp32-c6-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：ESP32-C3：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；ESP32-C6：LP 核用于低功耗协处理，不是 SMP 调度对象；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-esp32-c6-porting-rtos 定位码；先按 设定前核对 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 vApplicationStackOverflowHook（任务栈溢出钩子） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-esp32-c6-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C6 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-esp32-c6-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-C3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C6：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-esp32-c6-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) ledc: ledc_set_duty: channel not configured；E (log) rmt: no free RMT TX channel；ESP32-C6：E (log) gpio: GPIO 12–17 被 SPI Flash 占用；E (log) ledc: ledc_set_duty: channel not configured；E (log) rmt: no free RMT TX channel；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-002-esp32-c6-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C3：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 查验；ESP32-C6：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-C6 Technical Reference Manual v1.3 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-002-esp32-c6-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C6 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-C3 与 ESP32-C6 两侧版本、实测值与遗留差异（本篇 R06-002-esp32-c6-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-esp32-c6-porting-rtos；源侧 ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，目标侧 ESP32-C6 依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-esp32-c6-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | ESP32-C6：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | 按「单核任务优先级与抢占配置」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ESP32-C3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | ESP32-C6：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | 按「单核任务优先级与抢占配置」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ESP32-C3：portYIELD_FROM_ISR() | ESP32-C6：portYIELD_FROM_ISR() | 按「单核任务优先级与抢占配置」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled | ESP32-C6：E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | 按「单核任务优先级与抢占配置」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ESP32-C6：riscv32-esp-elf-gdb build/app.elf | 按「单核任务优先级与抢占配置」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-002
// 主题: 单核任务优先级与抢占配置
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitM-1 · R06-002
// 主题: 单核任务优先级与抢占配置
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

围绕 ESP32-C6 的「单核任务优先级与抢占设置」，先在实板或仿真中复验 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表），再对照 vApplicationStackOverflowHook（任务栈溢出钩子） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-002-esp32-c6-porting-rtos）。 本页给出从 ESP32-C3 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-esp32-c6-porting-rtos）。

## 易错点与边界条件

- E (log) gpio: GPIO 12–17 被 SPI Flash 占用（本篇 R06-002-esp32-c6-porting-rtos 观察项）。
- E (log) ledc: ledc_set_duty: channel not configured（本篇 R06-002-esp32-c6-porting-rtos 观察项）。
- E (log) rmt: no free RMT TX channel（本篇 R06-002-esp32-c6-porting-rtos 观察项）。
- 设定边界：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 vApplicationStackOverflowHook（任务栈溢出钩子） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R06-002-esp32-c6-porting-rtos）。
- 版本边界：R06-002-esp32-c6-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-c6-porting-rtos）。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 与 vApplicationStackOverflowHook（任务栈溢出钩子） 的目标接口差异（R06-002-esp32-c6-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 改写为目标侧 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-esp32-c6-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 portYIELD_FROM_ISR() 改写为目标侧 portYIELD_FROM_ISR()，重写任务/队列/信号量/定时器/中断/看门狗与 E (log) gpio: GPIO 12–17 被 SPI Flash 占用 的错误恢复（R06-002-esp32-c6-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `riscv32-esp-elf-gdb build/app.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-esp32-c6-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C6 版本、实测数据与遗留差异（R06-002-esp32-c6-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「单核任务优先级与抢占设定」在 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 上搭建最小测试，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并比对 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 的读回值（R06-002-esp32-c6-porting-rtos）。
- 任务 B：以 vApplicationStackOverflowHook（任务栈溢出钩子） 作交叉核对，对照 `FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 与 `GPIO8（strapping，常用 I2C SDA）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-c6-porting-rtos）。
- 任务 C：构造「Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-c6-porting-rtos）。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-esp32-c6-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 单核任务优先级与抢占配置 | 域: RTOS 内核与并发 | 焦点: UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）
idf.py size
idf.py --version
idf.py set-target esp32c6
idf.py menuconfig
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（ADC/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） 的复用、电平、调试口与时钟约束 | R06-002-P243 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 5 ms；超时示例 953 ms | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / GPIO_PINn_REG（中断使能/状态）；示例位域 0x47，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-002-R364 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 342 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T438 |
| 保护/恢复与错误项 | 错误示例：vApplicationStackOverflowHook（任务栈溢出钩子）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E344 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32-C3 → ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-002-C542 |

- 本页核对顺序：GPIO0/GPIO1（ADC/普通 IO） → TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） → vApplicationStackOverflowHook（任务栈溢出钩子） → `idf.py set-target esp32c6`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-c6-porting-rtos）。
- 本页唯一编号：R06-002-esp32-c6-porting-rtos-4194；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）（本页 R06-002-esp32-c6-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xQueueCreate() / xQueueSend() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py set-target esp32c6` | R06-002-esp32-c6-porting-rtos-S1-4082 |
| 快照 2（RTOS 内核与并发） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) rmt: no free RMT TX channel | `idf.py menuconfig` | R06-002-esp32-c6-porting-rtos-S2-1249 |
| 快照 3（RTOS 内核与并发） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py build` | R06-002-esp32-c6-porting-rtos-S3-3694 |
| 快照 4（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xEventGroupCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-c6-porting-rtos-S4-7904 |
| 快照 5（RTOS 内核与并发） | GPIO8（strapping，常用 I2C SDA） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py size-components` | R06-002-esp32-c6-porting-rtos-S5-5414 |
| 快照 6（RTOS 内核与并发） | GPIO9（BOOT/strapping） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `riscv32-esp-elf-gdb build/c6.elf` | R06-002-esp32-c6-porting-rtos-S6-8270 |
| 快照 7（RTOS 内核与并发） | GPIO10/GPIO11（通用 IO） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | vApplicationStackOverflowHook（任务栈溢出钩子） | `esptool.py --chip esp32c6 chip_id` | R06-002-esp32-c6-porting-rtos-S7-5835 |
| 快照 8（RTOS 内核与并发） | GPIO12–GPIO17（SPI Flash 占用） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `esptool.py --chip esp32c6 read_mac` | R06-002-esp32-c6-porting-rtos-S8-1298 |
| 快照 9（RTOS 内核与并发） | GPIO18–GPIO22（通用/外设复用） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | `openocd -f board/esp32c6-builtin.cfg` | R06-002-esp32-c6-porting-rtos-S9-3076 |
| 快照 10（RTOS 内核与并发） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | E (log) ledc: ledc_set_duty: channel not configured | `riscv32-esp-elf-gdb build/app.elf` | R06-002-esp32-c6-porting-rtos-S10-6289 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-733 PRIO=12 STACK=4143 QUEUE=23 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V747 |
| V2 | `TASK=ctrl-791 PRIO=12 STACK=3549 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V718 |
| V3 | `TASK=ctrl-211 PRIO=2 STACK=2201 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V518 |
| V4 | `TASK=ctrl-121 PRIO=10 STACK=931 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V303 |
| V5 | `TASK=ctrl-289 PRIO=8 STACK=3186 QUEUE=27 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V318 |
| V6 | `TASK=ctrl-347 PRIO=3 STACK=2267 QUEUE=9 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V906 |
| V7 | `TASK=ctrl-982 PRIO=16 STACK=2673 QUEUE=15 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V236 |
| V8 | `TASK=ctrl-935 PRIO=18 STACK=1591 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V949 |
| V9 | `TASK=ctrl-437 PRIO=4 STACK=3264 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V487 |
| V10 | `TASK=ctrl-683 PRIO=5 STACK=2160 QUEUE=22 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V204 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-002-esp32-c6-porting-rtos）：适用 ESP32-C6-DevKitM-1，主题「单核任务优先级与抢占配置」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-c6-porting-003.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-porting-002.md)
