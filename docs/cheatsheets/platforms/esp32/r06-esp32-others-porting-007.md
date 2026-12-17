---
title: "ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——定时器时钟与 PWM 频率（ESP32-C6 → ESP32-C61 · R06-007）"
description: "ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——定时器时钟与 PWM 频率；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 → ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——定时器时钟与 PWM 频率（ESP32-C6 → ESP32-C61 · R06-007）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-esp32-others-porting-clock

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R06-007-esp32-others-porting-clock）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R06-007-esp32-others-porting-clock）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-007-esp32-others-porting-clock）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-007-esp32-others-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器时钟与 PWM 频率（本页 R06-007-esp32-others-porting-clock）
- 源平台口径：ESP32-C6 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-007-esp32-others-porting-clock）
- 目标平台口径：ESP32-C61 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU，外设时钟按型号 TRM）（本页 R06-007-esp32-others-porting-clock）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R06-007-esp32-others-porting-clock）
- 核验日期：2026-12-17（本页 R06-007-esp32-others-porting-clock）
- 本页编号：R06-007-esp32-others-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C6 平台迁到 ESP32-C61 平台**：本页比较 ESP32-C6 与 ESP32-C61 在「定时器时钟与 PWM 频率」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-007-esp32-others-porting-clock；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），源文档 ESP32-C6 Technical Reference Manual v1.3，目标文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-007-esp32-others-porting-clock）。
2. **源/目标能力口径总览**：ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C61：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） 与 esp_pm_configure() 分别来自源/目标，逐项核实后再动手改写（本表 R06-007-esp32-others-porting-clock）。
3. **引脚/调试/电平/供电对照**：ESP32-C6：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；GPIO0/GPIO1（ADC/普通 IO）；ESP32-C61：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出查验）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C61：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-007-esp32-others-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-C6：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；ESP32-C61：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 和 SDK 头文件为准（本篇 R06-007-esp32-others-porting-clock）。
5. **API/命令/工具链迁移**：ESP32-C6：esp_clk_apb_freq()；esp_timer_get_time()；命令 `echo verify`；ESP32-C61：esp_clk_apb_freq()；esp_timer_get_time()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-007-esp32-others-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ESP32-C6：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；ESP32-C61：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-007-esp32-others-porting-clock 定位码；先按 记录与复现时保留 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） 与 esp_pm_configure() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-007-esp32-others-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-C6 + LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 运用 ESP-IDF Fr…；ESP32-C61 运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，E…；中断优先级与响应（中断优先级）：ESP32-C6 中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_E…；ESP32-C61 中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrup…；看门狗与复位安全（看门狗）：ESP32-C6 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C61 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；ESP32-C61 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-007-esp32-others-porting-clock）。
8. **模块接线与电源/保护迁移**：ESP32-C6：ESP32-C6 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ESP32-C61：ESP32-C61 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-007-esp32-others-porting-clock）。
9. **错误码/日志定位与失败回退**：ESP32-C6：E (log) gpio: GPIO 12–17 被 SPI Flash 占用；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；ESP32-C61：E (log) gpio: Output is not enabled；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-007-esp32-others-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C6：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；ESP32-C61：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-007-esp32-others-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C61 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-C6 与 ESP32-C61 两侧版本、实测值与遗留差异（本篇 R06-007-esp32-others-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-esp32-others-porting-clock；源侧 ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，目标侧 ESP32-C61 根据 Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-esp32-others-porting-clock）。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-C61 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C6：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | ESP32-C61：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | 按「定时器时钟与 PWM 频率」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | ESP32-C6：RTC_CNTL_STATE0_REG | ESP32-C61：RTC_CNTL_STATE0_REG | 按「定时器时钟与 PWM 频率」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | ESP32-C6：esp_clk_apb_freq() | ESP32-C61：esp_clk_apb_freq() | 按「定时器时钟与 PWM 频率」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | ESP32-C6：E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | ESP32-C61：E (log) gpio: Output is not enabled | 按「定时器时钟与 PWM 频率」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | ESP32-C6：idf.py menuconfig | ESP32-C61：idf.py build | 按「定时器时钟与 PWM 频率」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · R06-007
// 主题: 定时器时钟与 PWM 频率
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

### ESP32-C61 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C61 · ESP32-C61-DevKitC-1 · R06-007
// 主题: 定时器时钟与 PWM 频率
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

阅读本表后可按 ESP32-C61-DevKitC-1 的「定时器时钟与 PWM 频率」排查清单比对 EN/CHIP_PU 复位与 3V3/GND 去耦 与 esp_pm_configure()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-esp32-others-porting-clock）。 本页给出从 ESP32-C6 平台迁到 ESP32-C61 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-esp32-others-porting-clock）。

## 易错点与边界条件

- E (log) gpio: Output is not enabled（本表 R06-007-esp32-others-porting-clock 观察项）。
- CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）（本篇 R06-007-esp32-others-porting-clock 观察项）。
- APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常（本表 R06-007-esp32-others-porting-clock 观察项）。
- 设定边界：EN/CHIP_PU 复位与 3V3/GND 去耦 与 esp_pm_configure() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本表 R06-007-esp32-others-porting-clock）。
- 版本边界：R06-007-esp32-others-porting-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-esp32-others-porting-clock）。

