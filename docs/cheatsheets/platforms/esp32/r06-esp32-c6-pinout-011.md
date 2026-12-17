---
title: "ESP32-C6 引脚映射速查表：固定优先级抢占与时间片（ESP32-C6-DevKitC-1 · R06-011）"
description: "ESP32-C6 引脚映射速查表：固定优先级抢占与时间片；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：固定优先级抢占与时间片（ESP32-C6-DevKitC-1 · R06-011）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-esp32-c6-pinout-scheduling

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R06-011-esp32-c6-pinout-scheduling）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-011-esp32-c6-pinout-scheduling）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R06-011-esp32-c6-pinout-scheduling）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-011-esp32-c6-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：固定优先级抢占与时间片（本页 R06-011-esp32-c6-pinout-scheduling）
- 能力口径：ESP32-C6 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-011-esp32-c6-pinout-scheduling）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R06-011-esp32-c6-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-011-esp32-c6-pinout-scheduling）
- 本页编号：R06-011-esp32-c6-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜固定优先级抢占与时间片**：ESP32-C6（适用 ESP32-C6-DevKitC-1）采用 ESP-IDF v5.5.x，本页聚焦「固定优先级抢占与时间片」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-011-esp32-c6-pinout-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C6 Technical Reference Manual v1.3 与页首为准（本篇 R06-011-esp32-c6-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转；无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让路并防止长临界区； 本篇焦点资源 `GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）` 与 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 用于「固定优先级抢占与时间片」的最小测试；ESP32-C6 的 调度与实时性 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-011-esp32-c6-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜固定优先级抢占与时间片**：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）；GPIO8（strapping，常用 I2C SDA）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-011-esp32-c6-pinout-scheduling）。
4. **控制器/寄存器/接口设置顺序｜固定优先级抢占与时间片**：CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件查验（本篇 R06-011-esp32-c6-pinout-scheduling）。
5. **API/命令与工具链调用｜固定优先级抢占与时间片**：vTaskDelay()；vTaskDelayUntil()；代表性命令 `idf.py menuconfig`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-011-esp32-c6-pinout-scheduling）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-esp32-c6-pinout-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-011-esp32-c6-pinout-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：+ LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断，GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒，…；时钟树与定时源（时钟）：时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-011-esp32-c6-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：ESP32-C6 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-011-esp32-c6-pinout-scheduling）。
9. **错误码与现场定位｜固定优先级抢占与时间片**：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍；portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_STATE0_REG（低功耗调度与唤醒）` 和 `idf.py build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-011-esp32-c6-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 与 vTaskDelayUntil()（本篇 R06-011-esp32-c6-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C6 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-011-esp32-c6-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-011-esp32-c6-pinout-scheduling；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验），并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-011-esp32-c6-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（固定优先级抢占与时间片） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；查 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） / 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） |
| 中断/GPIO 输入引脚（固定优先级抢占与时间片） | GPIO8（strapping，常用 I2C SDA） | 边沿触发、上下拉、去抖与中断向量/优先级；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；查 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） / vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 |
| 时钟/晶振/定时引脚（固定优先级抢占与时间片） | GPIO9（BOOT/strapping） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；高优先级实时任务应使用 vTaskDelayUntil 保持周期并避免动态内存分配 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；查 RTC_CNTL_STATE0_REG（低功耗调度与唤醒） / portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 |
| 供电/去耦/电平引脚（固定优先级抢占与时间片） | GPIO10/GPIO11（通用 IO） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ESP32-C6 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；查 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() / vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 |
| 测量/心跳/逻辑分析仪测试点（固定优先级抢占与时间片） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | GPIO 翻转标记任务/中断时序，探头最短接地；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitC-1 核对；查 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitC-1 · R06-011
// 主题: 固定优先级抢占与时间片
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
    xTaskCreate(periodic_task, "period", 4096, NULL, 15, NULL);
    (void)esp_timer_get_time();
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「固定优先级抢占与时间片」时，把 FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 作为入口、vTaskDelayUntil() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-011-esp32-c6-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-011-esp32-c6-pinout-scheduling）。

## 易错点与边界条件

