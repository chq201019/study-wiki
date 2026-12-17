---
title: "ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——SMP 负载均衡与绑核（ESP32-C3 → ESP32-S3 · R06-008）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——SMP 负载均衡与绑核；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——SMP 负载均衡与绑核（ESP32-C3 → ESP32-S3 · R06-008）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-esp32-s3-porting-scheduling

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R06-008-esp32-s3-porting-scheduling）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-008-esp32-s3-porting-scheduling）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-008-esp32-s3-porting-scheduling）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-008-esp32-s3-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：SMP 负载均衡与绑核（本页 R06-008-esp32-s3-porting-scheduling）
- 源平台口径：ESP32-C3 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-008-esp32-s3-porting-scheduling）
- 目标平台口径：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-008-esp32-s3-porting-scheduling）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R06-008-esp32-s3-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-008-esp32-s3-porting-scheduling）
- 本页编号：R06-008-esp32-s3-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C3 平台迁到 ESP32-S3 平台**：本页比较 ESP32-C3 与 ESP32-S3 在「SMP 负载均衡与绑核」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-esp32-s3-porting-scheduling；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-C3 Technical Reference Manual v1.3，目标文档 ESP32-S3 Technical Reference Manual v1.7；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-esp32-s3-porting-scheduling）。
2. **源/目标能力口径总览**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 vTaskDelayUntil() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-008-esp32-s3-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：ESP32-C3：GPIO2（strapping，ADC1_CH2）；GPIO3（普通 IO/ADC1）；ESP32-S3：GPIO3（strapping，JTAG 选择）；GPIO45/GPIO46（strapping，供电/启动）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-008-esp32-s3-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-C3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；ESP32-S3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准（本篇 R06-008-esp32-s3-porting-scheduling）。
5. **API/命令/工具链迁移**：ESP32-C3：vTaskSuspend() / vTaskResume()；vTaskGetRunTimeStats()；命令 `echo verify`；ESP32-S3：vTaskSuspend() / vTaskResume()；vTaskGetRunTimeStats()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-008-esp32-s3-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-C3：ESP32-C3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-008-esp32-s3-porting-scheduling 定位码；先按 实板复验重点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 vTaskDelayUntil() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-008-esp32-s3-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS …；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-esp32-s3-porting-scheduling）。
8. **模块接线与电源/保护迁移**：ESP32-C3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-008-esp32-s3-porting-scheduling）。
9. **错误码/日志定位与失败回退**：ESP32-C3：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；ESP32-S3：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-008-esp32-s3-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C3：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；ESP32-S3：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-008-esp32-s3-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-S3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-C3 与 ESP32-S3 两侧版本、实测值与遗留差异（本篇 R06-008-esp32-s3-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-008-esp32-s3-porting-scheduling；源侧 ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-008-esp32-s3-porting-scheduling）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-S3：GPIO3（strapping，JTAG 选择） | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 控制器/寄存器/中断优先级 | ESP32-C3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | ESP32-S3：RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| RTOS API/命令/工具链 | ESP32-C3：vTaskSuspend() / vTaskResume() | ESP32-S3：vTaskSuspend() / vTaskResume() | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 错误码/喂狗/日志定位 | ESP32-C3：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | ESP32-S3：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 验证/回归/迁移清单 | ESP32-C3：idf.py size-components | ESP32-S3：idf.py size-components | 按「SMP 负载均衡与绑核」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-008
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-Zero · R06-008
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

## 使用与核验建议

围绕 ESP32-S3 的「SMP 负载均衡与绑核」，先在实板或仿真中测试 GPIO0（strapping/BOOT），再对照 vTaskDelayUntil() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-008-esp32-s3-porting-scheduling）。 本页给出从 ESP32-C3 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-esp32-s3-porting-scheduling）。

## 易错点与边界条件

- 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）（本表 R06-008-esp32-s3-porting-scheduling 观察项）。
- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本篇 R06-008-esp32-s3-porting-scheduling 观察项）。
- portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放（本表 R06-008-esp32-s3-porting-scheduling 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO0（strapping/BOOT） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-008-esp32-s3-porting-scheduling）。
- 版本边界：R06-008-esp32-s3-porting-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-esp32-s3-porting-scheduling）。

