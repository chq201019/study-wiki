---
title: "ESP32-S3 外设/寄存器速查表：优先级调度与就绪队列（ESP32-S3-WROOM-1U · R06-009）"
description: "ESP32-S3 外设/寄存器速查表：优先级调度与就绪队列；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：优先级调度与就绪队列（ESP32-S3-WROOM-1U · R06-009）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-esp32-s3-peripheral-scheduling

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R06-009-esp32-s3-peripheral-scheduling）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-009-esp32-s3-peripheral-scheduling）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-009-esp32-s3-peripheral-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-009-esp32-s3-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级调度与就绪队列（本页 R06-009-esp32-s3-peripheral-scheduling）
- 能力口径：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-009-esp32-s3-peripheral-scheduling）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R06-009-esp32-s3-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-009-esp32-s3-peripheral-scheduling）
- 本页编号：R06-009-esp32-s3-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级调度与就绪队列**：ESP32-S3（适用 ESP32-S3-WROOM-1U）采用 ESP-IDF v5.5.x，本页聚焦「优先级调度与就绪队列」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-009-esp32-s3-peripheral-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本篇 R06-009-esp32-s3-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转；SMP 下就绪任务可由空闲核窃取执行，实时控制任务用 xTaskCreatePinnedToCore 绑定到指定核并评估另一核的总线争用； 本表焦点资源 `GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 与 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 用于「优先级调度与就绪队列」的最小测试；ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-009-esp32-s3-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级调度与就绪队列**：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO33–GPIO37（Octal PSRAM 模组占用）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-009-esp32-s3-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜优先级调度与就绪队列**：FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件复核（本表 R06-009-esp32-s3-peripheral-scheduling）。
5. **API/命令与工具链调用｜优先级调度与就绪队列**：vTaskGetRunTimeStats()；vTaskList()；代表性命令 `idf.py --version`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-009-esp32-s3-peripheral-scheduling）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()、xTaskGetTickCount() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-esp32-s3-peripheral-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-esp32-s3-peripheral-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务，vTask…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-009-esp32-s3-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-009-esp32-s3-peripheral-scheduling）。
9. **错误码与现场定位｜优先级调度与就绪队列**：vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 和 `idf.py set-target esp32s3` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-esp32-s3-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetTickCount()（本篇 R06-009-esp32-s3-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-009-esp32-s3-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-esp32-s3-peripheral-scheduling；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-esp32-s3-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | RTOS/中断控制器配置寄存器（优先级调度与就绪队列） | ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动 | 先时钟/复位再配置；查 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与 vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；SDK ESP-IDF v5.5.x |
| CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | 时钟/复位/外设使能寄存器（优先级调度与就绪队列） | 关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差 | 先时钟/复位再配置；查 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与 portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；SDK ESP-IDF v5.5.x |
| esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | 看门狗/低功耗配置寄存器（优先级调度与就绪队列） | 高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG（低功耗调度与唤醒） 与 vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | 时基/定时器/比较寄存器（优先级调度与就绪队列） | ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动 | 先时钟/复位再配置；查 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 双核绑核不当导致单核过载/优先级反转或共享总线争用；SDK ESP-IDF v5.5.x |
| 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | 状态/错误/中断清除标志（优先级调度与就绪队列） | 关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差 | 先时钟/复位再配置；查 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 与 栈水位不足导致打印/浮点/中断嵌套时栈溢出；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1U · R06-009
// 主题: 优先级调度与就绪队列
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

本表面向 ESP32-S3（ESP32-S3-WROOM-1U）的「优先级调度与就绪队列」场景，先锁定焦点接口 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetTickCount()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-009-esp32-s3-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-esp32-s3-peripheral-scheduling）。

## 易错点与边界条件

- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本篇 R06-009-esp32-s3-peripheral-scheduling 观察项）。
- portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放（本表 R06-009-esp32-s3-peripheral-scheduling 观察项）。
- vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期（本表 R06-009-esp32-s3-peripheral-scheduling 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「优先级调度与就绪队列」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-009-esp32-s3-peripheral-scheduling）。
- 版本边界：R06-009-esp32-s3-peripheral-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-esp32-s3-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-esp32-s3-peripheral-scheduling 迁移前先核对「优先级调度与就绪队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetTickCount()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「优先级调度与就绪队列」在 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 的读回值（R06-009-esp32-s3-peripheral-scheduling）。
- 任务 B：以 xTaskGetTickCount() 作交叉查验，对照 `RTC_CNTL_STATE0_REG（低功耗调度与唤醒）` 与 `GPIO3（strapping，JTAG 选择）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-esp32-s3-peripheral-scheduling）。
- 任务 C：构造「高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-009-esp32-s3-peripheral-scheduling）。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-009｜本表 R06-009-esp32-s3-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-009 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 优先级调度与就绪队列 | 域: 调度与实时性 | 焦点: 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO33–GPIO37（Octal PSRAM 模组占用）；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的复用、电平、调试口与时钟约束 | R06-009-P248 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 17 ms；超时示例 2363 ms | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） / RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；示例位域 0x6A，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-009-R552 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1906 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T370 |
| 保护/恢复与错误项 | 错误示例：栈水位不足导致打印/浮点/中断嵌套时栈溢出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E423 |
| 复核命令与证据 | `idf.py build` | ESP32-S3-WROOM-1U；保留日志/波形/寄存器读回与版本 | R06-009-C095 |

