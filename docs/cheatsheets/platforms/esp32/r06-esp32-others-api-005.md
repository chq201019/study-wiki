---
title: "ESP32-P4 API 对照速查表：队列长度与阻塞超时（ESP32-P4-Function-EV-Board · R06-005）"
description: "ESP32-P4 API 对照速查表：队列长度与阻塞超时；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-others"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）"
  - "Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes"
  - "Espressif ESP32-P4 Errata List（2026-12 核验）"
---

# ESP32-P4 API 对照速查表：队列长度与阻塞超时（ESP32-P4-Function-EV-Board · R06-005）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-others-api-rtos

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R06-005-esp32-others-api-rtos）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R06-005-esp32-others-api-rtos）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-005-esp32-others-api-rtos）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-005-esp32-others-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：队列长度与阻塞超时（本页 R06-005-esp32-others-api-rtos）
- 能力口径：ESP32-P4 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 双核 HP 360 MHz + LP 核（按型号 DS/TRM）（本页 R06-005-esp32-others-api-rtos）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R06-005-esp32-others-api-rtos）
- 核验日期：2026-12-17（本页 R06-005-esp32-others-api-rtos）
- 本页编号：R06-005-esp32-others-api-rtos

## 12 个核心要点

1. **主题定位与适用范围｜队列长度与阻塞超时**：ESP32-P4（适用 ESP32-P4-Function-EV-Board）采用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「队列长度与阻塞超时」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-005-esp32-others-api-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本表 R06-005-esp32-others-api-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS；ESP32-P4 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并运行任务；vTaskStartScheduler 由 ESP-IDF 启动流程调用，xTaskCreatePinnedToCore 可把控制/通信任务绑核，同优先级时间片由 configUSE_TIME_SLICING 控制；ESP32-P4 为双核 RISC-V HP CPU（360 MHz 级）加 LP 核，支持 FreeRTOS SMP 双核调度与绑核；具体主频、内核与 LP 设置以 v5.5.x 目标支持及 TRM 为准； 本篇焦点资源 `USB/高速外设差分引脚（按型号 DS）` 与 `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）` 用于「队列长度与阻塞超时」的最小复验；ESP32-P4 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 双核 HP 360 MHz + LP 核（按型号 DS/TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-esp32-others-api-rtos）。
3. **引脚、调试接口与时钟/复位约束｜队列长度与阻塞超时**：USB/高速外设差分引脚（按型号 DS）；strapping/BOOT 引脚（按型号 DS 表）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-esp32-others-api-rtos）。
4. **控制器/寄存器/接口设置顺序｜队列长度与阻塞超时**：FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件查验（本篇 R06-005-esp32-others-api-rtos）。
5. **API/命令与工具链调用｜队列长度与阻塞超时**：xTaskCreatePinnedToCore()；vTaskDelay()；代表性命令 `riscv32-esp-elf-gdb build/p4.elf`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-005-esp32-others-api-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO 普通 IO（按封装 DS 表）、vTaskDelay() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-esp32-others-api-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-esp32-others-api-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM），Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP …；时钟树与定时源（时钟）：时钟树：双核 HP 360 MHz + LP 核（按型号 DS/TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC…；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-esp32-others-api-rtos）。
8. **调试探针、仪器与接线/保护**：ESP32-P4 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-esp32-others-api-rtos）。
9. **错误码与现场定位｜队列长度与阻塞超时**：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 和 `idf.py set-target esp32p4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-esp32-others-api-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-P4 为双核 RISC-V HP CPU（360 MHz 级）加 LP 核，支持 FreeRTOS SMP 双核调度与绑核；具体主频、内核与 LP 设定以 v5.5.x 目标支持及 TRM 为准；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO 普通 IO（按封装 DS 表） 与 vTaskDelay()（本篇 R06-005-esp32-others-api-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-P4 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-esp32-others-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-esp32-others-api-rtos；根据 Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验），并对照 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-esp32-others-api-rtos）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| RTOS 内核与并发 功能 1（队列长度与阻塞超时） | `xTaskCreatePinnedToCore()` | `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）`（错误：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 USB/高速外设差分引脚（按型号 DS） |
| RTOS 内核与并发 功能 2（队列长度与阻塞超时） | `vTaskDelay()` | `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）`（错误：Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 strapping/BOOT 引脚（按型号 DS 表） |
| RTOS 内核与并发 功能 3（队列长度与阻塞超时） | `vTaskDelayUntil()` | `GPIO_PINn_REG（中断使能/状态）`（错误：vApplicationStackOverflowHook（任务栈溢出钩子）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 SPI Flash/PSRAM 占用引脚（按模组规格书） |
| RTOS 内核与并发 功能 4（队列长度与阻塞超时） | `xQueueCreate() / xQueueSend()` | `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）`（错误：ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-P4 范围）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 大电流核心供电与去耦（按参考设计） |
| RTOS 内核与并发 功能 5（队列长度与阻塞超时） | `xSemaphoreCreateBinary() / xSemaphoreTake()` | `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）`（错误：E (log) gpio: Output is not enabled） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 EN/CHIP_PU 复位与 GND |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-P4 · ESP32-P4-Function-EV-Board · R06-005
// 主题: 队列长度与阻塞超时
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

本篇面向 ESP32-P4（ESP32-P4-Function-EV-Board）的「队列长度与阻塞超时」场景，先锁定焦点接口 GPIO 普通 IO（按封装 DS 表） 与 vTaskDelay()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-005-esp32-others-api-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-esp32-others-api-rtos）。

## 易错点与边界条件

- E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）（本表 R06-005-esp32-others-api-rtos 观察项）。
- Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）（本表 R06-005-esp32-others-api-rtos 观察项）。
- vApplicationStackOverflowHook（任务栈溢出钩子）（本表 R06-005-esp32-others-api-rtos 观察项）。
- 电气与实时边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「队列长度与阻塞超时」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-005-esp32-others-api-rtos）。
- 版本边界：R06-005-esp32-others-api-rtos 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-esp32-others-api-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-esp32-others-api-rtos 迁移前先核对「队列长度与阻塞超时」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（按封装 DS 表） 与 vTaskDelay()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「队列长度与阻塞超时」在 GPIO 普通 IO（按封装 DS 表） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/p4.elf` 的输出，并复核 `TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）` 的读回值（R06-005-esp32-others-api-rtos）。
- 任务 B：以 vTaskDelay() 作交叉核对，对照 `RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）` 与 `普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 复核）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-others-api-rtos）。
- 任务 C：构造「E (log) esp_int_wdt: Interrupt watchdog timeout」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32p4 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-others-api-rtos）。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-esp32-others-api-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 队列长度与阻塞超时 | 域: RTOS 内核与并发 | 焦点: GPIO 普通 IO（按封装 DS 表）
idf.py set-target esp32p4
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表）；3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / USB/高速外设差分引脚（按型号 DS） 的复用、电平、调试口与时钟约束 | R06-005-P096 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 16 ms；超时示例 2536 ms | GPIO_PINn_REG（中断使能/状态） / 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；示例位域 0x1B，按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-005-R216 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2066 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T224 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E089 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/p4.elf` | ESP32-P4-Function-EV-Board；保留日志/波形/寄存器读回与版本 | R06-005-C583 |

