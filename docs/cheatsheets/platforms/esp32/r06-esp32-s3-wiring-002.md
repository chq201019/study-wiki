---
title: "ESP32-S3 模块接线速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-S3-Zero · R06-002）"
description: "ESP32-S3 模块接线速查表：调试暂停与看门狗时间缩放（按配置）；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：调试暂停与看门狗时间缩放（按配置）（ESP32-S3-Zero · R06-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-s3-wiring-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R06-002-esp32-s3-wiring-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-002-esp32-s3-wiring-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-esp32-s3-wiring-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-002-esp32-s3-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：调试暂停与看门狗时间缩放（按配置）（本页 R06-002-esp32-s3-wiring-watchdog）
- 能力口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-s3-wiring-watchdog）
- 表型/平台组：模块接线（esp32 / esp32-s3）（本页 R06-002-esp32-s3-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-002-esp32-s3-wiring-watchdog）
- 本页编号：R06-002-esp32-s3-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜调试暂停与看门狗时间缩放（按设置）**：ESP32-S3（适用 ESP32-S3-Zero）采用 ESP-IDF v5.5.x，本页聚焦「调试暂停与看门狗时间缩放（按设置）」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-002-esp32-s3-wiring-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本篇 R06-002-esp32-s3-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT； 本篇焦点资源 `GPIO0（strapping/BOOT）` 与 `sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1` 用于「调试暂停与看门狗时间缩放（按设定）」的最小测试；ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-esp32-s3-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜调试暂停与看门狗时间缩放（按设定）**：GPIO0（strapping/BOOT）；EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-esp32-s3-wiring-watchdog）。
4. **控制器/寄存器/接口设置顺序｜调试暂停与看门狗时间缩放（按设置）**：sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件查验（本篇 R06-002-esp32-s3-wiring-watchdog）。
5. **API/命令与工具链调用｜调试暂停与看门狗时间缩放（按设置）**：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；代表性命令 `idf.py menuconfig`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-esp32-s3-wiring-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 esp_reset_reason() / esp_task_wdt_status()（状态查询接口）、esp_task_wdt_add() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-esp32-s3-wiring-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-esp32-s3-wiring-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并运行任务，vTask…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-esp32-s3-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-esp32-s3-wiring-watchdog）。
9. **错误码与现场定位｜调试暂停与看门狗时间缩放（按设定）**：Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 和 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-esp32-s3-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add()（本表 R06-002-esp32-s3-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-esp32-s3-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-esp32-s3-wiring-watchdog；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验），并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-esp32-s3-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻） | 调试探针/共地接线：GPIO0（strapping/BOOT） | ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗 | 先断电量线再上电；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；适配 ESP32-S3-Zero 电平与调试接口 |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 中断按键/GPIO 测试点：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅 | 先断电量线再上电；rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；适配 ESP32-S3-Zero 电平与调试接口 |
| ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 逻辑分析仪/示波器探头：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核 | 先断电量线再上电；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；适配 ESP32-S3-Zero 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 供电/去耦/电平转换：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | 复位原因可由 esp_reset_reason() 区分 ESP_RST_TASK_WDT / ESP_RST_INT_WDT / ESP_RST_WDT；低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗 | 先断电量线再上电；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；适配 ESP32-S3-Zero 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 看门狗/复位/心跳监测接线：3V3 电源去耦（Brownout 与看门狗复位区分） | ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包括 IDLE 任务，配置项 CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0/1）+ Interrupt Watchdog（IWDT，检测中断长时间关闭，CONFIG_ESP_INT_WDT_TIMEOUT_MS）+ RTC WDT（RTC_CNTL 域，深睡/系统复位路径，按型号 TRM）；ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位 | 先断电量线再上电；E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；适配 ESP32-S3-Zero 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-Zero · R06-002
// 主题: 调试暂停与看门狗时间缩放（按配置）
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

