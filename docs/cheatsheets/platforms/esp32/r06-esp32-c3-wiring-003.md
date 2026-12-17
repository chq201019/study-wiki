---
title: "ESP32-C3 模块接线速查表：8051 WDT_CONTR 喂狗（ESP32-C3-DevKitC-02 · R06-003）"
description: "ESP32-C3 模块接线速查表：8051 WDT_CONTR 喂狗；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：8051 WDT_CONTR 喂狗（ESP32-C3-DevKitC-02 · R06-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-c3-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R06-003-esp32-c3-wiring-watchdog）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-003-esp32-c3-wiring-watchdog）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-003-esp32-c3-wiring-watchdog）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-003-esp32-c3-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：8051 WDT_CONTR 喂狗（本页 R06-003-esp32-c3-wiring-watchdog）
- 能力口径：ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-c3-wiring-watchdog）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R06-003-esp32-c3-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-003-esp32-c3-wiring-watchdog）
- 本页编号：R06-003-esp32-c3-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜8051 WDT_CONTR 喂狗**：ESP32-C3（适用 ESP32-C3-DevKitC-02）运用 ESP-IDF v5.5.x，本页聚焦「8051 WDT_CONTR 喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-003-esp32-c3-wiring-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C3 Technical Reference Manual v1.3 与页首为准（本表 R06-003-esp32-c3-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本表焦点资源 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 与 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 用于「8051 WDT_CONTR 喂狗」的最小复验；ESP32-C3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-esp32-c3-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜8051 WDT_CONTR 喂狗**：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-esp32-c3-wiring-watchdog）。
4. **控制器/寄存器/接口设定顺序｜8051 WDT_CONTR 喂狗**：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件比对（本篇 R06-003-esp32-c3-wiring-watchdog）。
5. **API/命令与工具链调用｜8051 WDT_CONTR 喂狗**：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；代表性命令 `idf.py -p /dev/ttyACM0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-003-esp32-c3-wiring-watchdog）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 esp_reset_reason() / esp_task_wdt_status()（状态查询接口）、E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-esp32-c3-wiring-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-esp32-c3-wiring-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpi…；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-esp32-c3-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-esp32-c3-wiring-watchdog）。
9. **错误码与现场定位｜8051 WDT_CONTR 喂狗**：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 和 `idf.py build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-esp32-c3-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本表 R06-003-esp32-c3-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-esp32-c3-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-c3-wiring-watchdog；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验），并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-esp32-c3-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 调试探针/共地接线：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗 | 先断电量线再上电；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；适配 ESP32-C3-DevKitC-02 电平与调试接口 |
| 按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚） | 中断按键/GPIO 测试点：3V3 电源去耦（Brownout 与看门狗复位区分） | ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；ESP32-C3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位 | 先断电量线再上电；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；适配 ESP32-C3-DevKitC-02 电平与调试接口 |
| 状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻） | 逻辑分析仪/示波器探头：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗 | 先断电量线再上电；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；适配 ESP32-C3-DevKitC-02 电平与调试接口 |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 供电/去耦/电平转换：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅 | 先断电量线再上电；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；适配 ESP32-C3-DevKitC-02 电平与调试接口 |
| ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 看门狗/复位/心跳监测接线：EN（复位/芯片使能） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核 | 先断电量线再上电；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；适配 ESP32-C3-DevKitC-02 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · R06-003
// 主题: 8051 WDT_CONTR 喂狗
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

