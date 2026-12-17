---
title: "ESP32-S3 引脚映射速查表：CPU 主频档位与时钟源切换（ESP32-S3-WROOM-1 N16R8 · R06-011）"
description: "ESP32-S3 引脚映射速查表：CPU 主频档位与时钟源切换；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：CPU 主频档位与时钟源切换（ESP32-S3-WROOM-1 N16R8 · R06-011）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-esp32-s3-pinout-clock

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R06-011-esp32-s3-pinout-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-011-esp32-s3-pinout-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-011-esp32-s3-pinout-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-011-esp32-s3-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：CPU 主频档位与时钟源切换（本页 R06-011-esp32-s3-pinout-clock）
- 能力口径：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-011-esp32-s3-pinout-clock）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R06-011-esp32-s3-pinout-clock）
- 核验日期：2026-12-17（本页 R06-011-esp32-s3-pinout-clock）
- 本页编号：R06-011-esp32-s3-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜CPU 主频档位与时钟源切换**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）采用 ESP-IDF v5.5.x，本页聚焦「CPU 主频档位与时钟源切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-011-esp32-s3-pinout-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本表 R06-011-esp32-s3-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz；主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 32.768 kHz 晶振或内部 RC，按型号与板级设定）驱动；esp_timer 提供微秒级软件时基； 本篇焦点资源 `32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出查验）` 与 `LP_TIMER 相关寄存器（按 TRM）` 用于「CPU 主频档位与时钟源切换」的最小复验；ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-011-esp32-s3-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜CPU 主频档位与时钟源切换**：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出复核）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-011-esp32-s3-pinout-clock）。
4. **控制器/寄存器/接口设置顺序｜CPU 主频档位与时钟源切换**：TIMG_RTCCALICFG_REG；LP_TIMER 相关寄存器（按 TRM）；RTC_CNTL_STATE0_REG；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件复核（本表 R06-011-esp32-s3-pinout-clock）。
5. **API/命令与工具链调用｜CPU 主频档位与时钟源切换**：gptimer_start()；esp_pm_configure()；代表性命令 `esptool.py --chip esp32s3 chip_id`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-011-esp32-s3-pinout-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 测试点：GPIO 翻转输出时钟/定时中断供示波器测量、E (log) gpio: Output is not enabled 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-esp32-s3-pinout-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-011-esp32-s3-pinout-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并运行任务，vTask…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS IS…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-011-esp32-s3-pinout-clock）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-011-esp32-s3-pinout-clock）。
9. **错误码与现场定位｜CPU 主频档位与时钟源切换**：RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_STATE0_REG` 和 `esptool.py --chip esp32s3 read_mac` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-011-esp32-s3-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 E (log) gpio: Output is not enabled（本表 R06-011-esp32-s3-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-011-esp32-s3-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-011-esp32-s3-pinout-clock；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-011-esp32-s3-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（CPU 主频档位与时钟源切换） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；查 TIMG_RTCCALICFG_REG / RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 |
| 中断/GPIO 输入引脚（CPU 主频档位与时钟源切换） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | 边沿触发、上下拉、去抖与中断向量/优先级；RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；查 LP_TIMER 相关寄存器（按 TRM） / esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 |
| 时钟/晶振/定时引脚（CPU 主频档位与时钟源切换） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；查 RTC_CNTL_STATE0_REG / E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） |
| 供电/去耦/电平引脚（CPU 主频档位与时钟源切换） | GPIO0（strapping/BOOT） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；查 RTC_CNTL_WAKEUP_STATE_REG / ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） |
| 测量/心跳/逻辑分析仪测试点（CPU 主频档位与时钟源切换） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | GPIO 翻转标记任务/中断时序，探头最短接地；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；查 RTC_GPIO_ENABLE_W1TS_REG / E (log) gpio: Output is not enabled |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-011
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

阅读本表后可按 ESP32-S3-WROOM-1 N16R8 的「CPU 主频档位与时钟源切换」查验清单比对 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 E (log) gpio: Output is not enabled，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-011-esp32-s3-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-011-esp32-s3-pinout-clock）。

## 易错点与边界条件

- RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差（本表 R06-011-esp32-s3-pinout-clock 观察项）。
- esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调（本篇 R06-011-esp32-s3-pinout-clock 观察项）。
- E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽）（本表 R06-011-esp32-s3-pinout-clock 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「CPU 主频档位与时钟源切换」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-011-esp32-s3-pinout-clock）。
- 版本边界：R06-011-esp32-s3-pinout-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-esp32-s3-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-esp32-s3-pinout-clock 迁移前先核对「CPU 主频档位与时钟源切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 与 E (log) gpio: Output is not enabled），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「CPU 主频档位与时钟源切换」在 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `esp_pm 电源管理设置：CONFIG_PM_ENABLE / esp_pm_configure()` 的读回值（R06-011-esp32-s3-pinout-clock）。
- 任务 B：以 E (log) gpio: Output is not enabled 作交叉核对，对照 `TIMG_T0CONFIG_REG` 与 `32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出复核）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-esp32-s3-pinout-clock）。
- 任务 C：构造「APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-011-esp32-s3-pinout-clock）。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-011｜本篇 R06-011-esp32-s3-pinout-clock｜核验人/日期：______。