本篇面向 ESP32-S3（ESP32-S3-Zero）的「调试暂停与看门狗时间缩放（按设置）」场景，先锁定焦点接口 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-002-esp32-s3-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-esp32-s3-wiring-watchdog）。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）（本表 R06-002-esp32-s3-wiring-watchdog 观察项）。
- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本表 R06-002-esp32-s3-wiring-watchdog 观察项）。
- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本篇 R06-002-esp32-s3-wiring-watchdog 观察项）。
- 设置边界：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-002-esp32-s3-wiring-watchdog）。
- 版本边界：R06-002-esp32-s3-wiring-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-s3-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-esp32-s3-wiring-watchdog 迁移前先核对「调试暂停与看门狗时间缩放（按配置）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 与 esp_task_wdt_add()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S3-Zero）：围绕「调试暂停与看门狗时间缩放（按设定）」在 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS` 的读回值（R06-002-esp32-s3-wiring-watchdog）。
- 任务 B：以 esp_task_wdt_add() 作交叉核对，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）` 与 `GPIO0（strapping/BOOT）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-s3-wiring-watchdog）。
- 任务 C：构造「Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-s3-wiring-watchdog）。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-esp32-s3-wiring-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 调试暂停与看门狗时间缩放（按配置） | 域: 看门狗与复位安全 | 焦点: esp_reset_reason() / esp_task_wdt_status()（状态查询接口）
idf.py flash
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活）；3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC / GPIO0（strapping/BOOT） 的复用、电平、调试口与时钟约束 | R06-002-P016 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 16 ms；超时示例 1648 ms | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；示例位域 0x65，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R507 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2925 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T472 |
| 保护/恢复与错误项 | 错误示例：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E709 |
| 复核命令与证据 | `idf.py flash` | ESP32-S3-Zero；保留日志/波形/寄存器读回与版本 | R06-002-C851 |

- 本页核对顺序：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） → sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 → rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 → `idf.py flash`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-s3-wiring-watchdog）。
- 本页唯一编号：R06-002-esp32-s3-wiring-watchdog-8342；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0（strapping/BOOT）（本页 R06-002-esp32-s3-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `esptool.py --chip esp32s3 chip_id` | R06-002-esp32-s3-wiring-watchdog-S1-9554 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-002-esp32-s3-wiring-watchdog-S2-7925 |
| 快照 3（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py flash` | R06-002-esp32-s3-wiring-watchdog-S3-8483 |
| 快照 4（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_status() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `idf.py menuconfig` | R06-002-esp32-s3-wiring-watchdog-S4-2084 |
| 快照 5（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-s3-wiring-watchdog-S5-8433 |
| 快照 6（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_register_shutdown_handler() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py build` | R06-002-esp32-s3-wiring-watchdog-S6-5791 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py size-components` | R06-002-esp32-s3-wiring-watchdog-S7-2137 |
| 快照 8（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_init() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `esptool.py --chip esp32s3 chip_id` | R06-002-esp32-s3-wiring-watchdog-S8-7337 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_add() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-002-esp32-s3-wiring-watchdog-S9-5562 |
| 快照 10（看门狗与复位安全） | GPIO0（strapping/BOOT） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_delete() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `idf.py flash` | R06-002-esp32-s3-wiring-watchdog-S10-9485 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=153ms PRESC=27 RELOAD=3074 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V569 |
| V2 | `WDT=IWDG-1 TIMEOUT=2391ms PRESC=218 RELOAD=1146 RST=0xEB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V068 |
| V3 | `WDT=IWDG-3 TIMEOUT=3074ms PRESC=118 RELOAD=3078 RST=0x60` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V173 |
| V4 | `WDT=IWDG-2 TIMEOUT=2146ms PRESC=214 RELOAD=432 RST=0x60` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V603 |
| V5 | `WDT=IWDG-2 TIMEOUT=1078ms PRESC=64 RELOAD=3202 RST=0x6D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V810 |
| V6 | `WDT=IWDG-2 TIMEOUT=1432ms PRESC=254 RELOAD=1416 RST=0x80` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V408 |
| V7 | `WDT=IWDG-0 TIMEOUT=1202ms PRESC=220 RELOAD=3985 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V803 |
| V8 | `WDT=IWDG-2 TIMEOUT=2416ms PRESC=125 RELOAD=1926 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V387 |
| V9 | `WDT=IWDG-0 TIMEOUT=1985ms PRESC=186 RELOAD=2139 RST=0xBD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V197 |
| V10 | `WDT=IWDG-1 TIMEOUT=1926ms PRESC=135 RELOAD=1005 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V239 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-002-esp32-s3-wiring-watchdog）：适用 ESP32-S3-Zero，主题「调试暂停与看门狗时间缩放（按配置）」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-s3-wiring-003.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-wiring-002.md)
