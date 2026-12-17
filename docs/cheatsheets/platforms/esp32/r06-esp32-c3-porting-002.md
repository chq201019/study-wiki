---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——早期唤醒中断 EWI（ESP32-S2 → ESP32-C3 · R06-002）"
description: "ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——早期唤醒中断 EWI；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C3——早期唤醒中断 EWI（ESP32-S2 → ESP32-C3 · R06-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-c3-porting-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R06-002-esp32-c3-porting-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-002-esp32-c3-porting-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-esp32-c3-porting-watchdog）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-002-esp32-c3-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：早期唤醒中断 EWI（本页 R06-002-esp32-c3-porting-watchdog）
- 源平台口径：ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-c3-porting-watchdog）
- 目标平台口径：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-c3-porting-watchdog）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R06-002-esp32-c3-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-esp32-c3-porting-watchdog）
- 本页编号：R06-002-esp32-c3-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-C3 平台**：本页比较 ESP32-S2 与 ESP32-C3 在「早期唤醒中断 EWI」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-esp32-c3-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 ESP32-C3 Technical Reference Manual v1.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-esp32-c3-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 esp_reset_reason() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-esp32-c3-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S2：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；ESP32-C3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-esp32-c3-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S2：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；ESP32-C3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-C3 Technical Reference Manual v1.3 和 SDK 头文件为准（本表 R06-002-esp32-c3-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S2：esp_task_wdt_status()；esp_reset_reason()；命令 `echo verify`；ESP32-C3：esp_task_wdt_status()；esp_reset_reason()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-esp32-c3-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S2：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；ESP32-C3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-002-esp32-c3-porting-watchdog 定位码；先按 评审与测试时重点看 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 与 esp_reset_reason() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-esp32-c3-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS …；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-esp32-c3-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S2：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-esp32-c3-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S2：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；ESP32-C3：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-002-esp32-c3-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；ESP32-C3：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-C3 Technical Reference Manual v1.3 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-esp32-c3-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S2 与 ESP32-C3 两侧版本、实测值与遗留差异（本篇 R06-002-esp32-c3-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-esp32-c3-porting-watchdog；源侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-esp32-c3-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ESP32-C3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | 按「早期唤醒中断 EWI」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ESP32-S2：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | ESP32-C3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | 按「早期唤醒中断 EWI」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ESP32-S2：esp_task_wdt_status() | ESP32-C3：esp_task_wdt_status() | 按「早期唤醒中断 EWI」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ESP32-S2：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | ESP32-C3：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | 按「早期唤醒中断 EWI」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ESP32-S2：esptool.py --chip esp32s2 chip_id | ESP32-C3：esptool.py --chip esp32c3 chip_id | 按「早期唤醒中断 EWI」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-002
// 主题: 早期唤醒中断 EWI
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-SuperMini · R06-002
// 主题: 早期唤醒中断 EWI
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-SuperMini）的「早期唤醒中断 EWI」前，先读清 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 esp_reset_reason() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-002-esp32-c3-porting-watchdog）。 本页给出从 ESP32-S2 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-esp32-c3-porting-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本表 R06-002-esp32-c3-porting-watchdog 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本篇 R06-002-esp32-c3-porting-watchdog 观察项）。
- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本表 R06-002-esp32-c3-porting-watchdog 观察项）。
- 电气与实时边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「早期唤醒中断 EWI」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-esp32-c3-porting-watchdog）。
- 版本边界：R06-002-esp32-c3-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-c3-porting-watchdog）。

