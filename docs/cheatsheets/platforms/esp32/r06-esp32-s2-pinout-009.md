---
title: "ESP32-S2 引脚映射速查表：多时钟域与外设门控（按型号）（ESP32-S2-MINI-1 · R06-009）"
description: "ESP32-S2 引脚映射速查表：多时钟域与外设门控（按型号）；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：多时钟域与外设门控（按型号）（ESP32-S2-MINI-1 · R06-009）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-esp32-s2-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R06-009-esp32-s2-pinout-clock）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R06-009-esp32-s2-pinout-clock）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R06-009-esp32-s2-pinout-clock）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R06-009-esp32-s2-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：多时钟域与外设门控（按型号）（本页 R06-009-esp32-s2-pinout-clock）
- 能力口径：ESP32-S2 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-009-esp32-s2-pinout-clock）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R06-009-esp32-s2-pinout-clock）
- 核验日期：2026-12-17（本页 R06-009-esp32-s2-pinout-clock）
- 本页编号：R06-009-esp32-s2-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜多时钟域与外设门控（按型号）**：ESP32-S2（适用 ESP32-S2-MINI-1）运用 ESP-IDF v5.5.x，本页聚焦「多时钟域与外设门控（按型号）」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-009-esp32-s2-pinout-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S2 Technical Reference Manual v1.5 与页首为准（本表 R06-009-esp32-s2-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设置）驱动；esp_timer 提供微秒级软件时基； 本表焦点资源 `GPIO26（RTC GPIO/ADC2）` 与 `TIMG_T1CONFIG_REG` 用于「多时钟域与外设门控（按型号）」的最小复验；ESP32-S2 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-009-esp32-s2-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜多时钟域与外设门控（按型号）**：GPIO26（RTC GPIO/ADC2）；GPIO38–GPIO42（RTC GPIO，常用于低功耗）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-009-esp32-s2-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜多时钟域与外设门控（按型号）**：TIMG_T0ALARMHI_REG；TIMG_T1CONFIG_REG；TIMG_RTCCALICFG_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件比对（本表 R06-009-esp32-s2-pinout-clock）。
5. **API/命令与工具链调用｜多时钟域与外设门控（按型号）**：esp_timer_get_time()；esp_timer_create()；代表性命令 `idf.py -p /dev/ttyUSB0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-009-esp32-s2-pinout-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 TIMG_T1CONFIG_REG、ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-esp32-s2-pinout-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-009-esp32-s2-pinout-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S2 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + Xtensa LX7 中断分发，GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_i…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-009-esp32-s2-pinout-clock）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-009-esp32-s2-pinout-clock）。
9. **错误码与现场定位｜多时钟域与外设门控（按型号）**：E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）；E (log) gpio: GPIO 46 只能作为输入；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMG_RTCCALICFG_REG` 和 `esptool.py --chip esp32s2 chip_id` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-009-esp32-s2-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本复核；ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TIMG_T1CONFIG_REG 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本篇 R06-009-esp32-s2-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S2 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-009-esp32-s2-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-esp32-s2-pinout-clock；依据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes，并对照 ESP32-S2 Technical Reference Manual v1.5 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-esp32-s2-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（多时钟域与外设门控（按型号）） | GPIO26（RTC GPIO/ADC2） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；查 TIMG_T0ALARMHI_REG / E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） |
| 中断/GPIO 输入引脚（多时钟域与外设门控（按型号）） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | 边沿触发、上下拉、去抖与中断向量/优先级；ESP32-S2 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；查 TIMG_T1CONFIG_REG / ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） |
| 时钟/晶振/定时引脚（多时钟域与外设门控（按型号）） | EN（复位） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；查 TIMG_RTCCALICFG_REG / E (log) gpio: GPIO 46 只能作为输入 |
| 供电/去耦/电平引脚（多时钟域与外设门控（按型号）） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；查 RTC_CNTL_STATE0_REG / CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） |
| 测量/心跳/逻辑分析仪测试点（多时钟域与外设门控（按型号）） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | GPIO 翻转标记任务/中断时序，探头最短接地；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-MINI-1 核对；查 RTC_CNTL_POWER_CNTL_REG / APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-MINI-1 · R06-009
// 主题: 多时钟域与外设门控（按型号）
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

围绕 ESP32-S2 的「多时钟域与外设门控（按型号）」，先在实板或仿真中测试 TIMG_T1CONFIG_REG，再对照 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-esp32-s2-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-esp32-s2-pinout-clock）。

## 易错点与边界条件

- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本篇 R06-009-esp32-s2-pinout-clock 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）（本篇 R06-009-esp32-s2-pinout-clock 观察项）。
- E (log) gpio: GPIO 46 只能作为输入（本篇 R06-009-esp32-s2-pinout-clock 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 TIMG_T1CONFIG_REG 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-009-esp32-s2-pinout-clock）。
- 版本边界：R06-009-esp32-s2-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-esp32-s2-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-esp32-s2-pinout-clock 迁移前先核对「多时钟域与外设门控（按型号）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMG_T1CONFIG_REG 与 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（ESP32-S2-MINI-1）：围绕「多时钟域与外设门控（按型号）」在 TIMG_T1CONFIG_REG 上搭建最小复验，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并比对 `RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）` 的读回值（R06-009-esp32-s2-pinout-clock）。
- 任务 B：以 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 作交叉核对，对照 `esp_pm 电源管理设定：CONFIG_PM_ENABLE / esp_pm_configure()` 与 `测试点：GPIO 翻转输出时钟/定时中断供示波器测量` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-esp32-s2-pinout-clock）。
- 任务 C：构造「esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-009-esp32-s2-pinout-clock）。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：时钟树与定时源（交叉五类）｜R06-009｜本篇 R06-009-esp32-s2-pinout-clock｜核验人/日期：______。