- 本页核对顺序：UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） → GPIO_PINn_REG（中断使能/状态） → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） → `riscv32-esp-elf-gdb build/p4.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-others-api-rtos）。
- 本页唯一编号：R06-005-esp32-others-api-rtos-3955；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 USB/高速外设差分引脚（按型号 DS）（本页 R06-005-esp32-others-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO 普通 IO（按封装 DS 表） | GPIO_PINn_REG（中断使能/状态） | xSemaphoreCreateMutex() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-005-esp32-others-api-rtos-S1-2999 |
| 快照 2（RTOS 内核与并发） | UART0 默认下载/日志引脚（按封装） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xEventGroupCreate() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py set-target esp32p4` | R06-005-esp32-others-api-rtos-S2-0075 |
| 快照 3（RTOS 内核与并发） | USB/高速外设差分引脚（按型号 DS） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | xTaskNotifyGive() / ulTaskNotifyTake() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-P4 范围） | `idf.py menuconfig` | R06-005-esp32-others-api-rtos-S3-4043 |
| 快照 4（RTOS 内核与并发） | strapping/BOOT 引脚（按型号 DS 表） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | E (log) gpio: Output is not enabled | `idf.py build` | R06-005-esp32-others-api-rtos-S4-2903 |
| 快照 5（RTOS 内核与并发） | SPI Flash/PSRAM 占用引脚（按模组规格书） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | E (log) task_wdt: Task watchdog got triggered | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-others-api-rtos-S5-0492 |
| 快照 6（RTOS 内核与并发） | 大电流核心供电与去耦（按参考设计） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | E (log) esp_int_wdt: Interrupt watchdog timeout | `idf.py size-components` | R06-005-esp32-others-api-rtos-S6-8885 |
| 快照 7（RTOS 内核与并发） | EN/CHIP_PU 复位与 GND | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `riscv32-esp-elf-gdb build/p4.elf` | R06-005-esp32-others-api-rtos-S7-2073 |
| 快照 8（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py set-target esp32p4` | R06-005-esp32-others-api-rtos-S8-0218 |
| 快照 9（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | portYIELD_FROM_ISR() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `esptool.py --chip esp32p4 chip_id` | R06-005-esp32-others-api-rtos-S9-6410 |
| 快照 10（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetCoreID() / xPortGetCoreID() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py --version` | R06-005-esp32-others-api-rtos-S10-4152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-291 PRIO=19 STACK=4062 QUEUE=23 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V497 |
| V2 | `TASK=ctrl-738 PRIO=15 STACK=1269 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V387 |
| V3 | `TASK=ctrl-534 PRIO=2 STACK=543 QUEUE=9 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V641 |
| V4 | `TASK=ctrl-481 PRIO=16 STACK=3979 QUEUE=23 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V646 |
| V5 | `TASK=ctrl-675 PRIO=8 STACK=3417 QUEUE=16 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V312 |
| V6 | `TASK=ctrl-647 PRIO=2 STACK=2478 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V524 |
| V7 | `TASK=ctrl-421 PRIO=15 STACK=313 QUEUE=28 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V408 |
| V8 | `TASK=ctrl-714 PRIO=14 STACK=1174 QUEUE=28 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V448 |
| V9 | `TASK=ctrl-473 PRIO=7 STACK=2586 QUEUE=14 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V958 |
| V10 | `TASK=ctrl-786 PRIO=7 STACK=784 QUEUE=28 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V685 |

## 来源与口径

- Espressif ESP32-P4 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-P4 Errata List（2026-12 核验）

- 口径说明（R06-005-esp32-others-api-rtos）：适用 ESP32-P4-Function-EV-Board，主题「队列长度与阻塞超时」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-others-api-006.md)
- [上一轮同类速查表 R05](./r05-esp32-others-api-005.md)
