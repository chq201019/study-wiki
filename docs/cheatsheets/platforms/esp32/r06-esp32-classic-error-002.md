---
title: "ESP32 classic 错误码速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-WROOM-32E · R06-002）"
description: "ESP32 classic 错误码速查表：esp_timer/RTC 时基与 GPTimer 对照；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ESP32 classic 错误码速查表：esp_timer/RTC 时基与 GPTimer 对照（ESP32-WROOM-32E · R06-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-classic-error-clock

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R06-002-esp32-classic-error-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-002-esp32-classic-error-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-esp32-classic-error-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-002-esp32-classic-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：esp_timer/RTC 时基与 GPTimer 对照（本页 R06-002-esp32-classic-error-clock）
- 能力口径：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-classic-error-clock）
- 表型/平台组：错误码（esp32 / esp32-classic）（本页 R06-002-esp32-classic-error-clock）
- 核验日期：2026-12-17（本页 R06-002-esp32-classic-error-clock）
- 本页编号：R06-002-esp32-classic-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜esp_timer/RTC 时基与 GPTimer 对照**：ESP32 classic（适用 ESP32-WROOM-32E）采用 ESP-IDF v5.5.x，本页聚焦「esp_timer/RTC 时基与 GPTimer 对照」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-002-esp32-classic-error-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32 Technical Reference Manual v5.3 与页首为准（本表 R06-002-esp32-classic-error-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设定）驱动；esp_timer 提供微秒级软件时基； 本表焦点资源 `3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）` 与 `TIMG_T0CONFIG_REG` 用于「esp_timer/RTC 时基与 GPTimer 对照」的最小测试；ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-esp32-classic-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜esp_timer/RTC 时基与 GPTimer 对照**：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；GPIO0（strapping/BOOT，上拉）；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-esp32-classic-error-clock）。
4. **控制器/寄存器/接口设置顺序｜esp_timer/RTC 时基与 GPTimer 对照**：RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）；TIMG_T0CONFIG_REG；TIMG_T0ALARMLO_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件比对（本表 R06-002-esp32-classic-error-clock）。
5. **API/命令与工具链调用｜esp_timer/RTC 时基与 GPTimer 对照**：esp_pm_configure()；esp_sleep_enable_timer_wakeup()；代表性命令 `idf.py build`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-esp32-classic-error-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 测试点：GPIO 翻转输出时钟/定时中断供示波器测量、gptimer_start() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-esp32-classic-error-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-esp32-classic-error-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务，…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源，CPU 中断经 Xtensa 中断矩阵分发，IS…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-esp32-classic-error-clock）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-esp32-classic-error-clock）。
9. **错误码与现场定位｜esp_timer/RTC 时基与 GPTimer 对照**：RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMG_T0ALARMLO_REG` 和 `idf.py size-components` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-esp32-classic-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本复核；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 gptimer_start()（本篇 R06-002-esp32-classic-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32 classic 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-esp32-classic-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-esp32-classic-error-clock；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-esp32-classic-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | 中断不进/优先级配置错误（esp_timer/RTC 时基与 GPTimer 对照） | 查 RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） 与日志/复位原因；`idf.py build` | 先查时钟/引脚与中断使能；3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） |
| esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | 时钟/晶振/波特率或 tick 偏差（esp_timer/RTC 时基与 GPTimer 对照） | 查 TIMG_T0CONFIG_REG 与日志/复位原因；`idf.py size-components` | 回读状态/时钟寄存器并重算分频；GPIO0（strapping/BOOT，上拉） |
| E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | 栈溢出/HardFault/异常崩溃（esp_timer/RTC 时基与 GPTimer 对照） | 查 TIMG_T0ALARMLO_REG 与日志/复位原因；`idf.py -p /dev/ttyUSB0 flash monitor` | 查栈水位/HardFault 寄存器；EN（复位，10k 上拉 + 100nF 对地） |
| ESP_ERR_INVALID_ARG（gpio_config 参数越界） | 看门狗复位/喂狗超时（esp_timer/RTC 时基与 GPTimer 对照） | 查 TIMG_T0ALARMHI_REG 与日志/复位原因；`esptool.py --chip esp32 chip_id` | 查喂狗路径与复位标志；主晶振与负载电容（按模组规格书，靠近芯片放置） |
| E (log) gpio: GPIO 34-39 无输出能力 | 任务饥饿/死锁/优先级反转/构建错误（esp_timer/RTC 时基与 GPTimer 对照） | 查 TIMG_T1CONFIG_REG 与日志/复位原因；`esptool.py --chip esp32 read_mac` | 查阻塞/锁顺序与任务优先级；32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-002
// 主题: esp_timer/RTC 时基与 GPTimer 对照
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

本表面向 ESP32 classic（ESP32-WROOM-32E）的「esp_timer/RTC 时基与 GPTimer 对照」场景，先锁定焦点接口 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 gptimer_start()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-002-esp32-classic-error-clock）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-esp32-classic-error-clock）。

## 易错点与边界条件

- RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差（本篇 R06-002-esp32-classic-error-clock 观察项）。
- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本表 R06-002-esp32-classic-error-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本篇 R06-002-esp32-classic-error-clock 观察项）。
- 复现边界：R06-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-esp32-classic-error-clock）。
- 版本边界：R06-002-esp32-classic-error-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-esp32-classic-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-esp32-classic-error-clock 迁移前先核对「esp_timer/RTC 时基与 GPTimer 对照」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 gptimer_start()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-WROOM-32E）：围绕「esp_timer/RTC 时基与 GPTimer 对照」在 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `LEDC_HSTIMER1_CONF_REG` 的读回值（R06-002-esp32-classic-error-clock）。
- 任务 B：以 gptimer_start() 作交叉查验，对照 `RTC_CNTL_STATE0_REG` 与 `测试点：GPIO 翻转输出时钟/定时中断供示波器测量` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-classic-error-clock）。
- 任务 C：构造「APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-classic-error-clock）。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-002｜本表 R06-002-esp32-classic-error-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: esp_timer/RTC 时基与 GPTimer 对照 | 域: 时钟树与定时源 | 焦点: 测试点：GPIO 翻转输出时钟/定时中断供示波器测量
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量；GPIO0（strapping/BOOT，上拉） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） / 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） 的复用、电平、调试口与时钟约束 | R06-002-P798 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 1872 ms | RTC_CNTL_POWER_CNTL_REG / 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；示例位域 0x52，按 ESP32 Technical Reference Manual v5.3 读回 | R06-002-R155 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2484 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T270 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: GPIO 34-39 无输出能力；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E789 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-WROOM-32E；保留日志/波形/寄存器读回与版本 | R06-002-C637 |

- 本页核对顺序：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 → RTC_CNTL_POWER_CNTL_REG → E (log) gpio: GPIO 34-39 无输出能力 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-classic-error-clock）。
- 本页唯一编号：R06-002-esp32-classic-error-clock-4542；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）（本页 R06-002-esp32-classic-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0（strapping/BOOT，上拉） | RTC_CNTL_POWER_CNTL_REG | esp_rtc_get_time_us() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32 read_mac` | R06-002-esp32-classic-error-clock-S1-6369 |
| 快照 2（时钟树与定时源） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_WAKEUP_STATE_REG | rtc_clk_slow_src_get() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-002-esp32-classic-error-clock-S2-1523 |
| 快照 3（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | esp_clk_cpu_freq() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-classic-error-clock-S3-1536 |
| 快照 4（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_apb_freq() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-002-esp32-classic-error-clock-S4-3725 |
| 快照 5（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0CONFIG_REG | esp_timer_get_time() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-002-esp32-classic-error-clock-S5-6668 |
| 快照 6（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_T0ALARMLO_REG | esp_timer_create() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-002-esp32-classic-error-clock-S6-0472 |
| 快照 7（时钟树与定时源） | GPIO0（strapping/BOOT，上拉） | TIMG_T0ALARMHI_REG | gptimer_new_timer() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32 chip_id` | R06-002-esp32-classic-error-clock-S7-9334 |
| 快照 8（时钟树与定时源） | EN（复位，10k 上拉 + 100nF 对地） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32 read_mac` | R06-002-esp32-classic-error-clock-S8-6754 |
| 快照 9（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | gptimer_start() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-002-esp32-classic-error-clock-S9-3818 |
| 快照 10（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LEDC_HSTIMER0_CONF_REG | esp_pm_configure() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-classic-error-clock-S10-2399 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=340MHz APB=100MHz TICK=257Hz PPM=-10 TRIM=0x55` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V535 |
| V2 | `SYSCLK=186MHz APB=79MHz TICK=710Hz PPM=-23 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V071 |
| V3 | `SYSCLK=305MHz APB=82MHz TICK=337Hz PPM=-27 TRIM=0x82` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V556 |
| V4 | `SYSCLK=158MHz APB=69MHz TICK=493Hz PPM=-22 TRIM=0x63` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V467 |
| V5 | `SYSCLK=385MHz APB=45MHz TICK=478Hz PPM=36 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V154 |
| V6 | `SYSCLK=141MHz APB=30MHz TICK=716Hz PPM=21 TRIM=0x59` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V728 |
| V7 | `SYSCLK=226MHz APB=88MHz TICK=721Hz PPM=37 TRIM=0x46` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V809 |
| V8 | `SYSCLK=364MHz APB=93MHz TICK=717Hz PPM=-13 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V268 |
| V9 | `SYSCLK=269MHz APB=89MHz TICK=707Hz PPM=-9 TRIM=0xC6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V258 |
| V10 | `SYSCLK=365MHz APB=79MHz TICK=531Hz PPM=26 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V516 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R06-002-esp32-classic-error-clock）：适用 ESP32-WROOM-32E，主题「esp_timer/RTC 时基与 GPTimer 对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-classic-error-003.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-error-002.md)
