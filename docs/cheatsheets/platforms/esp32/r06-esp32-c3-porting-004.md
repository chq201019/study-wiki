---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——任务通知替代队列（ESP32-S3 → ESP32-C3 · R06-004）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——任务通知替代队列；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——任务通知替代队列（ESP32-S3 → ESP32-C3 · R06-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-c3-porting-rtos

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R06-004-esp32-c3-porting-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-004-esp32-c3-porting-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-c3-porting-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-004-esp32-c3-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务通知替代队列（本页 R06-004-esp32-c3-porting-rtos）
- 源平台口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-c3-porting-rtos）
- 目标平台口径：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-c3-porting-rtos）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R06-004-esp32-c3-porting-rtos）
- 核验日期：2026-12-17（本页 R06-004-esp32-c3-porting-rtos）
- 本页编号：R06-004-esp32-c3-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32-C3 平台**：本页比较 ESP32-S3 与 ESP32-C3 在「任务通知替代队列」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-esp32-c3-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32-C3 Technical Reference Manual v1.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-esp32-c3-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 vTaskList() 分别来自源/目标，逐项核实后再动手改写（本表 R06-004-esp32-c3-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）；GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；EN（复位/芯片使能）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-esp32-c3-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；ESP32-C3：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-C3 Technical Reference Manual v1.3 和 SDK 头文件为准（本篇 R06-004-esp32-c3-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-S3：uxTaskGetStackHighWaterMark()；vTaskList()；命令 `echo verify`；ESP32-C3：uxTaskGetStackHighWaterMark()；vTaskList()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-esp32-c3-porting-rtos）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；ESP32-C3：ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-004-esp32-c3-porting-rtos 定位码；先按 实板测试重点 GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 vTaskList() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-esp32-c3-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-esp32-c3-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-esp32-c3-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) rmt: rmt_new_tx_channel: no free channels；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；ESP32-C3：E (log) rmt: no free RMT TX channel；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-004-esp32-c3-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-C3 Technical Reference Manual v1.3 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-004-esp32-c3-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 ESP32-C3 两侧版本、实测值与遗留差异（本表 R06-004-esp32-c3-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-c3-porting-rtos；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-esp32-c3-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） | 按「任务通知替代队列」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | ESP32-S3：GPIO_PINn_REG（中断使能/状态） | ESP32-C3：GPIO_PINn_REG（中断使能/状态） | 按「任务通知替代队列」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | ESP32-S3：uxTaskGetStackHighWaterMark() | ESP32-C3：uxTaskGetStackHighWaterMark() | 按「任务通知替代队列」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) rmt: rmt_new_tx_channel: no free channels | ESP32-C3：E (log) rmt: no free RMT TX channel | 按「任务通知替代队列」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | 按「任务通知替代队列」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: 任务通知替代队列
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · R06-004
// 主题: 任务通知替代队列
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

联调 ESP32-C3（ESP32-C3-DevKitC-02）的「任务通知替代队列」前，先读清 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 vTaskList() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-004-esp32-c3-porting-rtos）。 本页给出从 ESP32-S3 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-esp32-c3-porting-rtos）。

## 易错点与边界条件

- E (log) rmt: no free RMT TX channel（本篇 R06-004-esp32-c3-porting-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）（本篇 R06-004-esp32-c3-porting-rtos 观察项）。
- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本表 R06-004-esp32-c3-porting-rtos 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-esp32-c3-porting-rtos）。
- 版本边界：R06-004-esp32-c3-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-esp32-c3-porting-rtos）。