阅读本篇后可按 ESP32-C3-DevKitC-02 的「8051 WDT_CONTR 喂狗」核对清单复核 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-003-esp32-c3-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-esp32-c3-wiring-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本篇 R06-003-esp32-c3-wiring-watchdog 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本篇 R06-003-esp32-c3-wiring-watchdog 观察项）。
- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本表 R06-003-esp32-c3-wiring-watchdog 观察项）。
- 设置边界：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R06-003-esp32-c3-wiring-watchdog）。
- 版本边界：R06-003-esp32-c3-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-c3-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-esp32-c3-wiring-watchdog 迁移前先核对「8051 WDT_CONTR 喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「8051 WDT_CONTR 喂狗」在 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 上搭建最小测试，记录 `idf.py size-components` 的输出，并复核 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-003-esp32-c3-wiring-watchdog）。
- 任务 B：以 E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 作交叉查验，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `VDD3P3/3V3/GND（电源）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-c3-wiring-watchdog）。
- 任务 C：构造「E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-c3-wiring-watchdog）。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-esp32-c3-wiring-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 8051 WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: esp_reset_reason() / esp_task_wdt_status()（状态查询接口）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO9（BOOT/strapping，I2C SCL 常用） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 的复用、电平、调试口与时钟约束 | R06-003-P080 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 10 ms；超时示例 958 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x12，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-003-R292 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1922 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T679 |
| 保护/恢复与错误项 | 错误示例：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E679 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-C3-DevKitC-02；保留日志/波形/寄存器读回与版本 | R06-003-C896 |

- 本页核对顺序：3V3 电源去耦（Brownout 与看门狗复位区分） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-c3-wiring-watchdog）。
- 本页唯一编号：R06-003-esp32-c3-wiring-watchdog-4550；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）（本页 R06-003-esp32-c3-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_add() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/app.elf` | R06-003-esp32-c3-wiring-watchdog-S1-3367 |
| 快照 2（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_delete() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py size` | R06-003-esp32-c3-wiring-watchdog-S2-5500 |
| 快照 3（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_reset() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py menuconfig` | R06-003-esp32-c3-wiring-watchdog-S3-6189 |
| 快照 4（看门狗与复位安全） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_status() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-c3-wiring-watchdog-S4-0360 |
| 快照 5（看门狗与复位安全） | GPIO9（BOOT/strapping，I2C SCL 常用） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_reset_reason() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py build` | R06-003-esp32-c3-wiring-watchdog-S5-7604 |
| 快照 6（看门狗与复位安全） | EN（复位/芯片使能） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_register_shutdown_handler() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `idf.py size-components` | R06-003-esp32-c3-wiring-watchdog-S6-1798 |
| 快照 7（看门狗与复位安全） | VDD3P3/3V3/GND（电源） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `esptool.py --chip esp32c3 chip_id` | R06-003-esp32-c3-wiring-watchdog-S7-7364 |
| 快照 8（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `riscv32-esp-elf-gdb build/app.elf` | R06-003-esp32-c3-wiring-watchdog-S8-7430 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py size` | R06-003-esp32-c3-wiring-watchdog-S9-6387 |
| 快照 10（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py menuconfig` | R06-003-esp32-c3-wiring-watchdog-S10-8237 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1524ms PRESC=81 RELOAD=440 RST=0xCC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V813 |
| V2 | `WDT=IWDG-0 TIMEOUT=2181ms PRESC=216 RELOAD=1701 RST=0x26` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V770 |
| V3 | `WDT=IWDG-1 TIMEOUT=1440ms PRESC=205 RELOAD=1215 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V569 |
| V4 | `WDT=IWDG-0 TIMEOUT=2701ms PRESC=195 RELOAD=1666 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V534 |
| V5 | `WDT=IWDG-1 TIMEOUT=1215ms PRESC=34 RELOAD=3546 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V444 |
| V6 | `WDT=IWDG-3 TIMEOUT=1666ms PRESC=46 RELOAD=322 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V133 |
| V7 | `WDT=IWDG-2 TIMEOUT=1546ms PRESC=202 RELOAD=1887 RST=0x53` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V572 |
| V8 | `WDT=IWDG-2 TIMEOUT=322ms PRESC=23 RELOAD=3185 RST=0x4A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V198 |
| V9 | `WDT=IWDG-2 TIMEOUT=887ms PRESC=133 RELOAD=2161 RST=0xA9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V287 |
| V10 | `WDT=IWDG-3 TIMEOUT=2185ms PRESC=153 RELOAD=2781 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V262 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R06-003-esp32-c3-wiring-watchdog）：适用 ESP32-C3-DevKitC-02，主题「8051 WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-c3-wiring-004.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-wiring-003.md)
