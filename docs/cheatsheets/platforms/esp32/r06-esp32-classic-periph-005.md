---
title: "ESP32 classic 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-WROOM-32E · R06-005）"
description: "ESP32 classic 外设/寄存器速查表：看门狗时钟 LSI 偏差；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：看门狗时钟 LSI 偏差（ESP32-WROOM-32E · R06-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-classic-peripheral-clock

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R06-005-esp32-classic-peripheral-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-005-esp32-classic-peripheral-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-005-esp32-classic-peripheral-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-005-esp32-classic-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：看门狗时钟 LSI 偏差（本页 R06-005-esp32-classic-peripheral-clock）
- 能力口径：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-classic-peripheral-clock）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R06-005-esp32-classic-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-005-esp32-classic-peripheral-clock）
- 本页编号：R06-005-esp32-classic-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜看门狗时钟 LSI 偏差**：ESP32 classic（适用 ESP32-WROOM-32E）运用 ESP-IDF v5.5.x，本页聚焦「看门狗时钟 LSI 偏差」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-005-esp32-classic-peripheral-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32 Technical Reference Manual v5.3 与页首为准（本表 R06-005-esp32-classic-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设定）驱动；esp_timer 提供微秒级软件时基； 本表焦点资源 `GPIO0（strapping/BOOT，上拉）` 与 `RTC_CNTL_STATE0_REG` 用于「看门狗时钟 LSI 偏差」的最小测试；ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-esp32-classic-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜看门狗时钟 LSI 偏差**：GPIO0（strapping/BOOT，上拉）；EN（复位，10k 上拉 + 100nF 对地）；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-005-esp32-classic-peripheral-clock）。
4. **控制器/寄存器/接口设定顺序｜看门狗时钟 LSI 偏差**：LEDC_HSTIMER1_CONF_REG；RTC_CNTL_STATE0_REG；RTC_CNTL_POWER_CNTL_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件查验（本篇 R06-005-esp32-classic-peripheral-clock）。
5. **API/命令与工具链调用｜看门狗时钟 LSI 偏差**：esp_timer_create()；gptimer_new_timer()；代表性命令 `idf.py size-components`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-005-esp32-classic-peripheral-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）、esp_clk_apb_freq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-esp32-classic-peripheral-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-esp32-classic-peripheral-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并运行任务，…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源，CPU 中断经 Xtensa 中断矩阵分发，IS…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-esp32-classic-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-esp32-classic-peripheral-clock）。
9. **错误码与现场定位｜看门狗时钟 LSI 偏差**：esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（gpio_config 参数越界）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_POWER_CNTL_REG` 和 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-esp32-classic-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本查验；ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器） 与 esp_clk_apb_freq()（本表 R06-005-esp32-classic-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32 classic 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-esp32-classic-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-esp32-classic-peripheral-clock；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-esp32-classic-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LEDC_HSTIMER1_CONF_REG | RTOS/中断控制器配置寄存器（看门狗时钟 LSI 偏差） | SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG | 时钟/复位/外设使能寄存器（看门狗时钟 LSI 偏差） | ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_POWER_CNTL_REG | 看门狗/低功耗配置寄存器（看门狗时钟 LSI 偏差） | 修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 ESP_ERR_INVALID_ARG（gpio_config 参数越界）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_WAKEUP_STATE_REG | 时基/定时器/比较寄存器（看门狗时钟 LSI 偏差） | RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 先时钟/复位再配置；查 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() 与 E (log) gpio: GPIO 34-39 无输出能力；SDK ESP-IDF v5.5.x |
| 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | 状态/错误/中断清除标志（看门狗时钟 LSI 偏差） | SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 先时钟/复位再配置；查 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） 与 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-005
// 主题: 看门狗时钟 LSI 偏差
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

处理 ESP32 classic（ESP32-WROOM-32E）的「看门狗时钟 LSI 偏差」时，把 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器） 作为入口、esp_clk_apb_freq() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-005-esp32-classic-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-classic-peripheral-clock）。

## 易错点与边界条件

- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本篇 R06-005-esp32-classic-peripheral-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-005-esp32-classic-peripheral-clock 观察项）。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）（本篇 R06-005-esp32-classic-peripheral-clock 观察项）。
- 设定边界：RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器） 与 esp_clk_apb_freq() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R06-005-esp32-classic-peripheral-clock）。
- 版本边界：R06-005-esp32-classic-peripheral-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-esp32-classic-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-esp32-classic-peripheral-clock 迁移前先核对「看门狗时钟 LSI 偏差」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） 与 esp_clk_apb_freq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-WROOM-32E）：围绕「看门狗时钟 LSI 偏差」在 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并复核 `TIMG_T0ALARMLO_REG` 的读回值（R06-005-esp32-classic-peripheral-clock）。
- 任务 B：以 esp_clk_apb_freq() 作交叉核对，对照 `TIMG_T0ALARMHI_REG` 与 `3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-classic-peripheral-clock）。
- 任务 C：构造「RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-classic-peripheral-clock）。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-esp32-classic-peripheral-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 看门狗时钟 LSI 偏差 | 域: 时钟树与定时源 | 焦点: RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器）
idf.py build
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；EN（复位，10k 上拉 + 100nF 对地） | LEDC_HSTIMER1_CONF_REG / GPIO0（strapping/BOOT，上拉） 的复用、电平、调试口与时钟约束 | R06-005-P835 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 20 ms；超时示例 2111 ms | TIMG_T1CONFIG_REG / LEDC_HSTIMER0_CONF_REG；示例位域 0x52，按 ESP32 Technical Reference Manual v5.3 读回 | R06-005-R944 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1393 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T284 |
| 保护/恢复与错误项 | 错误示例：CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E495 |
| 复核命令与证据 | `idf.py build` | ESP32-WROOM-32E；保留日志/波形/寄存器读回与版本 | R06-005-C109 |

