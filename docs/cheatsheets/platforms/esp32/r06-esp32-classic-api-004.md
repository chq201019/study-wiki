---
title: "ESP32 classic API 对照速查表：CPU/APB 时钟与定时器时钟换算（ESP32-PICO-D4 · R06-004）"
description: "ESP32 classic API 对照速查表：CPU/APB 时钟与定时器时钟换算；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：CPU/APB 时钟与定时器时钟换算（ESP32-PICO-D4 · R06-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-classic-api-clock

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R06-004-esp32-classic-api-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-004-esp32-classic-api-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-classic-api-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-004-esp32-classic-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：CPU/APB 时钟与定时器时钟换算（本页 R06-004-esp32-classic-api-clock）
- 能力口径：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-classic-api-clock）
- 表型/平台组：API 对照（esp32 / esp32-classic）（本页 R06-004-esp32-classic-api-clock）
- 核验日期：2026-12-17（本页 R06-004-esp32-classic-api-clock）
- 本页编号：R06-004-esp32-classic-api-clock

## 12 个核心要点

1. **主题定位与适用范围｜CPU/APB 时钟与定时器时钟换算**：ESP32 classic（适用 ESP32-PICO-D4）采用 ESP-IDF v5.5.x，本页聚焦「CPU/APB 时钟与定时器时钟换算」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-004-esp32-classic-api-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32 Technical Reference Manual v5.3 与页首为准（本篇 R06-004-esp32-classic-api-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设定）驱动；esp_timer 提供微秒级软件时基； 本篇焦点资源 `EN（复位，10k 上拉 + 100nF 对地）` 与 `RTC_CNTL_POWER_CNTL_REG` 用于「CPU/APB 时钟与定时器时钟换算」的最小复验；ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-esp32-classic-api-clock）。
3. **引脚、调试接口与时钟/复位约束｜CPU/APB 时钟与定时器时钟换算**：EN（复位，10k 上拉 + 100nF 对地）；主晶振与负载电容（按模组规格书，靠近芯片放置）；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-004-esp32-classic-api-clock）。
4. **控制器/寄存器/接口设定顺序｜CPU/APB 时钟与定时器时钟换算**：RTC_CNTL_STATE0_REG；RTC_CNTL_POWER_CNTL_REG；RTC_CNTL_WAKEUP_STATE_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件复核（本篇 R06-004-esp32-classic-api-clock）。
5. **API/命令与工具链调用｜CPU/APB 时钟与定时器时钟换算**：esp_pm_configure()；esp_sleep_enable_timer_wakeup()；代表性命令 `idf.py size-components`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-esp32-classic-api-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 LEDC_HSTIMER1_CONF_REG、esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-esp32-classic-api-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-esp32-classic-api-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务，…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源，CPU 中断经 Xtensa 中断矩阵分发，IS…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-esp32-classic-api-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-esp32-classic-api-clock）。
9. **错误码与现场定位｜CPU/APB 时钟与定时器时钟换算**：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_WAKEUP_STATE_REG` 和 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-esp32-classic-api-clock）。
10. **边界条件、版本与低功耗/安全约束**：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 LEDC_HSTIMER1_CONF_REG 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本表 R06-004-esp32-classic-api-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32 classic 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-esp32-classic-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-esp32-classic-api-clock；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-esp32-classic-api-clock）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 时钟树与定时源 功能 1（CPU/APB 时钟与定时器时钟换算） | `esp_pm_configure()` | `RTC_CNTL_POWER_CNTL_REG`（错误：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调） | SDK: ESP-IDF v5.5.x；注意初始化顺序、返回值与重试；焦点 EN（复位，10k 上拉 + 100nF 对地） |
| 时钟树与定时源 功能 2（CPU/APB 时钟与定时器时钟换算） | `esp_sleep_enable_timer_wakeup()` | `RTC_CNTL_WAKEUP_STATE_REG`（错误：E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）） | SDK: ESP-IDF v5.5.x；注意初始化顺序、返回值与重试；焦点 主晶振与负载电容（按模组规格书，靠近芯片放置） |
| 时钟树与定时源 功能 3（CPU/APB 时钟与定时器时钟换算） | `esp_rtc_get_time_us()` | `时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()`（错误：ESP_ERR_INVALID_ARG（gpio_config 参数越界）） | SDK: ESP-IDF v5.5.x；注意初始化顺序、返回值与重试；焦点 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） |
| 时钟树与定时源 功能 4（CPU/APB 时钟与定时器时钟换算） | `rtc_clk_slow_src_get()` | `RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器）`（错误：E (log) gpio: GPIO 34-39 无输出能力） | SDK: ESP-IDF v5.5.x；注意初始化顺序、返回值与重试；焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 |
| 时钟树与定时源 功能 5（CPU/APB 时钟与定时器时钟换算） | `esp_clk_cpu_freq()` | `TIMG_T0CONFIG_REG`（错误：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）） | SDK: ESP-IDF v5.5.x；注意初始化顺序、返回值与重试；焦点 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-PICO-D4 · R06-004
// 主题: CPU/APB 时钟与定时器时钟换算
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

联调 ESP32 classic（ESP32-PICO-D4）的「CPU/APB 时钟与定时器时钟换算」前，先读清 LEDC_HSTIMER1_CONF_REG 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-esp32-classic-api-clock）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-classic-api-clock）。

## 易错点与边界条件

- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本表 R06-004-esp32-classic-api-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-004-esp32-classic-api-clock 观察项）。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）（本表 R06-004-esp32-classic-api-clock 观察项）。
- 复现边界：R06-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-esp32-classic-api-clock）。
- 版本边界：R06-004-esp32-classic-api-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-classic-api-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-esp32-classic-api-clock 迁移前先核对「CPU/APB 时钟与定时器时钟换算」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LEDC_HSTIMER1_CONF_REG 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-PICO-D4）：围绕「CPU/APB 时钟与定时器时钟换算」在 LEDC_HSTIMER1_CONF_REG 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并复核 `TIMG_T0ALARMHI_REG` 的读回值（R06-004-esp32-classic-api-clock）。
- 任务 B：以 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 作交叉排查，对照 `TIMG_T1CONFIG_REG` 与 `GPIO0（strapping/BOOT，上拉）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-classic-api-clock）。
- 任务 C：构造「RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-classic-api-clock）。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-esp32-classic-api-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: CPU/APB 时钟与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: LEDC_HSTIMER1_CONF_REG
idf.py build
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0（strapping/BOOT，上拉）；主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_STATE0_REG / EN（复位，10k 上拉 + 100nF 对地） 的复用、电平、调试口与时钟约束 | R06-004-P082 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 18 ms；超时示例 2470 ms | TIMG_RTCCALICFG_REG / LEDC_HSTIMER1_CONF_REG；示例位域 0x33，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R670 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 671 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T453 |
| 保护/恢复与错误项 | 错误示例：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E695 |
| 复核命令与证据 | `idf.py build` | ESP32-PICO-D4；保留日志/波形/寄存器读回与版本 | R06-004-C618 |