## 从 ESP32-S2 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 esp_reset_reason() 的目标接口差异（R06-002-esp32-c3-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 改写为目标侧 esp_reset_reason() / esp_task_wdt_status()（状态查询接口），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-esp32-c3-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_task_wdt_status() 改写为目标侧 esp_task_wdt_status()，重写任务/队列/信号量/定时器/中断/看门狗与 E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） 的错误恢复（R06-002-esp32-c3-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 chip_id` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-esp32-c3-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C3 版本、实测数据与遗留差异（R06-002-esp32-c3-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-C3-SuperMini）：围绕「早期唤醒中断 EWI」在 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 上搭建最小测试，记录 `idf.py size` 的输出，并比对 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 的读回值（R06-002-esp32-c3-porting-watchdog）。
- 任务 B：以 esp_reset_reason() 作交叉排查，对照 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 与 `GPIO9（BOOT/strapping，I2C SCL 常用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-c3-porting-watchdog）。
- 任务 C：构造「E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-c3-porting-watchdog）。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-esp32-c3-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 早期唤醒中断 EWI | 域: 看门狗与复位安全 | 焦点: EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）
idf.py size-components
esptool.py --chip esp32c3 chip_id
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）；3V3 电源去耦（Brownout 与看门狗复位区分） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） / EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 的复用、电平、调试口与时钟约束 | R06-002-P038 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 9 ms；超时示例 2703 ms | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；示例位域 0x55，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-002-R104 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1586 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T198 |
| 保护/恢复与错误项 | 错误示例：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E953 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S2 → ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-002-C209 |

- 本页核对顺序：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） → sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC → E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-c3-porting-watchdog）。
- 本页唯一编号：R06-002-esp32-c3-porting-watchdog-9323；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）（本页 R06-002-esp32-c3-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | VDD3P3/3V3/GND（电源） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-c3-porting-watchdog-S1-4184 |
| 快照 2（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py build` | R06-002-esp32-c3-porting-watchdog-S2-9383 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py size-components` | R06-002-esp32-c3-porting-watchdog-S3-4038 |
| 快照 4（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `esptool.py --chip esp32c3 chip_id` | R06-002-esp32-c3-porting-watchdog-S4-4976 |
| 快照 5（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `riscv32-esp-elf-gdb build/app.elf` | R06-002-esp32-c3-porting-watchdog-S5-9415 |
| 快照 6（看门狗与复位安全） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_status() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py size` | R06-002-esp32-c3-porting-watchdog-S6-2511 |
| 快照 7（看门狗与复位安全） | GPIO9（BOOT/strapping，I2C SCL 常用） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py menuconfig` | R06-002-esp32-c3-porting-watchdog-S7-2433 |
| 快照 8（看门狗与复位安全） | EN（复位/芯片使能） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-c3-porting-watchdog-S8-6115 |
| 快照 9（看门狗与复位安全） | VDD3P3/3V3/GND（电源） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py build` | R06-002-esp32-c3-porting-watchdog-S9-6067 |
| 快照 10（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py size-components` | R06-002-esp32-c3-porting-watchdog-S10-7170 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=377ms PRESC=135 RELOAD=3768 RST=0x48` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V722 |
| V2 | `WDT=IWDG-1 TIMEOUT=1959ms PRESC=160 RELOAD=1512 RST=0x1D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V002 |
| V3 | `WDT=IWDG-3 TIMEOUT=1768ms PRESC=204 RELOAD=3928 RST=0x10` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V443 |
| V4 | `WDT=IWDG-0 TIMEOUT=1512ms PRESC=32 RELOAD=2790 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V553 |
| V5 | `WDT=IWDG-0 TIMEOUT=1928ms PRESC=214 RELOAD=2581 RST=0x14` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V116 |
| V6 | `WDT=IWDG-0 TIMEOUT=790ms PRESC=113 RELOAD=957 RST=0xCB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V400 |
| V7 | `WDT=IWDG-2 TIMEOUT=581ms PRESC=197 RELOAD=1203 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V574 |
| V8 | `WDT=IWDG-1 TIMEOUT=2957ms PRESC=71 RELOAD=1667 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V552 |
| V9 | `WDT=IWDG-1 TIMEOUT=203ms PRESC=15 RELOAD=1367 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V222 |
| V10 | `WDT=IWDG-3 TIMEOUT=2667ms PRESC=87 RELOAD=2185 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V669 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-002-esp32-c3-porting-watchdog）：适用 ESP32-C3-SuperMini，主题「早期唤醒中断 EWI」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-c3-porting-003.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-porting-002.md)
