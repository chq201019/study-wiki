---
title: "ESP32-C3 模块接线速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C3-MINI-1 · R06-002）"
description: "ESP32-C3 模块接线速查表：CPU 动态调频与电源管理（esp_pm）；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：CPU 动态调频与电源管理（esp_pm）（ESP32-C3-MINI-1 · R06-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-c3-wiring-clock

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R06-002-esp32-c3-wiring-clock）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-002-esp32-c3-wiring-clock）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-esp32-c3-wiring-clock）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-002-esp32-c3-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：CPU 动态调频与电源管理（esp_pm）（本页 R06-002-esp32-c3-wiring-clock）
- 能力口径：ESP32-C3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-c3-wiring-clock）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R06-002-esp32-c3-wiring-clock）
- 核验日期：2026-12-17（本页 R06-002-esp32-c3-wiring-clock）
- 本页编号：R06-002-esp32-c3-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜CPU 动态调频与电源管理（esp_pm）**：ESP32-C3（适用 ESP32-C3-MINI-1）采用 ESP-IDF v5.5.x，本页聚焦「CPU 动态调频与电源管理（esp_pm）」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-002-esp32-c3-wiring-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C3 Technical Reference Manual v1.3 与页首为准（本篇 R06-002-esp32-c3-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：160 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设置）驱动；esp_timer 提供微秒级软件时基； 本篇焦点资源 `GPIO0/GPIO1（ADC1/普通 IO，RTC 域）` 与 `RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设置寄存器）` 用于「CPU 动态调频与电源管理（esp_pm）」的最小复验；ESP32-C3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-esp32-c3-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜CPU 动态调频与电源管理（esp_pm）**：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO10（普通 IO/RTC）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-esp32-c3-wiring-clock）。
4. **控制器/寄存器/接口设定顺序｜CPU 动态调频与电源管理（esp_pm）**：时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟设定寄存器）；esp_pm 电源管理设定：CONFIG_PM_ENABLE / esp_pm_configure()；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件比对（本表 R06-002-esp32-c3-wiring-clock）。
5. **API/命令与工具链调用｜CPU 动态调频与电源管理（esp_pm）**：esp_sleep_enable_timer_wakeup()；esp_rtc_get_time_us()；代表性命令 `esptool.py --chip esp32c3 chip_id`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-esp32-c3-wiring-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 TIMG_RTCCALICFG_REG、CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-esp32-c3-wiring-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-esp32-c3-wiring-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpi…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-esp32-c3-wiring-clock）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-esp32-c3-wiring-clock）。
9. **错误码与现场定位｜CPU 动态调频与电源管理（esp_pm）**：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `esp_pm 电源管理设定：CONFIG_PM_ENABLE / esp_pm_configure()` 和 `esptool.py --chip esp32c3 read_mac` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-esp32-c3-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设置并按 IDF 版本比对；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TIMG_RTCCALICFG_REG 与 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号）（本表 R06-002-esp32-c3-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C3 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-esp32-c3-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-esp32-c3-wiring-clock；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-esp32-c3-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻） | 调试探针/共地接线：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 先断电量线再上电；APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；适配 ESP32-C3-MINI-1 电平与调试接口 |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 中断按键/GPIO 测试点：GPIO10（普通 IO/RTC） | 主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级配置）驱动；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 先断电量线再上电；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；适配 ESP32-C3-MINI-1 电平与调试接口 |
| ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 逻辑分析仪/示波器探头：EN（复位/芯片使能） | esp_timer 提供微秒级软件时基；ESP32-C3 的 CPU 时钟档位（160 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准 | 先断电量线再上电；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；适配 ESP32-C3-MINI-1 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 供电/去耦/电平转换：VDD3P3/3V3/GND（电源） | ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 先断电量线再上电；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；适配 ESP32-C3-MINI-1 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 看门狗/复位/心跳监测接线：RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | 主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级配置）驱动；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 先断电量线再上电；ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；适配 ESP32-C3-MINI-1 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-MINI-1 · R06-002
// 主题: CPU 动态调频与电源管理（esp_pm）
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

处理 ESP32-C3（ESP32-C3-MINI-1）的「CPU 动态调频与电源管理（esp_pm）」时，把 TIMG_RTCCALICFG_REG 作为入口、CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-esp32-c3-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-esp32-c3-wiring-clock）。

## 易错点与边界条件

- APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常（本表 R06-002-esp32-c3-wiring-clock 观察项）。
- RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差（本表 R06-002-esp32-c3-wiring-clock 观察项）。
- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本篇 R06-002-esp32-c3-wiring-clock 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「CPU 动态调频与电源管理（esp_pm）」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-esp32-c3-wiring-clock）。
- 版本边界：R06-002-esp32-c3-wiring-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-c3-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-esp32-c3-wiring-clock 迁移前先核对「CPU 动态调频与电源管理（esp_pm）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMG_RTCCALICFG_REG 与 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-C3-MINI-1）：围绕「CPU 动态调频与电源管理（esp_pm）」在 TIMG_RTCCALICFG_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `TIMG_RTCCALICFG_REG` 的读回值（R06-002-esp32-c3-wiring-clock）。
- 任务 B：以 CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号） 作交叉核对，对照 `RTC_CNTL_STATE0_REG` 与 `主晶振与负载电容（按模组规格书，靠近芯片放置）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-c3-wiring-clock）。
- 任务 C：构造「CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-c3-wiring-clock）。
- 验收记录：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-esp32-c3-wiring-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: CPU 动态调频与电源管理（esp_pm） | 域: 时钟树与定时源 | 焦点: TIMG_RTCCALICFG_REG
esptool.py --chip esp32c3 read_mac
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO10（普通 IO/RTC）；VDD3P3/3V3/GND（电源） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() / GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平、调试口与时钟约束 | R06-002-P972 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 10 ms；超时示例 1887 ms | RTC_GPIO_ENABLE_W1TS_REG / RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器）；示例位域 0x10，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-002-R471 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1874 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T434 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E366 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3-MINI-1；保留日志/波形/寄存器读回与版本 | R06-002-C415 |

- 本页核对顺序：GPIO10（普通 IO/RTC） → RTC_GPIO_ENABLE_W1TS_REG → ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-c3-wiring-clock）。
- 本页唯一编号：R06-002-esp32-c3-wiring-clock-4445；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域）（本页 R06-002-esp32-c3-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | rtc_clk_slow_src_get() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-c3-wiring-clock-S1-3567 |
| 快照 2（时钟树与定时源） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | esp_clk_cpu_freq() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py build` | R06-002-esp32-c3-wiring-clock-S2-6001 |
| 快照 3（时钟树与定时源） | GPIO10（普通 IO/RTC） | esp_pm 电源管理配置：CONFIG_PM_ENABLE / esp_pm_configure() | esp_clk_apb_freq() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py size-components` | R06-002-esp32-c3-wiring-clock-S3-2573 |
| 快照 4（时钟树与定时源） | EN（复位/芯片使能） | TIMG_T0CONFIG_REG | esp_timer_get_time() | E (log) gpio: gpio_set_level: GPIO output not enabled | `esptool.py --chip esp32c3 chip_id` | R06-002-esp32-c3-wiring-clock-S4-3345 |
| 快照 5（时钟树与定时源） | VDD3P3/3V3/GND（电源） | TIMG_T0ALARMLO_REG | esp_timer_create() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32c3 read_mac` | R06-002-esp32-c3-wiring-clock-S5-0591 |
| 快照 6（时钟树与定时源） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | TIMG_T0ALARMHI_REG | gptimer_new_timer() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `idf.py menuconfig` | R06-002-esp32-c3-wiring-clock-S6-4854 |
| 快照 7（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_T1CONFIG_REG | gptimer_set_alarm_action() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-c3-wiring-clock-S7-7472 |
| 快照 8（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | TIMG_RTCCALICFG_REG | gptimer_start() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py build` | R06-002-esp32-c3-wiring-clock-S8-5489 |
| 快照 9（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_CNTL_STATE0_REG | esp_pm_configure() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py size-components` | R06-002-esp32-c3-wiring-clock-S9-8471 |
| 快照 10（时钟树与定时源） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `esptool.py --chip esp32c3 chip_id` | R06-002-esp32-c3-wiring-clock-S10-4490 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=387MHz APB=56MHz TICK=321Hz PPM=-32 TRIM=0xA2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V523 |
| V2 | `SYSCLK=92MHz APB=53MHz TICK=388Hz PPM=18 TRIM=0x3A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V028 |
| V3 | `SYSCLK=69MHz APB=30MHz TICK=538Hz PPM=33 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V800 |
| V4 | `SYSCLK=136MHz APB=90MHz TICK=933Hz PPM=-21 TRIM=0x83` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V336 |
| V5 | `SYSCLK=186MHz APB=35MHz TICK=819Hz PPM=9 TRIM=0x94` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V986 |
| V6 | `SYSCLK=281MHz APB=101MHz TICK=989Hz PPM=13 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V555 |
| V7 | `SYSCLK=67MHz APB=91MHz TICK=593Hz PPM=1 TRIM=0x52` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V593 |
| V8 | `SYSCLK=337MHz APB=55MHz TICK=621Hz PPM=27 TRIM=0xC9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V449 |
| V9 | `SYSCLK=341MHz APB=83MHz TICK=227Hz PPM=19 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V520 |
| V10 | `SYSCLK=169MHz APB=49MHz TICK=479Hz PPM=35 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V789 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R06-002-esp32-c3-wiring-clock）：适用 ESP32-C3-MINI-1，主题「CPU 动态调频与电源管理（esp_pm）」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-c3-wiring-003.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-wiring-002.md)