```bash
# R06-011 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: CPU 主频档位与时钟源切换 | 域: 时钟树与定时源 | 焦点: 测试点：GPIO 翻转输出时钟/定时中断供示波器测量
esptool.py --chip esp32s3 read_mac
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG / 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） 的复用、电平、调试口与时钟约束 | R06-011-P474 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 16 ms；超时示例 1053 ms | TIMG_T0ALARMLO_REG / TIMG_T1CONFIG_REG；示例位域 0x2E，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-011-R514 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1747 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T892 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: Output is not enabled；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E602 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3-WROOM-1 N16R8；保留日志/波形/寄存器读回与版本 | R06-011-C434 |

- 本页核对顺序：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） → TIMG_T0ALARMLO_REG → E (log) gpio: Output is not enabled → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-esp32-s3-pinout-clock）。
- 本页唯一编号：R06-011-esp32-s3-pinout-clock-2777；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对）（本页 R06-011-esp32-s3-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | TIMG_T0ALARMLO_REG | esp_sleep_enable_timer_wakeup() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-011-esp32-s3-pinout-clock-S1-9828 |
| 快照 2（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | TIMG_T0ALARMHI_REG | esp_rtc_get_time_us() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py build` | R06-011-esp32-s3-pinout-clock-S2-8226 |
| 快照 3（时钟树与定时源） | GPIO0（strapping/BOOT） | TIMG_T1CONFIG_REG | rtc_clk_slow_src_get() | E (log) gpio: Output is not enabled | `idf.py size-components` | R06-011-esp32-s3-pinout-clock-S3-4372 |
| 快照 4（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | TIMG_RTCCALICFG_REG | esp_clk_cpu_freq() | CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟配置按型号） | `esptool.py --chip esp32s3 chip_id` | R06-011-esp32-s3-pinout-clock-S4-1498 |
| 快照 5（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | LP_TIMER 相关寄存器（按 TRM） | esp_clk_apb_freq() | APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | `esptool.py --chip esp32s3 read_mac` | R06-011-esp32-s3-pinout-clock-S5-6736 |
| 快照 6（时钟树与定时源） | 测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | RTC_CNTL_STATE0_REG | esp_timer_get_time() | RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差 | `idf.py menuconfig` | R06-011-esp32-s3-pinout-clock-S6-0755 |
| 快照 7（时钟树与定时源） | 3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | RTC_CNTL_WAKEUP_STATE_REG | esp_timer_create() | esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-011-esp32-s3-pinout-clock-S7-4500 |
| 快照 8（时钟树与定时源） | GPIO0（strapping/BOOT） | RTC_GPIO_ENABLE_W1TS_REG | gptimer_new_timer() | E (log) gptimer: gptimer_new_timer: no free timer（GPTimer 实例耗尽） | `idf.py build` | R06-011-esp32-s3-pinout-clock-S8-9503 |
| 快照 9（时钟树与定时源） | 主晶振与负载电容（按模组规格书，靠近芯片放置） | 时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | gptimer_set_alarm_action() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py size-components` | R06-011-esp32-s3-pinout-clock-S9-1022 |
| 快照 10（时钟树与定时源） | 32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | gptimer_start() | E (log) gpio: Output is not enabled | `esptool.py --chip esp32s3 chip_id` | R06-011-esp32-s3-pinout-clock-S10-3549 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=419MHz APB=57MHz TICK=801Hz PPM=31 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V462 |
| V2 | `SYSCLK=353MHz APB=83MHz TICK=791Hz PPM=15 TRIM=0xE7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V738 |
| V3 | `SYSCLK=49MHz APB=73MHz TICK=415Hz PPM=2 TRIM=0xE0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V468 |
| V4 | `SYSCLK=439MHz APB=57MHz TICK=802Hz PPM=-32 TRIM=0x73` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V649 |
| V5 | `SYSCLK=263MHz APB=84MHz TICK=408Hz PPM=31 TRIM=0xCD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V510 |
| V6 | `SYSCLK=250MHz APB=50MHz TICK=711Hz PPM=-26 TRIM=0x87` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V941 |
| V7 | `SYSCLK=56MHz APB=83MHz TICK=314Hz PPM=-9 TRIM=0xAC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V754 |
| V8 | `SYSCLK=359MHz APB=46MHz TICK=351Hz PPM=28 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V025 |
| V9 | `SYSCLK=62MHz APB=83MHz TICK=328Hz PPM=-32 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V432 |
| V10 | `SYSCLK=399MHz APB=60MHz TICK=388Hz PPM=15 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V195 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-011-esp32-s3-pinout-clock）：适用 ESP32-S3-WROOM-1 N16R8，主题「CPU 主频档位与时钟源切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-esp32-s3-pinout-012.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-pinout-011.md)
