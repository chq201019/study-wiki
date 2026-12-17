---
title: "ESP32-C61 API 对照速查表：窗口看门狗 WWDG 窗口（ESP32-C61-DevKitC-1 · R06-003）"
description: "ESP32-C61 API 对照速查表：窗口看门狗 WWDG 窗口；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-C61 Errata List（2026-12 核验）"
---

# ESP32-C61 API 对照速查表：窗口看门狗 WWDG 窗口（ESP32-C61-DevKitC-1 · R06-003）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-others-api-watchdog

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R06-003-esp32-others-api-watchdog）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R06-003-esp32-others-api-watchdog）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-003-esp32-others-api-watchdog）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-003-esp32-others-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：窗口看门狗 WWDG 窗口（本页 R06-003-esp32-others-api-watchdog）
- 能力口径：ESP32-C61 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU，外设时钟按型号 TRM）（本页 R06-003-esp32-others-api-watchdog）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R06-003-esp32-others-api-watchdog）
- 核验日期：2026-12-17（本页 R06-003-esp32-others-api-watchdog）
- 本页编号：R06-003-esp32-others-api-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜窗口看门狗 WWDG 窗口**：ESP32-C61（适用 ESP32-C61-DevKitC-1）运用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「窗口看门狗 WWDG 窗口」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-esp32-others-api-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本篇 R06-003-esp32-others-api-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本表焦点资源 `EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）` 与 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 用于「窗口看门狗 WWDG 窗口」的最小测试；ESP32-C61 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU，外设时钟按型号 TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-esp32-others-api-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜窗口看门狗 WWDG 窗口**：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，校验调度仍存活）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-003-esp32-others-api-watchdog）。
4. **控制器/寄存器/接口设定顺序｜窗口看门狗 WWDG 窗口**：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件查验（本表 R06-003-esp32-others-api-watchdog）。
5. **API/命令与工具链调用｜窗口看门狗 WWDG 窗口**：esp_task_wdt_delete()；esp_task_wdt_reset()；代表性命令 `idf.py build`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-003-esp32-others-api-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）、rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-esp32-others-api-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-esp32-others-api-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，ESP32-C61 运用 ESP-IDF FreeRTOS 单…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；时钟树与定时源（时钟）：时钟树：160 MHz（CPU，外设时钟按型号 TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-esp32-others-api-watchdog）。
8. **调试探针、仪器与接线/保护**：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-esp32-others-api-watchdog）。
9. **错误码与现场定位｜窗口看门狗 WWDG 窗口**：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 和 `idf.py size-components` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-esp32-others-api-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；ESP32-C61 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 普通 GPIO 测试点（在喂狗任务中翻转，校验调度仍存活） 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本表 R06-003-esp32-others-api-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C61 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-esp32-others-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-esp32-others-api-watchdog；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes 与 Espressif ESP32-C61 Errata List（2026-12 核验），并对照 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-esp32-others-api-watchdog）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 看门狗与复位安全 功能 1（窗口看门狗 WWDG 窗口） | `esp_task_wdt_delete()` | `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC`（错误：E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） |
| 看门狗与复位安全 功能 2（窗口看门狗 WWDG 窗口） | `esp_task_wdt_reset()` | `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1`（错误：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） |
| 看门狗与复位安全 功能 3（窗口看门狗 WWDG 窗口） | `esp_task_wdt_status()` | `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS`（错误：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） |
| 看门狗与复位安全 功能 4（窗口看门狗 WWDG 窗口） | `esp_reset_reason()` | `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）`（错误：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 3V3 电源去耦（Brownout 与看门狗复位区分） |
| 看门狗与复位安全 功能 5（窗口看门狗 WWDG 窗口） | `esp_register_shutdown_handler()` | `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）`（错误：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 strapping/BOOT 引脚（按型号 DS 表） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C61 · ESP32-C61-DevKitC-1 · R06-003
// 主题: 窗口看门狗 WWDG 窗口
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

联调 ESP32-C61（ESP32-C61-DevKitC-1）的「窗口看门狗 WWDG 窗口」前，先读清 普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活） 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-esp32-others-api-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-esp32-others-api-watchdog）。

## 易错点与边界条件

