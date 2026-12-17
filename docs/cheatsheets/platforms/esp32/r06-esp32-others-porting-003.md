---
title: "ESP32-H2 移植/验证速查表：从 ESP32-S2 迁到 ESP32-H2——nRF WDT 重载与配置（ESP32-S2 → ESP32-H2 · R06-003）"
description: "ESP32-H2 移植/验证速查表：从 ESP32-S2 迁到 ESP32-H2——nRF WDT 重载与配置；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-H2 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-H2 移植/验证速查表：从 ESP32-S2 迁到 ESP32-H2——nRF WDT 重载与配置（ESP32-S2 → ESP32-H2 · R06-003）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-others-porting-watchdog

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R06-003-esp32-others-porting-watchdog）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R06-003-esp32-others-porting-watchdog）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-003-esp32-others-porting-watchdog）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-003-esp32-others-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：nRF WDT 重载与配置（本页 R06-003-esp32-others-porting-watchdog）
- 源平台口径：ESP32-S2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-others-porting-watchdog）
- 目标平台口径：ESP32-H2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 96 MHz（CPU）+ LP 域（本页 R06-003-esp32-others-porting-watchdog）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R06-003-esp32-others-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-esp32-others-porting-watchdog）
- 本页编号：R06-003-esp32-others-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-H2 平台**：本页比较 ESP32-S2 与 ESP32-H2 在「nRF WDT 重载与设定」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-esp32-others-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-esp32-others-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-H2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 esp_task_wdt_status() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-003-esp32-others-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S2：普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；ESP32-H2：普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-H2：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-esp32-others-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S2：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；ESP32-H2：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 和 SDK 头文件为准（本篇 R06-003-esp32-others-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S2：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；命令 `echo verify`；ESP32-H2：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-esp32-others-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32-S2：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-H2：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-003-esp32-others-porting-watchdog 定位码；先按 记录与复现时保留 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 esp_task_wdt_status() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-esp32-others-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 运用 ESP-IDF FreeRTOS …；ESP32-H2 运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，E…；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-H2 中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrup…；时钟树与定时源（时钟）：ESP32-S2 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-H2 时钟树：96 MHz（CPU）+ LP 域，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPT…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-H2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-esp32-others-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S2：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；ESP32-H2：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-esp32-others-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S2：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；ESP32-H2：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-003-esp32-others-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：ESP32-S2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；ESP32-H2：ESP32-H2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-003-esp32-others-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-H2 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S2 与 ESP32-H2 两侧版本、实测值与遗留差异（本表 R06-003-esp32-others-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-esp32-others-porting-watchdog；源侧 ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-H2 根据 Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-H2 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-esp32-others-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-H2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ESP32-H2：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 ESP32-S2 与 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ESP32-S2：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | ESP32-H2：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 ESP32-S2 与 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ESP32-S2：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | ESP32-H2：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 ESP32-S2 与 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ESP32-S2：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | ESP32-H2：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 ESP32-S2 与 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ESP32-S2：idf.py size-components | ESP32-H2：idf.py size-components | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 ESP32-S2 与 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-003
// 主题: nRF WDT 重载与配置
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

### ESP32-H2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-H2 · ESP32-H2-DevKitM-1 · R06-003
// 主题: nRF WDT 重载与配置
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

阅读本表后可按 ESP32-H2-DevKitM-1 的「nRF WDT 重载与设定」查验清单比对 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 esp_task_wdt_status()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-003-esp32-others-porting-watchdog）。 本页给出从 ESP32-S2 平台迁到 ESP32-H2 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-others-porting-watchdog）。

## 易错点与边界条件

- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本表 R06-003-esp32-others-porting-watchdog 观察项）。
- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本篇 R06-003-esp32-others-porting-watchdog 观察项）。
- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本表 R06-003-esp32-others-porting-watchdog 观察项）。
- 复现边界：R06-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-esp32-others-porting-watchdog）。
- 版本边界：R06-003-esp32-others-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-others-porting-watchdog）。

