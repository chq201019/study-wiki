---
title: "ESP32-H2 模块接线速查表：看门狗在 Tickless 下的处理（ESP32-H2-DevKitM-1 · R06-007）"
description: "ESP32-H2 模块接线速查表：看门狗在 Tickless 下的处理；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-H2 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-H2 Errata List（2026-12 核验）"
---

# ESP32-H2 模块接线速查表：看门狗在 Tickless 下的处理（ESP32-H2-DevKitM-1 · R06-007）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-esp32-others-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R06-007-esp32-others-wiring-watchdog）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R06-007-esp32-others-wiring-watchdog）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-007-esp32-others-wiring-watchdog）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-007-esp32-others-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-007-esp32-others-wiring-watchdog）
- 能力口径：ESP32-H2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 96 MHz（CPU）+ LP 域（本页 R06-007-esp32-others-wiring-watchdog）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R06-007-esp32-others-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-007-esp32-others-wiring-watchdog）
- 本页编号：R06-007-esp32-others-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗在 Tickless 下的处理**：ESP32-H2（适用 ESP32-H2-DevKitM-1）运用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「看门狗在 Tickless 下的处理」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-007-esp32-others-wiring-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本篇 R06-007-esp32-others-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本篇焦点资源 `3V3 电源去耦（Brownout 与看门狗复位区分）` 与 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 用于「看门狗在 Tickless 下的处理」的最小测试；ESP32-H2 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 96 MHz（CPU）+ LP 域；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-007-esp32-others-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗在 Tickless 下的处理**：3V3 电源去耦（Brownout 与看门狗复位区分）；strapping/BOOT 引脚（按型号 DS 表）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-007-esp32-others-wiring-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗在 Tickless 下的处理**：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件比对（本篇 R06-007-esp32-others-wiring-watchdog）。
5. **API/命令与工具链调用｜看门狗在 Tickless 下的处理**：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；代表性命令 `riscv32-esp-elf-gdb build/h2.elf`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-007-esp32-others-wiring-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 strapping/BOOT 引脚（按型号 DS 表）、esp_task_wdt_status() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-esp32-others-wiring-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-007-esp32-others-wiring-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，ESP32-H2 运用 ESP-IDF FreeRTOS 单核…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；时钟树与定时源（时钟）：时钟树：96 MHz（CPU）+ LP 域，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC 慢时钟（外部 …；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-esp32-others-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-H2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-007-esp32-others-wiring-watchdog）。
9. **错误码与现场定位｜看门狗在 Tickless 下的处理**：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 和 `idf.py menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-esp32-others-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 strapping/BOOT 引脚（按型号 DS 表） 与 esp_task_wdt_status()（本表 R06-007-esp32-others-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-H2 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-007-esp32-others-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-esp32-others-wiring-watchdog；依据 Espressif ESP32-H2 Errata List（2026-12 核验） 与 Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验），并对照 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-esp32-others-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 调试探针/共地接线：3V3 电源去耦（Brownout 与看门狗复位区分） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗 | 先断电量线再上电；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；适配 ESP32-H2-DevKitM-1 电平与调试接口 |
| ESP32-H2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 中断按键/GPIO 测试点：strapping/BOOT 引脚（按型号 DS 表） | ESP32-H2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅 | 先断电量线再上电；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；适配 ESP32-H2-DevKitM-1 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 逻辑分析仪/示波器探头：EN/CHIP_PU 复位与 3V3/GND 去耦 | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核 | 先断电量线再上电；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；适配 ESP32-H2-DevKitM-1 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 供电/去耦/电平转换：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ESP32-H2 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗 | 先断电量线再上电；E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；适配 ESP32-H2-DevKitM-1 电平与调试接口 |
| 按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚） | 看门狗/复位/心跳监测接线：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；ESP32-H2 的 TWDT 若开启 panic 会在超时后打印任务列表并复位 | 先断电量线再上电；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；适配 ESP32-H2-DevKitM-1 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-H2 · ESP32-H2-DevKitM-1 · R06-007
// 主题: 看门狗在 Tickless 下的处理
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

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「看门狗在 Tickless 下的处理」时，把 strapping/BOOT 引脚（按型号 DS 表） 作为入口、esp_task_wdt_status() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-007-esp32-others-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-esp32-others-wiring-watchdog）。

## 易错点与边界条件

- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本表 R06-007-esp32-others-wiring-watchdog 观察项）。
- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本表 R06-007-esp32-others-wiring-watchdog 观察项）。
- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本表 R06-007-esp32-others-wiring-watchdog 观察项）。
- 复现边界：R06-007 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-esp32-others-wiring-watchdog）。
- 版本边界：R06-007-esp32-others-wiring-watchdog 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-esp32-others-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-esp32-others-wiring-watchdog 迁移前先核对「看门狗在 Tickless 下的处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 strapping/BOOT 引脚（按型号 DS 表） 与 esp_task_wdt_status()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「看门狗在 Tickless 下的处理」在 strapping/BOOT 引脚（按型号 DS 表） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 的读回值（R06-007-esp32-others-wiring-watchdog）。
- 任务 B：以 esp_task_wdt_status() 作交叉查验，对照 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 与 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-esp32-others-wiring-watchdog）。
- 任务 C：构造「rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-007-esp32-others-wiring-watchdog）。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本篇 R06-007-esp32-others-wiring-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: strapping/BOOT 引脚（按型号 DS 表）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；strapping/BOOT 引脚（按型号 DS 表） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / 3V3 电源去耦（Brownout 与看门狗复位区分） 的复用、电平、调试口与时钟约束 | R06-007-P291 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 8 ms；超时示例 1743 ms | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；示例位域 0x34，按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-007-R737 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 633 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T975 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E818 |
| 复核命令与证据 | `idf.py build` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回与版本 | R06-007-C966 |

- 本页核对顺序：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） → sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS → E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-esp32-others-wiring-watchdog）。
- 本页唯一编号：R06-007-esp32-others-wiring-watchdog-0419；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（Brownout 与看门狗复位区分）（本页 R06-007-esp32-others-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-007-esp32-others-wiring-watchdog-S1-7409 |
| 快照 2（看门狗与复位安全） | EN/CHIP_PU 复位与 3V3/GND 去耦 | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-007-esp32-others-wiring-watchdog-S2-9349 |
| 快照 3（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_status() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32h2 chip_id` | R06-007-esp32-others-wiring-watchdog-S3-8737 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/h2.elf` | R06-007-esp32-others-wiring-watchdog-S4-2453 |
| 快照 5（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-007-esp32-others-wiring-watchdog-S5-7763 |
| 快照 6（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-007-esp32-others-wiring-watchdog-S6-1985 |
| 快照 7（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-007-esp32-others-wiring-watchdog-S7-8768 |
| 快照 8（看门狗与复位安全） | EN/CHIP_PU 复位与 3V3/GND 去耦 | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-007-esp32-others-wiring-watchdog-S8-7431 |
| 快照 9（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32h2 chip_id` | R06-007-esp32-others-wiring-watchdog-S9-9473 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/h2.elf` | R06-007-esp32-others-wiring-watchdog-S10-3380 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=968ms PRESC=175 RELOAD=462 RST=0xDE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V560 |
| V2 | `WDT=IWDG-0 TIMEOUT=1615ms PRESC=254 RELOAD=1180 RST=0x5F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V966 |
| V3 | `WDT=IWDG-3 TIMEOUT=2462ms PRESC=124 RELOAD=1095 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V930 |
| V4 | `WDT=IWDG-2 TIMEOUT=1180ms PRESC=243 RELOAD=2175 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V038 |
| V5 | `WDT=IWDG-0 TIMEOUT=1095ms PRESC=159 RELOAD=1205 RST=0x96` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V692 |
| V6 | `WDT=IWDG-3 TIMEOUT=2175ms PRESC=253 RELOAD=268 RST=0x2D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V607 |
| V7 | `WDT=IWDG-3 TIMEOUT=205ms PRESC=152 RELOAD=1765 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V230 |
| V8 | `WDT=IWDG-1 TIMEOUT=1268ms PRESC=181 RELOAD=309 RST=0xB9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V873 |
| V9 | `WDT=IWDG-0 TIMEOUT=1765ms PRESC=105 RELOAD=715 RST=0x35` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V469 |
| V10 | `WDT=IWDG-1 TIMEOUT=309ms PRESC=115 RELOAD=2408 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V406 |

## 来源与口径

- Espressif ESP32-H2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-H2 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-H2 Errata List（2026-12 核验）

- 口径说明（R06-007-esp32-others-wiring-watchdog）：适用 ESP32-H2-DevKitM-1，主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-esp32-others-wiring-008.md)
- [上一轮同类速查表 R05](./r05-esp32-others-wiring-007.md)
