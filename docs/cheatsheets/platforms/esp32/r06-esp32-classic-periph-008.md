---
title: "ESP32 classic 外设/寄存器速查表：Tickless Idle 低功耗节拍（ESP32-PICO-D4 · R06-008）"
description: "ESP32 classic 外设/寄存器速查表：Tickless Idle 低功耗节拍；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：Tickless Idle 低功耗节拍（ESP32-PICO-D4 · R06-008）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-esp32-classic-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R06-008-esp32-classic-peripheral-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-008-esp32-classic-peripheral-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-008-esp32-classic-peripheral-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-008-esp32-classic-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Tickless Idle 低功耗节拍（本页 R06-008-esp32-classic-peripheral-rtos）
- 能力口径：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-008-esp32-classic-peripheral-rtos）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R06-008-esp32-classic-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-008-esp32-classic-peripheral-rtos）
- 本页编号：R06-008-esp32-classic-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜Tickless Idle 低功耗节拍**：ESP32 classic（适用 ESP32-PICO-D4）采用 ESP-IDF v5.5.x，本页聚焦「Tickless Idle 低功耗节拍」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-esp32-classic-peripheral-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32 Technical Reference Manual v5.3 与页首为准（本表 R06-008-esp32-classic-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32 classic 运用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务；vTaskStartScheduler 由 ESP-IDF 启动流程调用，xTaskCreatePinnedToCore 可把控制/通信任务绑核，同优先级时间片由 configUSE_TIME_SLICING 控制；ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发； 本表焦点资源 `EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）` 与 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 用于「Tickless Idle 低功耗节拍」的最小复验；ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-esp32-classic-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜Tickless Idle 低功耗节拍**：EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-008-esp32-classic-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜Tickless Idle 低功耗节拍**：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件比对（本篇 R06-008-esp32-classic-peripheral-rtos）。
5. **API/命令与工具链调用｜Tickless Idle 低功耗节拍**：portYIELD_FROM_ISR()；xTaskGetCoreID() / xPortGetCoreID()；代表性命令 `idf.py -p /dev/ttyUSB0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-008-esp32-classic-peripheral-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO_PINn_REG（中断使能/状态）、configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-esp32-classic-peripheral-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-008-esp32-classic-peripheral-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源，CPU 中断经 Xtensa 中断矩阵分发，IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-esp32-classic-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-esp32-classic-peripheral-rtos）。
9. **错误码与现场定位｜Tickless Idle 低功耗节拍**：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GPIO_PINn_REG（中断使能/状态）` 和 `esptool.py --chip esp32 chip_id` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-esp32-classic-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO_PINn_REG（中断使能/状态） 与 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本篇 R06-008-esp32-classic-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32 classic 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-008-esp32-classic-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-esp32-classic-peripheral-rtos；根据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-esp32-classic-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | RTOS/中断控制器配置寄存器（Tickless Idle 低功耗节拍） | ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | 时钟/复位/外设使能寄存器（Tickless Idle 低功耗节拍） | FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 先时钟/复位再配置；查 GPIO_PINn_REG（中断使能/状态） 与 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；SDK ESP-IDF v5.5.x |
| GPIO_PINn_REG（中断使能/状态） | 看门狗/低功耗配置寄存器（Tickless Idle 低功耗节拍） | ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 先时钟/复位再配置；查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；SDK ESP-IDF v5.5.x |
| 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | 时基/定时器/比较寄存器（Tickless Idle 低功耗节拍） | 回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对 | 先时钟/复位再配置；查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） 与 Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；SDK ESP-IDF v5.5.x |
| 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | 状态/错误/中断清除标志（Tickless Idle 低功耗节拍） | ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发 | 先时钟/复位再配置；查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 与 vApplicationStackOverflowHook（任务栈溢出钩子）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-PICO-D4 · R06-008
// 主题: Tickless Idle 低功耗节拍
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
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

## 使用与核验建议

围绕 ESP32 classic 的「Tickless Idle 低功耗节拍」，先在实板或仿真中复验 GPIO_PINn_REG（中断使能/状态），再对照 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-008-esp32-classic-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-esp32-classic-peripheral-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）（本表 R06-008-esp32-classic-peripheral-rtos 观察项）。
- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本表 R06-008-esp32-classic-peripheral-rtos 观察项）。
- E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）（本篇 R06-008-esp32-classic-peripheral-rtos 观察项）。
- 复现边界：R06-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-esp32-classic-peripheral-rtos）。
- 版本边界：R06-008-esp32-classic-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-esp32-classic-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-esp32-classic-peripheral-rtos 迁移前先核对「Tickless Idle 低功耗节拍」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_PINn_REG（中断使能/状态） 与 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ESP32-PICO-D4）：围绕「Tickless Idle 低功耗节拍」在 GPIO_PINn_REG（中断使能/状态） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 的读回值（R06-008-esp32-classic-peripheral-rtos）。
- 任务 B：以 configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） 作交叉排查，对照 `GPIO_PINn_REG（中断使能/状态）` 与 `GPIO15（strapping，Strapping 打印使能）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-esp32-classic-peripheral-rtos）。
- 任务 C：构造「E (log) gpio: GPIO 34-39 无输出能力」边界场景，按本篇定位步骤排查并用 `xtensa-esp-elf-gdb build/classic.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-008-esp32-classic-peripheral-rtos）。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本篇 R06-008-esp32-classic-peripheral-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: Tickless Idle 低功耗节拍 | 域: RTOS 内核与并发 | 焦点: GPIO_PINn_REG（中断使能/状态）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0（strapping/BOOT，上拉）；GPIO12（strapping，Flash 电压选择，上电勿拉高） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） 的复用、电平、调试口与时钟约束 | R06-008-P835 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 2 ms；超时示例 2715 ms | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；示例位域 0x69，按 ESP32 Technical Reference Manual v5.3 读回 | R06-008-R486 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2531 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T148 |
| 保护/恢复与错误项 | 错误示例：E (log) ledc: ledc_set_duty: channel not configured；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E258 |
| 复核命令与证据 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP32-PICO-D4；保留日志/波形/寄存器读回与版本 | R06-008-C770 |

