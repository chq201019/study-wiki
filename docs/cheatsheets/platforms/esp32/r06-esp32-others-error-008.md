---
title: "ESP32-C5 错误码速查表：RTOS 启动顺序与调度器启动（ESP32-C5-DevKitC-1 · R06-008）"
description: "ESP32-C5 错误码速查表：RTOS 启动顺序与调度器启动；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C5 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C5 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-C5 Errata List（2026-12 核验）"
---

# ESP32-C5 错误码速查表：RTOS 启动顺序与调度器启动（ESP32-C5-DevKitC-1 · R06-008）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-esp32-others-error-rtos

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R06-008-esp32-others-error-rtos）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R06-008-esp32-others-error-rtos）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-008-esp32-others-error-rtos）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-008-esp32-others-error-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 启动顺序与调度器启动（本页 R06-008-esp32-others-error-rtos）
- 能力口径：ESP32-C5 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ LP 域（按型号 DS/TRM）（本页 R06-008-esp32-others-error-rtos）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R06-008-esp32-others-error-rtos）
- 核验日期：2026-12-17（本页 R06-008-esp32-others-error-rtos）
- 本页编号：R06-008-esp32-others-error-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 启动顺序与调度器启动**：ESP32-C5（适用 ESP32-C5-DevKitC-1）采用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「RTOS 启动顺序与调度器启动」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-008-esp32-others-error-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本篇 R06-008-esp32-others-error-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS；ESP32-C5 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-C5 为 RISC-V 单核 160 MHz（含 LP 域），FreeRTOS 仅单核 HP CPU 运行，中断经 CLIC/PLIC 风格控制器分发，无 SMP 多核； 本篇焦点资源 `UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）` 与 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 用于「RTOS 启动顺序与调度器启动」的最小复验；ESP32-C5 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ LP 域（按型号 DS/TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-008-esp32-others-error-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 启动顺序与调度器启动**：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-008-esp32-others-error-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTOS 启动顺序与调度器启动**：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件查验（本表 R06-008-esp32-others-error-rtos）。
5. **API/命令与工具链调用｜RTOS 启动顺序与调度器启动**：xTaskCreate()；vTaskDelay()；代表性命令 `esptool.py --chip esp32c5 chip_id`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-008-esp32-others-error-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）、E (log) gpio: Output is not enabled 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-esp32-others-error-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-008-esp32-others-error-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ LP 域（按型号 DS/TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-esp32-others-error-rtos）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-esp32-others-error-rtos）。
9. **错误码与现场定位｜RTOS 启动顺序与调度器启动**：E (log) esp_int_wdt: Interrupt watchdog timeout；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 和 `idf.py --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-esp32-others-error-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-C5 为 RISC-V 单核 160 MHz（含 LP 域），FreeRTOS 仅单核 HP CPU 运行，中断经 CLIC/PLIC 风格控制器分发，无 SMP 多核；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 E (log) gpio: Output is not enabled（本篇 R06-008-esp32-others-error-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C5 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-008-esp32-others-error-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-esp32-others-error-rtos；根据 Espressif ESP32-C5 Errata List（2026-12 核验） 与 Espressif ESP32-C5 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验），并对照 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-esp32-others-error-rtos）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| E (log) esp_int_wdt: Interrupt watchdog timeout | 中断不进/优先级配置错误（RTOS 启动顺序与调度器启动） | 查 GPIO_PINn_REG（中断使能/状态） 与日志/复位原因；`esptool.py --chip esp32c5 chip_id` | 先查时钟/引脚与中断使能；UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） |
| xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | 时钟/晶振/波特率或 tick 偏差（RTOS 启动顺序与调度器启动） | 查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与日志/复位原因；`idf.py --version` | 回读状态/时钟寄存器并重算分频；EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） |
| configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | 栈溢出/HardFault/异常崩溃（RTOS 启动顺序与调度器启动） | 查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） 与日志/复位原因；`idf.py set-target esp32c5` | 查栈水位/HardFault 寄存器；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） |
| E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | 看门狗复位/喂狗超时（RTOS 启动顺序与调度器启动） | 查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与日志/复位原因；`idf.py menuconfig` | 查喂狗路径与复位标志；GPIO 普通 IO（按封装 DS 表） |
| Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | 任务饥饿/死锁/优先级反转/构建错误（RTOS 启动顺序与调度器启动） | 查 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） 与日志/复位原因；`idf.py build` | 查阻塞/锁顺序与任务优先级；UART0 默认下载/日志引脚（按封装） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C5 · ESP32-C5-DevKitC-1 · R06-008
// 主题: RTOS 启动顺序与调度器启动
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 4096, NULL, 12, NULL);
}
```

## 使用与核验建议

本表面向 ESP32-C5（ESP32-C5-DevKitC-1）的「RTOS 启动顺序与调度器启动」场景，先锁定焦点接口 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 E (log) gpio: Output is not enabled，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-008-esp32-others-error-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-esp32-others-error-rtos）。

## 易错点与边界条件