## 从 ESP32-S2 平台迁到 ESP32-H2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-H2 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 esp_task_wdt_status() 的目标接口差异（R06-003-esp32-others-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 改写为目标侧 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-esp32-others-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 改写为目标侧 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径），重写任务/队列/信号量/定时器/中断/看门狗与 E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） 的错误恢复（R06-003-esp32-others-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-esp32-others-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-H2 版本、实测数据与遗留差异（R06-003-esp32-others-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「nRF WDT 重载与设定」在 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 上搭建最小测试，记录 `idf.py menuconfig` 的输出，并复核 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-003-esp32-others-porting-watchdog）。
- 任务 B：以 esp_task_wdt_status() 作交叉核对，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-others-porting-watchdog）。
- 任务 C：构造「E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-others-porting-watchdog）。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-esp32-others-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: nRF WDT 重载与配置 | 域: 看门狗与复位安全 | 焦点: sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC
esptool.py --chip esp32h2 chip_id
riscv32-esp-elf-gdb build/h2.elf
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） 的复用、电平、调试口与时钟约束 | R06-003-P911 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 13 ms；超时示例 667 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x36，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-003-R125 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1237 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T321 |
| 保护/恢复与错误项 | 错误示例：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E535 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-S2 → ESP32-H2；保留日志/波形/寄存器读回与版本 | R06-003-C948 |

- 本页核对顺序：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-others-porting-watchdog）。
- 本页唯一编号：R06-003-esp32-others-porting-watchdog-6411；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）（本页 R06-003-esp32-others-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_delete() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-003-esp32-others-porting-watchdog-S1-8657 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_reset() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-others-porting-watchdog-S2-8089 |
| 快照 3（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_status() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-003-esp32-others-porting-watchdog-S3-0577 |
| 快照 4（看门狗与复位安全） | EN/CHIP_PU 复位与 3V3/GND 去耦 | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_reset_reason() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-003-esp32-others-porting-watchdog-S4-6820 |
| 快照 5（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_register_shutdown_handler() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32h2 chip_id` | R06-003-esp32-others-porting-watchdog-S5-0673 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/h2.elf` | R06-003-esp32-others-porting-watchdog-S6-5505 |
| 快照 7（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-003-esp32-others-porting-watchdog-S7-6140 |
| 快照 8（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-others-porting-watchdog-S8-4995 |
| 快照 9（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-003-esp32-others-porting-watchdog-S9-2619 |
| 快照 10（看门狗与复位安全） | EN/CHIP_PU 复位与 3V3/GND 去耦 | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-003-esp32-others-porting-watchdog-S10-0231 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1927ms PRESC=215 RELOAD=3576 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V033 |
| V2 | `WDT=IWDG-3 TIMEOUT=2795ms PRESC=208 RELOAD=597 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V134 |
| V3 | `WDT=IWDG-3 TIMEOUT=1576ms PRESC=61 RELOAD=3180 RST=0xB9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V724 |
| V4 | `WDT=IWDG-0 TIMEOUT=1597ms PRESC=136 RELOAD=3410 RST=0x31` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V622 |
| V5 | `WDT=IWDG-1 TIMEOUT=1180ms PRESC=238 RELOAD=586 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V593 |
| V6 | `WDT=IWDG-0 TIMEOUT=2410ms PRESC=30 RELOAD=236 RST=0xC7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V912 |
| V7 | `WDT=IWDG-2 TIMEOUT=2586ms PRESC=152 RELOAD=2774 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V820 |
| V8 | `WDT=IWDG-2 TIMEOUT=236ms PRESC=82 RELOAD=2597 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V826 |
| V9 | `WDT=IWDG-0 TIMEOUT=1774ms PRESC=145 RELOAD=2101 RST=0xFD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V178 |
| V10 | `WDT=IWDG-2 TIMEOUT=1597ms PRESC=237 RELOAD=2452 RST=0x25` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V127 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-H2 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R06-003-esp32-others-porting-watchdog）：适用 ESP32-H2-DevKitM-1，主题「nRF WDT 重载与配置」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-others-porting-004.md)
- [上一轮同类速查表 R05](./r05-esp32-others-porting-003.md)