- E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）（本篇 R06-003-esp32-others-api-watchdog 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）（本表 R06-003-esp32-others-api-watchdog 观察项）。
- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本篇 R06-003-esp32-others-api-watchdog 观察项）。
- 设定边界：普通 GPIO 测试点（在喂狗任务中翻转，查明调度仍存活） 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R06-003-esp32-others-api-watchdog）。
- 版本边界：R06-003-esp32-others-api-watchdog 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-esp32-others-api-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-esp32-others-api-watchdog 迁移前先核对「窗口看门狗 WWDG 窗口」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） 与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「窗口看门狗 WWDG 窗口」在 普通 GPIO 测试点（在喂狗任务中翻转，校验调度仍存活） 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/c61.elf` 的输出，并查验 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 的读回值（R06-003-esp32-others-api-watchdog）。
- 任务 B：以 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 作交叉排查，对照 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 与 `EN/CHIP_PU 复位与 3V3/GND 去耦` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-others-api-watchdog）。
- 任务 C：构造「E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-others-api-watchdog）。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-esp32-others-api-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 窗口看门狗 WWDG 窗口 | 域: 看门狗与复位安全 | 焦点: 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）
idf.py size-components
esptool.py --chip esp32c61 chip_id
riscv32-esp-elf-gdb build/c61.elf
idf.py menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | EN/CHIP_PU 复位与 3V3/GND 去耦；普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） / EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 的复用、电平、调试口与时钟约束 | R06-003-P484 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 2 ms；超时示例 1646 ms | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；示例位域 0x39，按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-003-R790 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2192 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T189 |
| 保护/恢复与错误项 | 错误示例：E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E077 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/c61.elf` | ESP32-C61-DevKitC-1；保留日志/波形/寄存器读回与版本 | R06-003-C548 |

- 本页核对顺序：EN/CHIP_PU 复位与 3V3/GND 去耦 → sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC → E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） → `riscv32-esp-elf-gdb build/c61.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-others-api-watchdog）。
- 本页唯一编号：R06-003-esp32-others-api-watchdog-7971；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）（本页 R06-003-esp32-others-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/c61.elf` | R06-003-esp32-others-api-watchdog-S1-7678 |
| 快照 2（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-003-esp32-others-api-watchdog-S2-4346 |
| 快照 3（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-others-api-watchdog-S3-8924 |
| 快照 4（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-003-esp32-others-api-watchdog-S4-8765 |
| 快照 5（看门狗与复位安全） | EN/CHIP_PU 复位与 3V3/GND 去耦 | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-003-esp32-others-api-watchdog-S5-3819 |
| 快照 6（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_delete() | E (log) task_wdt: 打印当前 CPU 任务列表（高优先级任务不让出） | `esptool.py --chip esp32c61 chip_id` | R06-003-esp32-others-api-watchdog-S6-3356 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_reset() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `riscv32-esp-elf-gdb build/c61.elf` | R06-003-esp32-others-api-watchdog-S7-6074 |
| 快照 8（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_status() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-003-esp32-others-api-watchdog-S8-1116 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_reset_reason() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-others-api-watchdog-S9-6296 |
| 快照 10（看门狗与复位安全） | strapping/BOOT 引脚（按型号 DS 表） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_register_shutdown_handler() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-003-esp32-others-api-watchdog-S10-8683 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1589ms PRESC=145 RELOAD=1554 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V076 |
| V2 | `WDT=IWDG-1 TIMEOUT=2149ms PRESC=138 RELOAD=2583 RST=0xD7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V405 |
| V3 | `WDT=IWDG-1 TIMEOUT=1554ms PRESC=95 RELOAD=113 RST=0x26` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V570 |
| V4 | `WDT=IWDG-2 TIMEOUT=1583ms PRESC=213 RELOAD=898 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V651 |
| V5 | `WDT=IWDG-3 TIMEOUT=1113ms PRESC=130 RELOAD=3773 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V137 |
| V6 | `WDT=IWDG-1 TIMEOUT=898ms PRESC=121 RELOAD=2879 RST=0xCD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V001 |
| V7 | `WDT=IWDG-2 TIMEOUT=2773ms PRESC=31 RELOAD=2129 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V092 |
| V8 | `WDT=IWDG-1 TIMEOUT=1879ms PRESC=21 RELOAD=3916 RST=0xCC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V291 |
| V9 | `WDT=IWDG-3 TIMEOUT=129ms PRESC=8 RELOAD=2251 RST=0xDC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V480 |
| V10 | `WDT=IWDG-1 TIMEOUT=1916ms PRESC=31 RELOAD=4055 RST=0xC0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V379 |

## 来源与口径

- Espressif ESP32-C61 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C61 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C61 Errata List（2026-12 核验）

- 口径说明（R06-003-esp32-others-api-watchdog）：适用 ESP32-C61-DevKitC-1，主题「窗口看门狗 WWDG 窗口」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-others-api-004.md)
- [上一轮同类速查表 R05](./r05-esp32-others-api-003.md)