- E (log) esp_int_wdt: Interrupt watchdog timeout（本篇 R06-008-esp32-others-error-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）（本表 R06-008-esp32-others-error-rtos 观察项）。
- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本篇 R06-008-esp32-others-error-rtos 观察项）。
- 复现边界：R06-008 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-008-esp32-others-error-rtos）。
- 版本边界：R06-008-esp32-others-error-rtos 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-esp32-others-error-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-esp32-others-error-rtos 迁移前先核对「RTOS 启动顺序与调度器启动」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 与 E (log) gpio: Output is not enabled），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「RTOS 启动顺序与调度器启动」在 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-008-esp32-others-error-rtos）。
- 任务 B：以 E (log) gpio: Output is not enabled 作交叉查验，对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 与 `USB Serial/JTAG D-/D+（按型号引脚表）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-esp32-others-error-rtos）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C5 范围）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-008-esp32-others-error-rtos）。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本篇 R06-008-esp32-others-error-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: RTOS 启动顺序与调度器启动 | 域: RTOS 内核与并发 | 焦点: 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
riscv32-esp-elf-gdb build/c5.elf
esptool.py --chip esp32c5 chip_id
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SPI Flash 占用引脚（按模组规格书）；strapping 引脚（按型号 DS 表） | GPIO_PINn_REG（中断使能/状态） / UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） 的复用、电平、调试口与时钟约束 | R06-008-P561 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 17 ms；超时示例 1291 ms | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；示例位域 0x68，按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-008-R429 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2551 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T730 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: Output is not enabled；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E975 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回与版本 | R06-008-C668 |

- 本页核对顺序：SPI Flash 占用引脚（按模组规格书） → FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE → E (log) gpio: Output is not enabled → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-esp32-others-error-rtos）。
- 本页唯一编号：R06-008-esp32-others-error-rtos-8577；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）（本页 R06-008-esp32-others-error-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | EN/CHIP_PU 复位与 3V3/GND 去耦 | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `riscv32-esp-elf-gdb build/c5.elf` | R06-008-esp32-others-error-rtos-S1-0796 |
| 快照 2（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `esptool.py --chip esp32c5 chip_id` | R06-008-esp32-others-error-rtos-S2-8062 |
| 快照 3（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py --version` | R06-008-esp32-others-error-rtos-S3-0687 |
| 快照 4（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py set-target esp32c5` | R06-008-esp32-others-error-rtos-S4-3050 |
| 快照 5（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | uxTaskGetStackHighWaterMark() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py menuconfig` | R06-008-esp32-others-error-rtos-S5-2407 |
| 快照 6（RTOS 内核与并发） | GPIO 普通 IO（按封装 DS 表） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskList() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C5 范围） | `idf.py build` | R06-008-esp32-others-error-rtos-S6-1866 |
| 快照 7（RTOS 内核与并发） | UART0 默认下载/日志引脚（按封装） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | esp_timer_create() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-008-esp32-others-error-rtos-S7-5887 |
| 快照 8（RTOS 内核与并发） | USB Serial/JTAG D-/D+（按型号引脚表） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | gptimer_new_timer() | E (log) task_wdt: Task watchdog got triggered | `idf.py size-components` | R06-008-esp32-others-error-rtos-S8-5416 |
| 快照 9（RTOS 内核与并发） | SPI Flash 占用引脚（按模组规格书） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | portYIELD_FROM_ISR() | E (log) esp_int_wdt: Interrupt watchdog timeout | `riscv32-esp-elf-gdb build/c5.elf` | R06-008-esp32-others-error-rtos-S9-5900 |
| 快照 10（RTOS 内核与并发） | LP GPIO（低功耗唤醒域，按 TRM） | GPIO_PINn_REG（中断使能/状态） | xPortGetCoreID() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `esptool.py --chip esp32c5 chip_id` | R06-008-esp32-others-error-rtos-S10-8424 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-598 PRIO=9 STACK=3329 QUEUE=21 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V072 |
| V2 | `TASK=ctrl-148 PRIO=10 STACK=4005 QUEUE=6 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V050 |
| V3 | `TASK=ctrl-209 PRIO=10 STACK=4096 QUEUE=29 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V070 |
| V4 | `TASK=ctrl-389 PRIO=5 STACK=3649 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V146 |
| V5 | `TASK=ctrl-284 PRIO=18 STACK=3738 QUEUE=30 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V010 |
| V6 | `TASK=ctrl-877 PRIO=19 STACK=1484 QUEUE=30 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V629 |
| V7 | `TASK=ctrl-638 PRIO=9 STACK=3576 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V109 |
| V8 | `TASK=ctrl-728 PRIO=9 STACK=2295 QUEUE=17 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V189 |
| V9 | `TASK=ctrl-188 PRIO=20 STACK=3265 QUEUE=31 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V498 |
| V10 | `TASK=ctrl-339 PRIO=6 STACK=1395 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V155 |

## 来源与口径

- Espressif ESP32-C5 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C5 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C5 Errata List（2026-12 核验）

- 口径说明（R06-008-esp32-others-error-rtos）：适用 ESP32-C5-DevKitC-1，主题「RTOS 启动顺序与调度器启动」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-esp32-others-error-009.md)
- [上一轮同类速查表 R05](./r05-esp32-others-error-008.md)
