---
title: "ESP32 classic 错误码速查表：任务周期抖动测量方法（ESP32-DevKitC V4 · R06-004）"
description: "ESP32 classic 错误码速查表：任务周期抖动测量方法；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-classic"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 错误码速查表：任务周期抖动测量方法（ESP32-DevKitC V4 · R06-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-classic-error-scheduling

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（本页 R06-004-esp32-classic-error-scheduling）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-004-esp32-classic-error-scheduling）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-classic-error-scheduling）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-004-esp32-classic-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：任务周期抖动测量方法（本页 R06-004-esp32-classic-error-scheduling）
- 能力口径：ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-classic-error-scheduling）
- 表型/平台组：错误码（esp32 / esp32-classic）（本页 R06-004-esp32-classic-error-scheduling）
- 核验日期：2026-12-17（本页 R06-004-esp32-classic-error-scheduling）
- 本页编号：R06-004-esp32-classic-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜任务周期抖动测量方法**：ESP32 classic（适用 ESP32-DevKitC V4）运用 ESP-IDF v5.5.x，本页聚焦「任务周期抖动测量方法」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-004-esp32-classic-error-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32 Technical Reference Manual v5.3 与页首为准（本表 R06-004-esp32-classic-error-scheduling）。
2. **调度与实时性 实例与能力口径**：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转；SMP 下就绪任务可由空闲核窃取执行，实时控制任务用 xTaskCreatePinnedToCore 绑定到指定核并评估另一核的总线争用； 本篇焦点资源 `GPIO35（仅输入 ADC1_CH7）` 与 `CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）` 用于「任务周期抖动测量方法」的最小复验；ESP32 classic 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-esp32-classic-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜任务周期抖动测量方法**：GPIO35（仅输入 ADC1_CH7）；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-004-esp32-classic-error-scheduling）。
4. **控制器/寄存器/接口设置顺序｜任务周期抖动测量方法**：FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig）；esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件查验（本篇 R06-004-esp32-classic-error-scheduling）。
5. **API/命令与工具链调用｜任务周期抖动测量方法**：xTaskGetTickCountFromISR()；uxTaskGetStackHighWaterMark()；代表性命令 `idf.py build`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-004-esp32-classic-error-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()、xTaskGetCoreID() / xPortGetCoreID() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-esp32-classic-error-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-esp32-classic-error-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务，…；中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源，CPU 中断经 Xtensa 中断矩阵分发，IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-esp32-classic-error-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-esp32-classic-error-scheduling）。
9. **错误码与现场定位｜任务周期抖动测量方法**：vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；双核绑核不当导致单核过载/优先级反转或共享总线争用；栈水位不足导致打印/浮点/中断嵌套时栈溢出；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 和 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-esp32-classic-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：ESP32 classic 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetCoreID() / xPortGetCoreID()（本篇 R06-004-esp32-classic-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32 classic 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-esp32-classic-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-esp32-classic-error-scheduling；依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-esp32-classic-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | 中断不进/优先级配置错误（任务周期抖动测量方法） | 查 FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS 与日志/复位原因；`idf.py build` | 先查时钟/引脚与中断使能；GPIO35（仅输入 ADC1_CH7） |
| 双核绑核不当导致单核过载/优先级反转或共享总线争用 | 时钟/晶振/波特率或 tick 偏差（任务周期抖动测量方法） | 查 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与日志/复位原因；`idf.py -p /dev/ttyACM0 flash monitor` | 回读状态/时钟寄存器并重算分频；普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） |
| 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | 栈溢出/HardFault/异常崩溃（任务周期抖动测量方法） | 查 esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） 与日志/复位原因；`idf.py size-components` | 查栈水位/HardFault 寄存器；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） |
| ESP_ERR_INVALID_ARG（gpio_config 参数越界） | 看门狗复位/喂狗超时（任务周期抖动测量方法） | 查 RTC_CNTL_STATE0_REG（低功耗调度与唤醒） 与日志/复位原因；`idf.py --version` | 查喂狗路径与复位标志；GPIO0（strapping/BOOT，上拉） |
| 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | 任务饥饿/死锁/优先级反转/构建错误（任务周期抖动测量方法） | 查 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与日志/复位原因；`idf.py set-target esp32` | 查阻塞/锁顺序与任务优先级；GPIO2（strapping，下载模式需注意） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-DevKitC V4 · R06-004
// 主题: 任务周期抖动测量方法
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

本表面向 ESP32 classic（ESP32-DevKitC V4）的「任务周期抖动测量方法」场景，先锁定焦点接口 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetCoreID() / xPortGetCoreID()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-esp32-classic-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-esp32-classic-error-scheduling）。

## 易错点与边界条件

- vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期（本篇 R06-004-esp32-classic-error-scheduling 观察项）。
- 双核绑核不当导致单核过载/优先级反转或共享总线争用（本表 R06-004-esp32-classic-error-scheduling 观察项）。
- 栈水位不足导致打印/浮点/中断嵌套时栈溢出（本篇 R06-004-esp32-classic-error-scheduling 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-004-esp32-classic-error-scheduling）。
- 版本边界：R06-004-esp32-classic-error-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-esp32-classic-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-esp32-classic-error-scheduling 迁移前先核对「任务周期抖动测量方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 与 xTaskGetCoreID() / xPortGetCoreID()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-DevKitC V4）：围绕「任务周期抖动测量方法」在 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数）` 的读回值（R06-004-esp32-classic-error-scheduling）。
- 任务 B：以 xTaskGetCoreID() / xPortGetCoreID() 作交叉核对，对照 `RTC_CNTL_STATE0_REG（低功耗调度与唤醒）` 与 `GPIO12（strapping，Flash 电压选择，上电勿拉高）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-classic-error-scheduling）。
- 任务 C：构造「portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-classic-error-scheduling）。
- 验收记录：型号 ESP32-DevKitC V4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：调度与实时性（交叉五类）｜R06-004｜本篇 R06-004-esp32-classic-error-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: 任务周期抖动测量方法 | 域: 调度与实时性 | 焦点: 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
idf.py --version
idf.py set-target esp32
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；GPIO0（strapping/BOOT，上拉） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS / GPIO35（仅输入 ADC1_CH7） 的复用、电平、调试口与时钟约束 | R06-004-P677 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 10 ms；超时示例 1474 ms | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） / RTC_CNTL_STATE0_REG（低功耗调度与唤醒）；示例位域 0x63，按 ESP32 Technical Reference Manual v5.3 读回 | R06-004-R764 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 793 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T214 |
| 保护/恢复与错误项 | 错误示例：高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E199 |
| 复核命令与证据 | `idf.py --version` | ESP32-DevKitC V4；保留日志/波形/寄存器读回与版本 | R06-004-C155 |

- 本页核对顺序：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） → CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） → 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） → `idf.py --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-classic-error-scheduling）。
- 本页唯一编号：R06-004-esp32-classic-error-scheduling-6220；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO35（仅输入 ADC1_CH7）（本页 R06-004-esp32-classic-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO34（仅输入 ADC1_CH6） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | taskYIELD() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py --version` | R06-004-esp32-classic-error-scheduling-S1-2589 |
| 快照 2（调度与实时性） | GPIO35（仅输入 ADC1_CH7） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | xTaskGetCoreID() / xPortGetCoreID() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py set-target esp32` | R06-004-esp32-classic-error-scheduling-S2-0523 |
| 快照 3（调度与实时性） | 普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | esp_timer_get_time() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py menuconfig` | R06-004-esp32-classic-error-scheduling-S3-5871 |
| 快照 4（调度与实时性） | UART0 日志（vTaskList/vTaskGetRunTimeStats 输出） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | esp_cpu_get_cycle_count() | vTaskDelay(0) 只让出同优先级时间片，并非延时 0 ms 的可靠节拍 | `idf.py build` | R06-004-esp32-classic-error-scheduling-S4-3181 |
| 快照 5（调度与实时性） | GPIO0（strapping/BOOT，上拉） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | vTaskDelay() | portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-classic-error-scheduling-S5-4927 |
| 快照 6（调度与实时性） | GPIO2（strapping，下载模式需注意） | RTC_CNTL_STATE0_REG（低功耗调度与唤醒） | vTaskDelayUntil() | vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期 | `idf.py size-components` | R06-004-esp32-classic-error-scheduling-S6-9410 |
| 快照 7（调度与实时性） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | xTaskGetTickCount() | 双核绑核不当导致单核过载/优先级反转或共享总线争用 | `idf.py --version` | R06-004-esp32-classic-error-scheduling-S7-1764 |
| 快照 8（调度与实时性） | GPIO15（strapping，Strapping 打印使能） | FreeRTOS 配置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS | xTaskGetTickCountFromISR() | 栈水位不足导致打印/浮点/中断嵌套时栈溢出 | `idf.py set-target esp32` | R06-004-esp32-classic-error-scheduling-S8-2692 |
| 快照 9（调度与实时性） | GPIO34（仅输入 ADC1_CH6） | CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） | uxTaskGetStackHighWaterMark() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-004-esp32-classic-error-scheduling-S9-9056 |
| 快照 10（调度与实时性） | GPIO35（仅输入 ADC1_CH7） | esp_timer / esp_cpu_get_cycle_count()（微秒与周期计数） | eTaskGetState() | 高优先级任务不让出导致低优先级任务/IDLE 饥饿（最终触发 TWDT） | `idf.py build` | R06-004-esp32-classic-error-scheduling-S10-7107 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=25ms JITTER=163us LOAD=14% SWITCH=18us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V385 |
| V2 | `PERIOD=13ms JITTER=90us LOAD=22% SWITCH=29us DL=0xC6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V455 |
| V3 | `PERIOD=40ms JITTER=148us LOAD=33% SWITCH=6us DL=0xA5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V109 |
| V4 | `PERIOD=48ms JITTER=109us LOAD=70% SWITCH=21us DL=0xFB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V329 |
| V5 | `PERIOD=9ms JITTER=26us LOAD=25% SWITCH=3us DL=0xB8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V182 |
| V6 | `PERIOD=26ms JITTER=81us LOAD=37% SWITCH=13us DL=0x4C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V980 |
| V7 | `PERIOD=31ms JITTER=53us LOAD=47% SWITCH=6us DL=0x91` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V461 |
| V8 | `PERIOD=3ms JITTER=73us LOAD=70% SWITCH=5us DL=0x83` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V922 |
| V9 | `PERIOD=23ms JITTER=76us LOAD=39% SWITCH=18us DL=0x3E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V683 |
| V10 | `PERIOD=26ms JITTER=75us LOAD=82% SWITCH=26us DL=0xCF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V177 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R06-004-esp32-classic-error-scheduling）：适用 ESP32-DevKitC V4，主题「任务周期抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-classic-error-005.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-error-004.md)
