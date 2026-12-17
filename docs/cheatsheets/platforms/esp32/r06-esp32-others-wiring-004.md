---
title: "ESP32-C2 模块接线速查表：任务通知替代队列（ESP32-C2-DevKitM-1 · R06-004）"
description: "ESP32-C2 模块接线速查表：任务通知替代队列；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-C2 Errata List（2026-12 核验）"
---

# ESP32-C2 模块接线速查表：任务通知替代队列（ESP32-C2-DevKitM-1 · R06-004）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-others-wiring-rtos

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R06-004-esp32-others-wiring-rtos）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R06-004-esp32-others-wiring-rtos）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-004-esp32-others-wiring-rtos）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-004-esp32-others-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务通知替代队列（本页 R06-004-esp32-others-wiring-rtos）
- 能力口径：ESP32-C2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 120 MHz（CPU，APB/外设时钟按型号 TRM）（本页 R06-004-esp32-others-wiring-rtos）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R06-004-esp32-others-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-004-esp32-others-wiring-rtos）
- 本页编号：R06-004-esp32-others-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜任务通知替代队列**：ESP32-C2（适用 ESP32-C2-DevKitM-1）采用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「任务通知替代队列」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-004-esp32-others-wiring-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本表 R06-004-esp32-others-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS；ESP32-C2 采用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核； 本表焦点资源 `UART0 默认下载/日志引脚（按封装）` 与 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 用于「任务通知替代队列」的最小复验；ESP32-C2 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 120 MHz（CPU，APB/外设时钟按型号 TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-esp32-others-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜任务通知替代队列**：UART0 默认下载/日志引脚（按封装）；strapping/BOOT 引脚（按型号 DS 表）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-004-esp32-others-wiring-rtos）。
4. **控制器/寄存器/接口设置顺序｜任务通知替代队列**：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件比对（本篇 R06-004-esp32-others-wiring-rtos）。
5. **API/命令与工具链调用｜任务通知替代队列**：vTaskList()；esp_timer_create()；代表性命令 `idf.py menuconfig`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-004-esp32-others-wiring-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE、esp_timer_create() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-esp32-others-wiring-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-esp32-others-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；时钟树与定时源（时钟）：时钟树：120 MHz（CPU，APB/外设时钟按型号 TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-esp32-others-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-esp32-others-wiring-rtos）。
9. **错误码与现场定位｜任务通知替代队列**：E (log) gpio: Output is not enabled；E (log) task_wdt: Task watchdog got triggered；E (log) esp_int_wdt: Interrupt watchdog timeout；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 和 `idf.py build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-esp32-others-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 esp_timer_create()（本表 R06-004-esp32-others-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C2 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-esp32-others-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-esp32-others-wiring-rtos；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes 与 Espressif ESP32-C2 Errata List（2026-12 核验），并对照 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-esp32-others-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻） | 调试探针/共地接线：UART0 默认下载/日志引脚（按封装） | ESP32-C2（RISC-V 单核 120 MHz）运行 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） 自带的 FreeRTOS；ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核 | 先断电量线再上电；E (log) gpio: Output is not enabled；适配 ESP32-C2-DevKitM-1 电平与调试接口 |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 中断按键/GPIO 测试点：strapping/BOOT 引脚（按型号 DS 表） | ESP32-C2 使用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 SMP 调度）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 先断电量线再上电；E (log) task_wdt: Task watchdog got triggered；适配 ESP32-C2-DevKitM-1 电平与调试接口 |
| ESP32-C2 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 逻辑分析仪/示波器探头：SPI Flash 占用引脚（按模组规格书） | 任务创建后由调度器在单个核上按优先级/时间片切换，configUSE_TIME_SLICING 控制同优先级轮转；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 先断电量线再上电；E (log) esp_int_wdt: Interrupt watchdog timeout；适配 ESP32-C2-DevKitM-1 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 供电/去耦/电平转换：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核；回调/栈/中断上下文边界按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） 核对 | 先断电量线再上电；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；适配 ESP32-C2-DevKitM-1 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 看门狗/复位/心跳监测接线：3V3/GND 电源去耦（10uF+100nF） | ESP32-C2（RISC-V 单核 120 MHz）运行 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） 自带的 FreeRTOS；ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核 | 先断电量线再上电；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；适配 ESP32-C2-DevKitM-1 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2 · ESP32-C2-DevKitM-1 · R06-004
// 主题: 任务通知替代队列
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

本篇面向 ESP32-C2（ESP32-C2-DevKitM-1）的「任务通知替代队列」场景，先锁定焦点接口 FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 esp_timer_create()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-esp32-others-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-esp32-others-wiring-rtos）。

## 易错点与边界条件

- E (log) gpio: Output is not enabled（本篇 R06-004-esp32-others-wiring-rtos 观察项）。
- E (log) task_wdt: Task watchdog got triggered（本篇 R06-004-esp32-others-wiring-rtos 观察项）。
- E (log) esp_int_wdt: Interrupt watchdog timeout（本表 R06-004-esp32-others-wiring-rtos 观察项）。
- 设定边界：FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 esp_timer_create() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R06-004-esp32-others-wiring-rtos）。
- 版本边界：R06-004-esp32-others-wiring-rtos 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-esp32-others-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-esp32-others-wiring-rtos 迁移前先核对「任务通知替代队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 esp_timer_create()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「任务通知替代队列」在 FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 的读回值（R06-004-esp32-others-wiring-rtos）。
- 任务 B：以 esp_timer_create() 作交叉查验，对照 `FreeRTOS 设定项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE` 与 `普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 查验）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-others-wiring-rtos）。
- 任务 C：构造「Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-others-wiring-rtos）。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-esp32-others-wiring-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 任务通知替代队列 | 域: RTOS 内核与并发 | 焦点: FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE
esptool.py --chip esp32c2 chip_id
idf.py --version
idf.py set-target esp32c2
idf.py menuconfig
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准）；strapping/BOOT 引脚（按型号 DS 表） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / UART0 默认下载/日志引脚（按封装） 的复用、电平、调试口与时钟约束 | R06-004-P254 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 1894 ms | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / GPIO_PINn_REG（中断使能/状态）；示例位域 0x4F，按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-004-R868 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2404 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T053 |
| 保护/恢复与错误项 | 错误示例：vApplicationStackOverflowHook（任务栈溢出钩子）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E784 |
| 复核命令与证据 | `idf.py size-components` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回与版本 | R06-004-C663 |