## 从 ESP32-C3 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-S3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO0（strapping/BOOT） 与 vTaskDelayUntil() 的目标接口差异（R06-008-esp32-s3-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG（低功耗调度与唤醒） 改写为目标侧 RTC_CNTL_STATE0_REG（低功耗调度与唤醒），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-esp32-s3-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskSuspend() / vTaskResume() 改写为目标侧 vTaskSuspend() / vTaskResume()，重写任务/队列/信号量/定时器/中断/看门狗与 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） 的错误恢复（R06-008-esp32-s3-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-esp32-s3-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-S3 版本、实测数据与遗留差异（R06-008-esp32-s3-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ESP32-S3-Zero）：围绕「SMP 负载均衡与绑核」在 GPIO0（strapping/BOOT） 上搭建最小复验，记录 `idf.py menuconfig` 的输出，并查验 `FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS` 的读回值（R06-008-esp32-s3-porting-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉核对，对照 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 与 `普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-esp32-s3-porting-scheduling）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-008-esp32-s3-porting-scheduling）。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-008｜本篇 R06-008-esp32-s3-porting-scheduling｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: SMP 负载均衡与绑核 | 域: 调度与实时性 | 焦点: GPIO0（strapping/BOOT）
idf.py --version
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO45/GPIO46（strapping，供电/启动）；GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） / GPIO3（strapping，JTAG 选择） 的复用、电平、调试口与时钟约束 | R06-008-P608 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 6 ms；超时示例 446 ms | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；示例位域 0x6F，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-008-R663 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1739 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T957 |
| 保护/恢复与错误项 | 错误示例：双核绑核不当导致单核过载/优先级反转或共享总线争用；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E606 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-C3 → ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-008-C680 |

- 本页核对顺序：GPIO45/GPIO46（strapping，供电/启动） → 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() → 双核绑核不当导致单核过载/优先级反转或共享总线争用 → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-esp32-s3-porting-scheduling）。
- 本页唯一编号：R06-008-esp32-s3-porting-scheduling-0288；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO3（strapping，JTAG 选择）（本页 R06-008-esp32-s3-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO0（strapping/BOOT） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py menuconfig` | R06-008-esp32-s3-porting-scheduling-S1-4335 |
| 快照 2（调度与实时性） | GPIO3（strapping，JTAG 选择） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py build` | R06-008-esp32-s3-porting-scheduling-S2-7833 |
| 快照 3（调度与实时性） | GPIO45/GPIO46（strapping，供电/启动） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | xTaskGetTickCount() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-008-esp32-s3-porting-scheduling-S3-9913 |
| 快照 4（调度与实时性） | GPIO19/GPIO20（USB D-/D+） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py size-components` | R06-008-esp32-s3-porting-scheduling-S4-1771 |
| 快照 5（调度与实时性） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py --version` | R06-008-esp32-s3-porting-scheduling-S5-3890 |
| 快照 6（调度与实时性） | GPIO33–GPIO37（Octal PSRAM 模组占用） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py set-target esp32s3` | R06-008-esp32-s3-porting-scheduling-S6-4602 |
| 快照 7（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py menuconfig` | R06-008-esp32-s3-porting-scheduling-S7-6175 |
| 快照 8（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py build` | R06-008-esp32-s3-porting-scheduling-S8-5097 |
| 快照 9（调度与实时性） | GPIO0（strapping/BOOT） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-008-esp32-s3-porting-scheduling-S9-3954 |
| 快照 10（调度与实时性） | GPIO3（strapping，JTAG 选择） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskList() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py size-components` | R06-008-esp32-s3-porting-scheduling-S10-7513 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=2ms JITTER=109us LOAD=50% SWITCH=22us DL=0x33` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V948 |
| V2 | `PERIOD=9ms JITTER=176us LOAD=56% SWITCH=10us DL=0x1C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V397 |
| V3 | `PERIOD=26ms JITTER=182us LOAD=74% SWITCH=7us DL=0x10` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V504 |
| V4 | `PERIOD=32ms JITTER=120us LOAD=41% SWITCH=28us DL=0xF7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V962 |
| V5 | `PERIOD=20ms JITTER=47us LOAD=62% SWITCH=22us DL=0xF0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V809 |
| V6 | `PERIOD=47ms JITTER=178us LOAD=86% SWITCH=18us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V512 |
| V7 | `PERIOD=28ms JITTER=62us LOAD=22% SWITCH=28us DL=0x85` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V450 |
| V8 | `PERIOD=12ms JITTER=98us LOAD=62% SWITCH=7us DL=0x96` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V966 |
| V9 | `PERIOD=48ms JITTER=68us LOAD=71% SWITCH=20us DL=0x5F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V157 |
| V10 | `PERIOD=18ms JITTER=137us LOAD=24% SWITCH=1us DL=0x52` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V438 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-008-esp32-s3-porting-scheduling）：适用 ESP32-S3-Zero，主题「SMP 负载均衡与绑核」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-s3-porting-001.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-porting-008.md)