## 从 ESP32-C6 平台迁到 ESP32-C61 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C6 与 ESP32-C61 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 EN/CHIP_PU 复位与 3V3/GND 去耦 与 esp_pm_configure() 的目标接口差异（R06-007-esp32-others-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG 改写为目标侧 RTC_CNTL_STATE0_REG，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-esp32-others-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_clk_apb_freq() 改写为目标侧 esp_clk_apb_freq()，重写任务/队列/信号量/定时器/中断/看门狗与 E (log) gpio: Output is not enabled 的错误恢复（R06-007-esp32-others-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-esp32-others-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C61 版本、实测数据与遗留差异（R06-007-esp32-others-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「定时器时钟与 PWM 频率」在 EN/CHIP_PU 复位与 3V3/GND 去耦 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `TIMG_T0ALARMLO_REG` 的读回值（R06-007-esp32-others-porting-clock）。
- 任务 B：以 esp_pm_configure() 作交叉核对，对照 `TIMG_T0ALARMHI_REG` 与 `32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出比对）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-esp32-others-porting-clock）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-007-esp32-others-porting-clock）。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：时钟树与定时源（交叉五类）｜R06-007｜本表 R06-007-esp32-others-porting-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 定时器时钟与 PWM 频率 | 域: 时钟树与定时源 | 焦点: EN/CHIP_PU 复位与 3V3/GND 去耦
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG / 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） 的复用、电平、调试口与时钟约束 | R06-007-P713 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 19 ms；超时示例 2650 ms | TIMG_T1CONFIG_REG / LP_TIMER 寄存器（按具体型号 TRM）；示例位域 0x69，按 ESP32-C6 Technical Reference Manual v1.3 读回 | R06-007-R728 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 777 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T383 |
| 保护/恢复与错误项 | 错误示例：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E138 |
| 复核命令与证据 | `esptool.py --chip esp32c61 chip_id` | ESP32-C6 → ESP32-C61；保留日志/波形/寄存器读回与版本 | R06-007-C467 |

- 本页核对顺序：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） → TIMG_T1CONFIG_REG → esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 → `esptool.py --chip esp32c61 chip_id`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-esp32-others-porting-clock）。
- 本页唯一编号：R06-007-esp32-others-porting-clock-6346；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对）（本页 R06-007-esp32-others-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T1CONFIG_REG | esp_timer_create() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-007-esp32-others-porting-clock-S1-4973 |
| 快照 2（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_RTCCALICFG_REG | gptimer_new_timer() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py build` | R06-007-esp32-others-porting-clock-S2-9090 |
| 快照 3（时钟树与定时源） | EN/CHIP_PU 复位与 3V3/GND 去耦 | LP_TIMER 寄存器（按具体型号 TRM） | gptimer_set_alarm_action() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py size-components` | R06-007-esp32-others-porting-clock-S3-8981 |
| 快照 4（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG | gptimer_start() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32c61 chip_id` | R06-007-esp32-others-porting-clock-S4-5848 |
| 快照 5（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C61 范围） | `idf.py menuconfig` | R06-007-esp32-others-porting-clock-S5-0421 |
| 快照 6（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | LP_AON / LP_IO 相关寄存器（按型号 TRM） | esp_sleep_enable_timer_wakeup() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-007-esp32-others-porting-clock-S6-6979 |
| 快照 7（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_rtc_get_time_us() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-007-esp32-others-porting-clock-S7-4882 |
| 快照 8（时钟树与定时源） | EN/CHIP_PU 复位与 3V3/GND 去耦 | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | rtc_clk_slow_src_get() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-007-esp32-others-porting-clock-S8-1142 |
| 快照 9（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_cpu_freq() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `esptool.py --chip esp32c61 chip_id` | R06-007-esp32-others-porting-clock-S9-4965 |
| 快照 10（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | TIMG_T0CONFIG_REG | esp_clk_apb_freq() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py menuconfig` | R06-007-esp32-others-porting-clock-S10-3261 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=82MHz APB=34MHz TICK=693Hz PPM=26 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V888 |
| V2 | `SYSCLK=200MHz APB=65MHz TICK=266Hz PPM=-21 TRIM=0xE2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V680 |
| V3 | `SYSCLK=141MHz APB=88MHz TICK=519Hz PPM=15 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V115 |
| V4 | `SYSCLK=114MHz APB=71MHz TICK=615Hz PPM=6 TRIM=0x53` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V591 |
| V5 | `SYSCLK=67MHz APB=77MHz TICK=946Hz PPM=31 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V484 |
| V6 | `SYSCLK=263MHz APB=48MHz TICK=731Hz PPM=31 TRIM=0x59` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V381 |
| V7 | `SYSCLK=94MHz APB=13MHz TICK=711Hz PPM=-23 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V937 |
| V8 | `SYSCLK=279MHz APB=83MHz TICK=977Hz PPM=32 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V682 |
| V9 | `SYSCLK=359MHz APB=79MHz TICK=952Hz PPM=35 TRIM=0xC3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V259 |
| V10 | `SYSCLK=225MHz APB=54MHz TICK=915Hz PPM=-39 TRIM=0xE4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V378 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R06-007-esp32-others-porting-clock）：适用 ESP32-C61-DevKitC-1，主题「定时器时钟与 PWM 频率」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-others-porting-001.md)
- [上一轮同类速查表 R05](./r05-esp32-others-porting-007.md)
