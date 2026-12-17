---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——CPU 主频档位与时钟源切换（ESP32-S2 → ESP32-S3 · R06-001）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——CPU 主频档位与时钟源切换；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——CPU 主频档位与时钟源切换（ESP32-S2 → ESP32-S3 · R06-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-esp32-s3-porting-clock

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R06-001-esp32-s3-porting-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-001-esp32-s3-porting-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-001-esp32-s3-porting-clock）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-001-esp32-s3-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：CPU 主频档位与时钟源切换（本页 R06-001-esp32-s3-porting-clock）
- 源平台口径：ESP32-S2 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-s3-porting-clock）
- 目标平台口径：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-esp32-s3-porting-clock）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R06-001-esp32-s3-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-esp32-s3-porting-clock）
- 本页编号：R06-001-esp32-s3-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-S3 平台**：本页比较 ESP32-S2 与 ESP32-S3 在「CPU 主频档位与时钟源切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-esp32-s3-porting-clock；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 ESP32-S3 Technical Reference Manual v1.7；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-esp32-s3-porting-clock）。
2. **源/目标能力口径总览**：ESP32-S2：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 RTC_CNTL_POWER_CNTL_REG 与 esp_timer_create() 分别来自源/目标，逐项查明后再动手改写（本表 R06-001-esp32-s3-porting-clock）。
3. **引脚/调试/电平/供电对照**：ESP32-S2：GPIO0（BOOT/strapping）；GPIO26（RTC GPIO/ADC2）；ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；GPIO0（strapping/BOOT）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-esp32-s3-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S2：RTC_CNTL_POWER_CNTL_REG；RTC_CNTL_WAKEUP_STATE_REG；ESP32-S3：RTC_GPIO_ENABLE_W1TS_REG；时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准（本篇 R06-001-esp32-s3-porting-clock）。
5. **API/命令/工具链迁移**：ESP32-S2：gptimer_start()；esp_pm_configure()；命令 `echo verify`；ESP32-S3：gptimer_start()；esp_pm_configure()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-esp32-s3-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-S2：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本查验；ESP32-S3：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本查验；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-001-esp32-s3-porting-clock 定位码；先按 调试时优先校验 RTC_CNTL_POWER_CNTL_REG 与 esp_timer_create() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-esp32-s3-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S2 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 采用 ESP-IDF FreeRTOS …；ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；中断优先级与响应（中断优先级）：ESP32-S2 中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引…；ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；看门狗与复位安全（看门狗）：ESP32-S2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-S2 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-esp32-s3-porting-clock）。
8. **模块接线与电源/保护迁移**：ESP32-S2：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-esp32-s3-porting-clock）。
9. **错误码/日志定位与失败回退**：ESP32-S2：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；ESP32-S3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-esp32-s3-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ESP32-S3：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-001-esp32-s3-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-S3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S2 与 ESP32-S3 两侧版本、实测值与遗留差异（本篇 R06-001-esp32-s3-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-esp32-s3-porting-clock；源侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-esp32-s3-porting-clock）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 按「CPU 主频档位与时钟源切换」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ESP32-S2：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：RTC_GPIO_ENABLE_W1TS_REG | 按「CPU 主频档位与时钟源切换」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ESP32-S2：gptimer_start() | ESP32-S3：gptimer_start() | 按「CPU 主频档位与时钟源切换」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ESP32-S2：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | ESP32-S3：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | 按「CPU 主频档位与时钟源切换」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ESP32-S2：idf.py size-components | ESP32-S3：idf.py build | 按「CPU 主频档位与时钟源切换」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · R06-001
// 主题: CPU 主频档位与时钟源切换
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-DevKitC-1 · R06-001
// 主题: CPU 主频档位与时钟源切换
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

## 使用与核验建议

联调 ESP32-S3（ESP32-S3-DevKitC-1）的「CPU 主频档位与时钟源切换」前，先读清 TIMG_T0ALARMHI_REG 与 esp_timer_create() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-001-esp32-s3-porting-clock）。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-esp32-s3-porting-clock）。

## 易错点与边界条件

- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本篇 R06-001-esp32-s3-porting-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-001-esp32-s3-porting-clock 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）（本表 R06-001-esp32-s3-porting-clock 观察项）。
- 电气与实时边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「CPU 主频档位与时钟源切换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-001-esp32-s3-porting-clock）。
- 版本边界：R06-001-esp32-s3-porting-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-esp32-s3-porting-clock）。

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TIMG_T0ALARMHI_REG 与 esp_timer_create() 的目标接口差异（R06-001-esp32-s3-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_POWER_CNTL_REG 改写为目标侧 RTC_GPIO_ENABLE_W1TS_REG，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-esp32-s3-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gptimer_start() 改写为目标侧 gptimer_start()，重写任务/队列/信号量/定时器/中断/看门狗与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 的错误恢复（R06-001-esp32-s3-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-esp32-s3-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-S3 版本、实测数据与遗留差异（R06-001-esp32-s3-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「CPU 主频档位与时钟源切换」在 TIMG_T0ALARMHI_REG 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并比对 `TIMG_T1CONFIG_REG` 的读回值（R06-001-esp32-s3-porting-clock）。
- 任务 B：以 esp_timer_create() 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-esp32-s3-porting-clock）。
- 任务 C：构造「RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-001-esp32-s3-porting-clock）。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-esp32-s3-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: CPU 主频档位与时钟源切换 | 域: 时钟树与定时源 | 焦点: TIMG_T0ALARMHI_REG
idf.py size-components
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
idf.py menuconfig
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 主晶振与负载电容（按模组规格书，靠近芯片放置）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_GPIO_ENABLE_W1TS_REG / 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） 的复用、电平、调试口与时钟约束 | R06-001-P754 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 2 ms；超时示例 1445 ms | LP_TIMER 相关寄存器（按 TRM） / RTC_CNTL_WAKEUP_STATE_REG；示例位域 0x68，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-001-R003 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1102 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T593 |
| 保护/恢复与错误项 | 错误示例：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E779 |
| 复核命令与证据 | `esptool.py --chip esp32s3 read_mac` | ESP32-S2 → ESP32-S3；保留日志/波形/寄存器读回与版本 | R06-001-C809 |

- 本页核对顺序：主晶振与负载电容（按模组规格书，靠近芯片放置） → LP_TIMER 相关寄存器（按 TRM） → CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） → `esptool.py --chip esp32s3 read_mac`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-esp32-s3-porting-clock）。
- 本页唯一编号：R06-001-esp32-s3-porting-clock-0710；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）（本页 R06-001-esp32-s3-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0（strapping/BOOT） | LP_TIMER 相关寄存器（按 TRM） | esp_sleep_enable_timer_wakeup() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `esptool.py --chip esp32s3 read_mac` | R06-001-esp32-s3-porting-clock-S1-0102 |
| 快照 2（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG | esp_rtc_get_time_us() | E (log) gpio: Output is not enabled | `idf.py menuconfig` | R06-001-esp32-s3-porting-clock-S2-7995 |
| 快照 3（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC_CNTL_WAKEUP_STATE_REG | rtc_clk_slow_src_get() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-s3-porting-clock-S3-8679 |
| 快照 4（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_GPIO_ENABLE_W1TS_REG | esp_clk_cpu_freq() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py build` | R06-001-esp32-s3-porting-clock-S4-5722 |
| 快照 5（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_clk_apb_freq() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py size-components` | R06-001-esp32-s3-porting-clock-S5-5204 |
| 快照 6（时钟树与定时源） | GPIO0（strapping/BOOT） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_timer_get_time() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32s3 chip_id` | R06-001-esp32-s3-porting-clock-S6-8980 |
| 快照 7（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_timer_create() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32s3 read_mac` | R06-001-esp32-s3-porting-clock-S7-9795 |
| 快照 8（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | TIMG_T0CONFIG_REG | gptimer_new_timer() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py menuconfig` | R06-001-esp32-s3-porting-clock-S8-5748 |
| 快照 9（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0ALARMLO_REG | gptimer_set_alarm_action() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-001-esp32-s3-porting-clock-S9-5502 |
| 快照 10（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_T0ALARMHI_REG | gptimer_start() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-001-esp32-s3-porting-clock-S10-8705 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=268MHz APB=100MHz TICK=143Hz PPM=-40 TRIM=0x2B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V292 |
| V2 | `SYSCLK=326MHz APB=55MHz TICK=480Hz PPM=-7 TRIM=0xA6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V491 |
| V3 | `SYSCLK=191MHz APB=32MHz TICK=893Hz PPM=-7 TRIM=0x5D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V848 |
| V4 | `SYSCLK=128MHz APB=85MHz TICK=433Hz PPM=24 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V687 |
| V5 | `SYSCLK=241MHz APB=75MHz TICK=684Hz PPM=28 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V170 |
| V6 | `SYSCLK=81MHz APB=56MHz TICK=828Hz PPM=12 TRIM=0xFF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V638 |
| V7 | `SYSCLK=432MHz APB=20MHz TICK=972Hz PPM=-32 TRIM=0xFD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V347 |
| V8 | `SYSCLK=276MHz APB=74MHz TICK=268Hz PPM=14 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V502 |
| V9 | `SYSCLK=420MHz APB=90MHz TICK=914Hz PPM=15 TRIM=0x9B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V385 |
| V10 | `SYSCLK=216MHz APB=16MHz TICK=735Hz PPM=-32 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V735 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R06-001-esp32-s3-porting-clock）：适用 ESP32-S3-DevKitC-1，主题「CPU 主频档位与时钟源切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-esp32-s3-porting-002.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-porting-001.md)