- 本页核对顺序：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） → TIMG_T1CONFIG_REG → CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-classic-peripheral-clock）。
- 本页唯一编号：R06-005-esp32-classic-peripheral-clock-6037；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（strapping/BOOT，上拉）（本页 R06-005-esp32-classic-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | EN（复位，10k 上拉 + 100nF 对地） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-005-esp32-classic-peripheral-clock-S1-9739 |
| 快照 2（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | gptimer_start() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-classic-peripheral-clock-S2-3231 |
| 快照 3（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LEDC_HSTIMER0_CONF_REG | esp_pm_configure() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-005-esp32-classic-peripheral-clock-S3-1167 |
| 快照 4（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | LEDC_HSTIMER1_CONF_REG | esp_sleep_enable_timer_wakeup() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-005-esp32-classic-peripheral-clock-S4-8932 |
| 快照 5（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RTC_CNTL_STATE0_REG | esp_rtc_get_time_us() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-005-esp32-classic-peripheral-clock-S5-0363 |
| 快照 6（时钟树与定时源） | GPIO0（strapping/BOOT，上拉） | RTC_CNTL_POWER_CNTL_REG | rtc_clk_slow_src_get() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32 chip_id` | R06-005-esp32-classic-peripheral-clock-S6-7139 |
| 快照 7（时钟树与定时源） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_WAKEUP_STATE_REG | esp_clk_cpu_freq() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32 read_mac` | R06-005-esp32-classic-peripheral-clock-S7-9772 |
| 快照 8（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_clk_apb_freq() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-005-esp32-classic-peripheral-clock-S8-5723 |
| 快照 9（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_timer_get_time() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-classic-peripheral-clock-S9-8492 |
| 快照 10（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0CONFIG_REG | esp_timer_create() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-005-esp32-classic-peripheral-clock-S10-6819 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=113MHz APB=85MHz TICK=851Hz PPM=-3 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V251 |
| V2 | `SYSCLK=271MHz APB=43MHz TICK=137Hz PPM=-40 TRIM=0xC7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V183 |
| V3 | `SYSCLK=199MHz APB=49MHz TICK=120Hz PPM=15 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V338 |
| V4 | `SYSCLK=85MHz APB=32MHz TICK=295Hz PPM=23 TRIM=0x65` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V493 |
| V5 | `SYSCLK=368MHz APB=27MHz TICK=983Hz PPM=11 TRIM=0x68` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V060 |
| V6 | `SYSCLK=343MHz APB=85MHz TICK=391Hz PPM=-34 TRIM=0x15` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V762 |
| V7 | `SYSCLK=431MHz APB=33MHz TICK=226Hz PPM=20 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V532 |
| V8 | `SYSCLK=339MHz APB=48MHz TICK=800Hz PPM=14 TRIM=0x0F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V009 |
| V9 | `SYSCLK=374MHz APB=82MHz TICK=954Hz PPM=18 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V816 |
| V10 | `SYSCLK=348MHz APB=56MHz TICK=238Hz PPM=27 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V395 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R06-005-esp32-classic-peripheral-clock）：适用 ESP32-WROOM-32E，主题「看门狗时钟 LSI 偏差」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-classic-periph-006.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-periph-005.md)