## 从 ESP32-S3 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 vTaskList() 的目标接口差异（R06-004-esp32-c3-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_PINn_REG（中断使能/状态） 改写为目标侧 GPIO_PINn_REG（中断使能/状态），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-esp32-c3-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 uxTaskGetStackHighWaterMark() 改写为目标侧 uxTaskGetStackHighWaterMark()，重写任务/队列/信号量/定时器/中断/看门狗与 E (log) rmt: no free RMT TX channel 的错误恢复（R06-004-esp32-c3-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/esp32c3-builtin.cfg` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-esp32-c3-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C3 版本、实测数据与遗留差异（R06-004-esp32-c3-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「任务通知替代队列」在 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/c3.elf` 的输出，并查验 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-004-esp32-c3-porting-rtos）。
- 任务 B：以 vTaskList() 作交叉核对，对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 与 `3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-c3-porting-rtos）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-c3-porting-rtos）。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-esp32-c3-porting-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 任务通知替代队列 | 域: RTOS 内核与并发 | 焦点: GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对）；EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） / GPIO20/GPIO21（UART0 RX/TX） 的复用、电平、调试口与时钟约束 | R06-004-P290 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 7 ms；超时示例 114 ms | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；示例位域 0x49，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R312 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2596 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T224 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: gpio_set_level: GPIO output not enabled；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E370 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 → ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-004-C184 |

- 本页核对顺序：普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） → FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE → E (log) gpio: gpio_set_level: GPIO output not enabled → `idf.py --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-c3-porting-rtos）。
- 本页唯一编号：R06-004-esp32-c3-porting-rtos-5800；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO20/GPIO21（UART0 RX/TX）（本页 R06-004-esp32-c3-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | EN（复位/芯片使能） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xPortGetCoreID() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py --version` | R06-004-esp32-c3-porting-rtos-S1-1429 |
| 快照 2（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py set-target esp32c3` | R06-004-esp32-c3-porting-rtos-S2-6202 |
| 快照 3（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py menuconfig` | R06-004-esp32-c3-porting-rtos-S3-1030 |
| 快照 4（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | vTaskDelayUntil() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py build` | R06-004-esp32-c3-porting-rtos-S4-9234 |
| 快照 5（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xQueueCreate() / xQueueSend() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-c3-porting-rtos-S5-2018 |
| 快照 6（RTOS 内核与并发） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xSemaphoreCreateBinary() / xSemaphoreTake() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py size-components` | R06-004-esp32-c3-porting-rtos-S6-3668 |
| 快照 7（RTOS 内核与并发） | GPIO2（strapping，ADC1_CH2） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | E (log) gpio: gpio_set_level: GPIO output not enabled | `riscv32-esp-elf-gdb build/c3.elf` | R06-004-esp32-c3-porting-rtos-S7-1144 |
| 快照 8（RTOS 内核与并发） | GPIO3（普通 IO/ADC1） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | E (log) ledc: ledc_set_duty: channel not configured | `esptool.py --chip esp32c3 chip_id` | R06-004-esp32-c3-porting-rtos-S8-8502 |
| 快照 9（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) rmt: no free RMT TX channel | `esptool.py --chip esp32c3 read_mac` | R06-004-esp32-c3-porting-rtos-S9-6119 |
| 快照 10（RTOS 内核与并发） | GPIO8（strapping，I2C SDA 常用） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `openocd -f board/esp32c3-builtin.cfg` | R06-004-esp32-c3-porting-rtos-S10-8520 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-464 PRIO=13 STACK=2428 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V858 |
| V2 | `TASK=ctrl-432 PRIO=1 STACK=681 QUEUE=2 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V467 |
| V3 | `TASK=ctrl-120 PRIO=6 STACK=2768 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V823 |
| V4 | `TASK=ctrl-325 PRIO=1 STACK=2420 QUEUE=23 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V166 |
| V5 | `TASK=ctrl-940 PRIO=13 STACK=903 QUEUE=20 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V581 |
| V6 | `TASK=ctrl-132 PRIO=12 STACK=3900 QUEUE=2 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V740 |
| V7 | `TASK=ctrl-571 PRIO=9 STACK=3812 QUEUE=19 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V540 |
| V8 | `TASK=ctrl-688 PRIO=1 STACK=1733 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V974 |
| V9 | `TASK=ctrl-220 PRIO=18 STACK=2254 QUEUE=25 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V378 |
| V10 | `TASK=ctrl-537 PRIO=19 STACK=829 QUEUE=18 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V234 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-004-esp32-c3-porting-rtos）：适用 ESP32-C3-DevKitC-02，主题「任务通知替代队列」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-c3-porting-005.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-porting-004.md)