- 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）（本表 R06-011-esp32-c6-pinout-scheduling 观察项）。
- vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍（本表 R06-011-esp32-c6-pinout-scheduling 观察项）。
- portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放（本篇 R06-011-esp32-c6-pinout-scheduling 观察项）。
- 设置边界：FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 与 vTaskDelayUntil() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R06-011-esp32-c6-pinout-scheduling）。
- 版本边界：R06-011-esp32-c6-pinout-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-esp32-c6-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-esp32-c6-pinout-scheduling 迁移前先核对「固定优先级抢占与时间片」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「固定优先级抢占与时间片」在 FreeRTOS 设定：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 上搭建最小测试，记录 `idf.py size-components` 的输出，并复核 `RTC_CNTL_STATE0_REG（低功耗调度与唤醒）` 的读回值（R06-011-esp32-c6-pinout-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉排查，对照 `任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()` 与 `UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-esp32-c6-pinout-scheduling）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/波形截图（R06-011-esp32-c6-pinout-scheduling）。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：调度与实时性（交叉五类）｜R06-011｜本篇 R06-011-esp32-c6-pinout-scheduling｜核验人/日期：______。

```bash
# R06-011 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 固定优先级抢占与时间片 | 域: 调度与实时性 | 焦点: FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO8（strapping，常用 I2C SDA）；GPIO10/GPIO11（通用 IO） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） / GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 的复用、电平、调试口与时钟约束 | R06-011-P020 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 3 ms；超时示例 2433 ms | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） / 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；示例位域 0x29，按 ESP32-C6 Technical Reference Manual v1.3 读回 | R06-011-R033 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 592 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T343 |
| 保护/恢复与错误项 | 错误示例：单核任务优先级/时间片配置不当导致任务饥饿或周期抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E871 |
| 复核命令与证据 | `idf.py size-components` | ESP32-C6-DevKitC-1；保留日志/波形/寄存器读回与版本 | R06-011-C976 |

- 本页核对顺序：GPIO8（strapping，常用 I2C SDA） → esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） → 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-esp32-c6-pinout-scheduling）。
- 本页唯一编号：R06-011-esp32-c6-pinout-scheduling-3973；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）（本页 R06-011-esp32-c6-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | vTaskSuspend() / vTaskResume() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py size-components` | R06-011-esp32-c6-pinout-scheduling-S1-2144 |
| 快照 2（调度与实时性） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | vTaskGetRunTimeStats() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py --version` | R06-011-esp32-c6-pinout-scheduling-S2-3178 |
| 快照 3（调度与实时性） | GPIO8（strapping，常用 I2C SDA） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskList() | 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 | `idf.py set-target esp32c6` | R06-011-esp32-c6-pinout-scheduling-S3-5382 |
| 快照 4（调度与实时性） | GPIO9（BOOT/strapping） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py menuconfig` | R06-011-esp32-c6-pinout-scheduling-S4-3154 |
| 快照 5（调度与实时性） | GPIO10/GPIO11（通用 IO） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | xPortGetCoreID() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py build` | R06-011-esp32-c6-pinout-scheduling-S5-8048 |
| 快照 6（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-011-esp32-c6-pinout-scheduling-S6-2483 |
| 快照 7（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py size-components` | R06-011-esp32-c6-pinout-scheduling-S7-3512 |
| 快照 8（调度与实时性） | GPIO0/GPIO1（ADC/普通 IO） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py --version` | R06-011-esp32-c6-pinout-scheduling-S8-8050 |
| 快照 9（调度与实时性） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py set-target esp32c6` | R06-011-esp32-c6-pinout-scheduling-S9-2243 |
| 快照 10（调度与实时性） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | xTaskGetTickCount() | 单核任务优先级/时间片配置不当导致任务饥饿或周期抖动 | `idf.py menuconfig` | R06-011-esp32-c6-pinout-scheduling-S10-5305 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=11ms JITTER=159us LOAD=37% SWITCH=24us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V810 |
| V2 | `PERIOD=9ms JITTER=193us LOAD=58% SWITCH=22us DL=0x9F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V307 |
| V3 | `PERIOD=43ms JITTER=164us LOAD=86% SWITCH=28us DL=0x63` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V116 |
| V4 | `PERIOD=14ms JITTER=52us LOAD=32% SWITCH=19us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V886 |
| V5 | `PERIOD=2ms JITTER=98us LOAD=23% SWITCH=7us DL=0x0D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V529 |
| V6 | `PERIOD=48ms JITTER=149us LOAD=41% SWITCH=30us DL=0x95` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V865 |
| V7 | `PERIOD=49ms JITTER=7us LOAD=34% SWITCH=19us DL=0x84` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V342 |
| V8 | `PERIOD=7ms JITTER=160us LOAD=53% SWITCH=19us DL=0xD8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V359 |
| V9 | `PERIOD=10ms JITTER=169us LOAD=23% SWITCH=26us DL=0xF6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V868 |
| V10 | `PERIOD=19ms JITTER=19us LOAD=60% SWITCH=30us DL=0xC0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-011-V857 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R06-011-esp32-c6-pinout-scheduling）：适用 ESP32-C6-DevKitC-1，主题「固定优先级抢占与时间片」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-esp32-c6-pinout-012.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-pinout-011.md)