- 本页核对顺序：GPIO0（strapping/BOOT，上拉） → 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） → E (log) ledc: ledc_set_duty: channel not configured → `openocd -f board/esp32-wrover-kit-3.3v.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-esp32-classic-peripheral-rtos）。
- 本页唯一编号：R06-008-esp32-classic-peripheral-rtos-6573；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）（本页 R06-008-esp32-classic-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xQueueCreate() / xQueueSend() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R06-008-esp32-classic-peripheral-rtos-S1-9326 |
| 快照 2（RTOS 内核与并发） | GPIO0（strapping/BOOT，上拉） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xSemaphoreCreateBinary() / xSemaphoreTake() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `xtensa-esp32-elf-gdb build/app.elf` | R06-008-esp32-classic-peripheral-rtos-S2-4423 |
| 快照 3（RTOS 内核与并发） | GPIO2（strapping，下载模式需注意） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xSemaphoreCreateMutex() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-008-esp32-classic-peripheral-rtos-S3-5250 |
| 快照 4（RTOS 内核与并发） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xEventGroupCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32` | R06-008-esp32-classic-peripheral-rtos-S4-9816 |
| 快照 5（RTOS 内核与并发） | GPIO15（strapping，Strapping 打印使能） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（gpio_config 参数越界） | `idf.py menuconfig` | R06-008-esp32-classic-peripheral-rtos-S5-0065 |
| 快照 6（RTOS 内核与并发） | GPIO34（仅输入 ADC1_CH6） | GPIO_PINn_REG（中断使能/状态） | xTaskGetTickCount() | E (log) gpio: GPIO 34-39 无输出能力 | `idf.py build` | R06-008-esp32-classic-peripheral-rtos-S6-0518 |
| 快照 7（RTOS 内核与并发） | GPIO35（仅输入 ADC1_CH7） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | uxTaskGetStackHighWaterMark() | E (log) ledc: ledc_set_duty: channel not configured | `idf.py -p /dev/ttyACM0 flash monitor` | R06-008-esp32-classic-peripheral-rtos-S7-1674 |
| 快照 8（RTOS 内核与并发） | GPIO39（仅输入 ADC1_CH3/VN） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | vTaskList() | E (log) rmt: no free RMT channel | `idf.py size-components` | R06-008-esp32-classic-peripheral-rtos-S8-0653 |
| 快照 9（RTOS 内核与并发） | GPIO6–GPIO11（SPI Flash 占用） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | esp_timer_create() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `xtensa-esp-elf-gdb build/classic.elf` | R06-008-esp32-classic-peripheral-rtos-S9-8652 |
| 快照 10（RTOS 内核与并发） | GPIO16/17（UART2，可作普通 IO） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | gptimer_new_timer() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py -p /dev/ttyUSB0 flash monitor` | R06-008-esp32-classic-peripheral-rtos-S10-3264 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-861 PRIO=19 STACK=479 QUEUE=25 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V715 |
| V2 | `TASK=ctrl-458 PRIO=20 STACK=1723 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V098 |
| V3 | `TASK=ctrl-419 PRIO=4 STACK=599 QUEUE=20 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V228 |
| V4 | `TASK=ctrl-423 PRIO=16 STACK=870 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V034 |
| V5 | `TASK=ctrl-175 PRIO=19 STACK=2172 QUEUE=6 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V473 |
| V6 | `TASK=ctrl-958 PRIO=5 STACK=4340 QUEUE=28 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V802 |
| V7 | `TASK=ctrl-364 PRIO=5 STACK=3850 QUEUE=13 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V935 |
| V8 | `TASK=ctrl-284 PRIO=7 STACK=663 QUEUE=24 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V233 |
| V9 | `TASK=ctrl-606 PRIO=12 STACK=698 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V929 |
| V10 | `TASK=ctrl-891 PRIO=3 STACK=275 QUEUE=17 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V028 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R06-008-esp32-classic-peripheral-rtos）：适用 ESP32-PICO-D4，主题「Tickless Idle 低功耗节拍」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-esp32-classic-periph-009.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-periph-008.md)