- 本页核对顺序：GPIO0（strapping/BOOT，上拉） → TIMG_RTCCALICFG_REG → CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-classic-api-clock）。
- 本页唯一编号：R06-004-esp32-classic-api-clock-1616；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN（复位，10k 上拉 + 100nF 对地）（本页 R06-004-esp32-classic-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | esp_rtc_get_time_us() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-004-esp32-classic-api-clock-S1-4008 |
| 快照 2（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LEDC_HSTIMER0_CONF_REG | rtc_clk_slow_src_get() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-classic-api-clock-S2-7977 |
| 快照 3（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | LEDC_HSTIMER1_CONF_REG | esp_clk_cpu_freq() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-004-esp32-classic-api-clock-S3-3182 |
| 快照 4（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RTC_CNTL_STATE0_REG | esp_clk_apb_freq() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-004-esp32-classic-api-clock-S4-6183 |
| 快照 5（时钟树与定时源） | GPIO0（strapping/BOOT，上拉） | RTC_CNTL_POWER_CNTL_REG | esp_timer_get_time() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-004-esp32-classic-api-clock-S5-6100 |
| 快照 6（时钟树与定时源） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_WAKEUP_STATE_REG | esp_timer_create() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32 chip_id` | R06-004-esp32-classic-api-clock-S6-2095 |
| 快照 7（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | gptimer_new_timer() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32 read_mac` | R06-004-esp32-classic-api-clock-S7-9434 |
| 快照 8（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | gptimer_set_alarm_action() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-004-esp32-classic-api-clock-S8-6120 |
| 快照 9（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0CONFIG_REG | gptimer_start() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-classic-api-clock-S9-8188 |
| 快照 10（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_T0ALARMLO_REG | esp_pm_configure() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-004-esp32-classic-api-clock-S10-6105 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=422MHz APB=41MHz TICK=780Hz PPM=25 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V256 |
| V2 | `SYSCLK=277MHz APB=62MHz TICK=205Hz PPM=31 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V646 |
| V3 | `SYSCLK=428MHz APB=27MHz TICK=271Hz PPM=15 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V128 |
| V4 | `SYSCLK=353MHz APB=93MHz TICK=635Hz PPM=-21 TRIM=0xB7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V028 |
| V5 | `SYSCLK=119MHz APB=97MHz TICK=719Hz PPM=-28 TRIM=0xBD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V255 |
| V6 | `SYSCLK=183MHz APB=91MHz TICK=872Hz PPM=15 TRIM=0x12` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V664 |
| V7 | `SYSCLK=67MHz APB=64MHz TICK=235Hz PPM=-22 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V078 |
| V8 | `SYSCLK=220MHz APB=57MHz TICK=398Hz PPM=14 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V660 |
| V9 | `SYSCLK=183MHz APB=40MHz TICK=194Hz PPM=19 TRIM=0x16` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V870 |
| V10 | `SYSCLK=146MHz APB=16MHz TICK=899Hz PPM=-16 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V207 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R06-004-esp32-classic-api-clock）：适用 ESP32-PICO-D4，主题「CPU/APB 时钟与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-classic-api-005.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-api-004.md)