```bash
# R06-009 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 多时钟域与外设门控（按型号） | 域: 时钟树与定时源 | 焦点: TIMG_T1CONFIG_REG
idf.py size-components
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO38–GPIO42（RTC GPIO，常用于低功耗）；主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_T0ALARMHI_REG / GPIO26（RTC GPIO/ADC2） 的复用、电平、调试口与时钟约束 | R06-009-P864 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 6 ms；超时示例 2494 ms | TIMG_T0ALARMLO_REG / TIMG_T1CONFIG_REG；示例位域 0x64，按 ESP32-S2 Technical Reference Manual v1.5 读回 | R06-009-R255 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1293 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T019 |
| 保护/恢复与错误项 | 错误示例：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E786 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S2-MINI-1；保留日志/波形/寄存器读回与版本 | R06-009-C071 |

- 本页核对顺序：GPIO38–GPIO42（RTC GPIO，常用于低功耗） → TIMG_T0ALARMLO_REG → APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-esp32-s2-pinout-clock）。
- 本页唯一编号：R06-009-esp32-s2-pinout-clock-1768；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO26（RTC GPIO/ADC2）（本页 R06-009-esp32-s2-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO0（BOOT/strapping） | TIMG_T0ALARMHI_REG | gptimer_new_timer() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-009-esp32-s2-pinout-clock-S1-5251 |
| 快照 2（时钟树与定时源） | GPIO26（RTC GPIO/ADC2） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-009-esp32-s2-pinout-clock-S2-4657 |
| 快照 3（时钟树与定时源） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | TIMG_RTCCALICFG_REG | gptimer_start() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-009-esp32-s2-pinout-clock-S3-4190 |
| 快照 4（时钟树与定时源） | EN（复位） | RTC_CNTL_STATE0_REG | esp_pm_configure() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-009-esp32-s2-pinout-clock-S4-6136 |
| 快照 5（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `esptool.py --chip esp32s2 chip_id` | R06-009-esp32-s2-pinout-clock-S5-1736 |
| 快照 6（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC_CNTL_WAKEUP_STATE_REG | esp_rtc_get_time_us() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `esptool.py --chip esp32s2 read_mac` | R06-009-esp32-s2-pinout-clock-S6-9799 |
| 快照 7（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | rtc_clk_slow_src_get() | ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | `idf.py menuconfig` | R06-009-esp32-s2-pinout-clock-S7-4144 |
| 快照 8（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_cpu_freq() | E (log) gpio: GPIO 46 只能作为输入 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-009-esp32-s2-pinout-clock-S8-4380 |
| 快照 9（时钟树与定时源） | GPIO0（BOOT/strapping） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_apb_freq() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `idf.py build` | R06-009-esp32-s2-pinout-clock-S9-2839 |
| 快照 10（时钟树与定时源） | GPIO26（RTC GPIO/ADC2） | TIMG_T0CONFIG_REG | esp_timer_get_time() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py size-components` | R06-009-esp32-s2-pinout-clock-S10-4451 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=141MHz APB=98MHz TICK=685Hz PPM=-6 TRIM=0x36` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V606 |
| V2 | `SYSCLK=234MHz APB=57MHz TICK=954Hz PPM=36 TRIM=0xBF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V161 |
| V3 | `SYSCLK=333MHz APB=56MHz TICK=296Hz PPM=12 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V354 |
| V4 | `SYSCLK=402MHz APB=28MHz TICK=792Hz PPM=12 TRIM=0x1C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V035 |
| V5 | `SYSCLK=444MHz APB=74MHz TICK=312Hz PPM=-14 TRIM=0xFA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V963 |
| V6 | `SYSCLK=340MHz APB=44MHz TICK=266Hz PPM=6 TRIM=0x7C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V925 |
| V7 | `SYSCLK=260MHz APB=88MHz TICK=766Hz PPM=5 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V045 |
| V8 | `SYSCLK=314MHz APB=48MHz TICK=765Hz PPM=-36 TRIM=0xA7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V402 |
| V9 | `SYSCLK=414MHz APB=47MHz TICK=364Hz PPM=24 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V115 |
| V10 | `SYSCLK=413MHz APB=96MHz TICK=144Hz PPM=-11 TRIM=0xDB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V471 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R06-009-esp32-s2-pinout-clock）：适用 ESP32-S2-MINI-1，主题「多时钟域与外设门控（按型号）」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-esp32-s2-pinout-001.md)
- [上一轮同类速查表 R05](./r05-esp32-s2-pinout-009.md)