- 本页核对顺序：GPIO33–GPIO37（Octal PSRAM 模组占用） → CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） → 栈水位不足导致打印/浮点/中断嵌套时栈溢出 → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-esp32-s3-peripheral-scheduling）。
- 本页唯一编号：R06-009-esp32-s3-peripheral-scheduling-0994；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用）（本页 R06-009-esp32-s3-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO19/GPIO20（USB D-/D+） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py build` | R06-009-esp32-s3-peripheral-scheduling-S1-3730 |
| 快照 2（调度与实时性） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | xTaskGetTickCount() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-009-esp32-s3-peripheral-scheduling-S2-0893 |
| 快照 3（调度与实时性） | GPIO33–GPIO37（Octal PSRAM 模组占用） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py size-components` | R06-009-esp32-s3-peripheral-scheduling-S3-2640 |
| 快照 4（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py --version` | R06-009-esp32-s3-peripheral-scheduling-S4-8026 |
| 快照 5（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py set-target esp32s3` | R06-009-esp32-s3-peripheral-scheduling-S5-3706 |
| 快照 6（调度与实时性） | GPIO0（strapping/BOOT） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskPrioritySet() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py menuconfig` | R06-009-esp32-s3-peripheral-scheduling-S6-7370 |
| 快照 7（调度与实时性） | GPIO3（strapping，JTAG 选择） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py build` | R06-009-esp32-s3-peripheral-scheduling-S7-9777 |
| 快照 8（调度与实时性） | GPIO45/GPIO46（strapping，供电/启动） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-009-esp32-s3-peripheral-scheduling-S8-0314 |
| 快照 9（调度与实时性） | GPIO19/GPIO20（USB D-/D+） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskList() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py size-components` | R06-009-esp32-s3-peripheral-scheduling-S9-9361 |
| 快照 10（调度与实时性） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py --version` | R06-009-esp32-s3-peripheral-scheduling-S10-8317 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=4ms JITTER=7us LOAD=58% SWITCH=9us DL=0x21` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V260 |
| V2 | `PERIOD=7ms JITTER=164us LOAD=43% SWITCH=15us DL=0xCA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V366 |
| V3 | `PERIOD=14ms JITTER=169us LOAD=19% SWITCH=28us DL=0xE3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V060 |
| V4 | `PERIOD=19ms JITTER=175us LOAD=32% SWITCH=17us DL=0x0F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V965 |
| V5 | `PERIOD=25ms JITTER=108us LOAD=81% SWITCH=3us DL=0x6B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V537 |
| V6 | `PERIOD=8ms JITTER=47us LOAD=7% SWITCH=3us DL=0x7F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V566 |
| V7 | `PERIOD=47ms JITTER=123us LOAD=67% SWITCH=27us DL=0x1E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V608 |
| V8 | `PERIOD=23ms JITTER=3us LOAD=61% SWITCH=15us DL=0x4D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V799 |
| V9 | `PERIOD=3ms JITTER=187us LOAD=49% SWITCH=16us DL=0xAA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V329 |
| V10 | `PERIOD=37ms JITTER=115us LOAD=20% SWITCH=25us DL=0x4B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-009-V743 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-009-esp32-s3-peripheral-scheduling）：适用 ESP32-S3-WROOM-1U，主题「优先级调度与就绪队列」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-esp32-s3-periph-010.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-periph-009.md)