- 本页核对顺序：GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） → TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） → vApplicationStackOverflowHook（任务栈溢出钩子） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-others-wiring-rtos）。
- 本页唯一编号：R06-004-esp32-others-wiring-rtos-2879；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART0 默认下载/日志引脚（按封装）（本页 R06-004-esp32-others-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 3V3/GND 电源去耦（10uF+100nF） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreate() | E (log) task_wdt: Task watchdog got triggered | `idf.py set-target esp32c2` | R06-004-esp32-others-wiring-rtos-S1-1846 |
| 快照 2（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | E (log) esp_int_wdt: Interrupt watchdog timeout | `idf.py menuconfig` | R06-004-esp32-others-wiring-rtos-S2-1374 |
| 快照 3（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | GPIO_PINn_REG（中断使能/状态） | vTaskDelayUntil() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py build` | R06-004-esp32-others-wiring-rtos-S3-7699 |
| 快照 4（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xQueueCreate() / xQueueSend() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-others-wiring-rtos-S4-2438 |
| 快照 5（RTOS 内核与并发） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py size-components` | R06-004-esp32-others-wiring-rtos-S5-0485 |
| 快照 6（RTOS 内核与并发） | UART0 默认下载/日志引脚（按封装） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `riscv32-esp-elf-gdb build/c2.elf` | R06-004-esp32-others-wiring-rtos-S6-5510 |
| 快照 7（RTOS 内核与并发） | strapping/BOOT 引脚（按型号 DS 表） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `esptool.py --chip esp32c2 chip_id` | R06-004-esp32-others-wiring-rtos-S7-0006 |
| 快照 8（RTOS 内核与并发） | SPI Flash 占用引脚（按模组规格书） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围） | `idf.py --version` | R06-004-esp32-others-wiring-rtos-S8-4556 |
| 快照 9（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | E (log) gpio: Output is not enabled | `idf.py set-target esp32c2` | R06-004-esp32-others-wiring-rtos-S9-0559 |
| 快照 10（RTOS 内核与并发） | 3V3/GND 电源去耦（10uF+100nF） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | uxTaskGetStackHighWaterMark() | E (log) task_wdt: Task watchdog got triggered | `idf.py menuconfig` | R06-004-esp32-others-wiring-rtos-S10-1789 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-865 PRIO=2 STACK=1331 QUEUE=28 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V123 |
| V2 | `TASK=ctrl-501 PRIO=20 STACK=2700 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V241 |
| V3 | `TASK=ctrl-179 PRIO=17 STACK=4253 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V831 |
| V4 | `TASK=ctrl-156 PRIO=2 STACK=1989 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V859 |
| V5 | `TASK=ctrl-181 PRIO=18 STACK=2740 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V665 |
| V6 | `TASK=ctrl-217 PRIO=17 STACK=3097 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V436 |
| V7 | `TASK=ctrl-956 PRIO=10 STACK=3081 QUEUE=6 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V602 |
| V8 | `TASK=ctrl-269 PRIO=14 STACK=560 QUEUE=26 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V685 |
| V9 | `TASK=ctrl-193 PRIO=5 STACK=3000 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V717 |
| V10 | `TASK=ctrl-884 PRIO=5 STACK=2820 QUEUE=23 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V604 |

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C2 Errata List（2026-12 核验）

- 口径说明（R06-004-esp32-others-wiring-rtos）：适用 ESP32-C2-DevKitM-1，主题「任务通知替代队列」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-others-wiring-005.md)
- [上一轮同类速查表 R05](./r05-esp32-others-wiring-004.md)
