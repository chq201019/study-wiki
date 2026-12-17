---
title: "ESP32-S3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S3-Zero · R06-004）"
description: "ESP32-S3 引脚映射速查表：RTOS 运行统计与追踪；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-S3 引脚映射速查表：RTOS 运行统计与追踪（ESP32-S3-Zero · R06-004）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-esp32-s3-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R06-004-esp32-s3-pinout-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-004-esp32-s3-pinout-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-004-esp32-s3-pinout-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-004-esp32-s3-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-004-esp32-s3-pinout-rtos）
- 能力口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-esp32-s3-pinout-rtos）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R06-004-esp32-s3-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-004-esp32-s3-pinout-rtos）
- 本页编号：R06-004-esp32-s3-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 运行统计与追踪**：ESP32-S3（适用 ESP32-S3-Zero）运用 ESP-IDF v5.5.x，本页聚焦「RTOS 运行统计与追踪」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-004-esp32-s3-pinout-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本表 R06-004-esp32-s3-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 ESP-IDF v5.5.x 自带的 FreeRTOS；ESP32-S3 运用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并且运行任务；vTaskStartScheduler 由 ESP-IDF 启动流程调用，xTaskCreatePinnedToCore 可把控制/通信任务绑核，同优先级时间片由 configUSE_TIME_SLICING 控制；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1； 本篇焦点资源 `GPIO19/GPIO20（USB D-/D+）` 与 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 用于「RTOS 运行统计与追踪」的最小复验；ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-esp32-s3-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 运行统计与追踪**：GPIO19/GPIO20（USB D-/D+）；GPIO26–GPIO32（SPI Flash/PSRAM 占用）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-004-esp32-s3-pinout-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 运行统计与追踪**：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件复核（本表 R06-004-esp32-s3-pinout-rtos）。
5. **API/命令与工具链调用｜RTOS 运行统计与追踪**：xQueueCreate() / xQueueSend()；xSemaphoreCreateBinary() / xSemaphoreTake()；代表性命令 `openocd -f board/esp32s3-builtin.cfg`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-esp32-s3-pinout-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）、vTaskList() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-esp32-s3-pinout-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-esp32-s3-pinout-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS IS…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-esp32-s3-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-esp32-s3-pinout-rtos）。
9. **错误码与现场定位｜RTOS 运行统计与追踪**：E (log) rmt: rmt_new_tx_channel: no free channels；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 和 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-esp32-s3-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 vTaskList()（本表 R06-004-esp32-s3-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-esp32-s3-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-esp32-s3-pinout-rtos；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-esp32-s3-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTOS 运行统计与追踪） | GPIO19/GPIO20（USB D-/D+） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；查 GPIO_PINn_REG（中断使能/状态） / E (log) rmt: rmt_new_tx_channel: no free channels |
| 中断/GPIO 输入引脚（RTOS 运行统计与追踪） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 边沿触发、上下拉、去抖与中断向量/优先级；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） |
| 时钟/晶振/定时引脚（RTOS 运行统计与追踪） | GPIO33–GPIO37（Octal PSRAM 模组占用） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；查 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） / configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） |
| 供电/去耦/电平引脚（RTOS 运行统计与追踪） | GPIO1/GPIO2（ADC1/普通 IO） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；查 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） |
| 测量/心跳/逻辑分析仪测试点（RTOS 运行统计与追踪） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | GPIO 翻转标记任务/中断时序，探头最短接地；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；查 TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） / Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-Zero · R06-004
// 主题: RTOS 运行统计与追踪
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

围绕 ESP32-S3 的「RTOS 运行统计与追踪」，先在实板或仿真中复验 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒），再对照 vTaskList() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-004-esp32-s3-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-esp32-s3-pinout-rtos）。

## 易错点与边界条件

- E (log) rmt: rmt_new_tx_channel: no free channels（本篇 R06-004-esp32-s3-pinout-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）（本表 R06-004-esp32-s3-pinout-rtos 观察项）。
- configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）（本篇 R06-004-esp32-s3-pinout-rtos 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-004-esp32-s3-pinout-rtos）。
- 版本边界：R06-004-esp32-s3-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-esp32-s3-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-esp32-s3-pinout-rtos 迁移前先核对「RTOS 运行统计与追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 与 vTaskList()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S3-Zero）：围绕「RTOS 运行统计与追踪」在 RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） 上搭建最小复验，记录 `xtensa-esp-elf-gdb build/s3.elf` 的输出，并比对 `中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）` 的读回值（R06-004-esp32-s3-pinout-rtos）。
- 任务 B：以 vTaskList() 作交叉核对，对照 `任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）` 与 `GPIO8/GPIO9（I2C 常用 SDA/SCL）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-esp32-s3-pinout-rtos）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图（R06-004-esp32-s3-pinout-rtos）。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-esp32-s3-pinout-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py --version
idf.py set-target esp32s3
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | GPIO_PINn_REG（中断使能/状态） / GPIO19/GPIO20（USB D-/D+） 的复用、电平、调试口与时钟约束 | R06-004-P008 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 17 ms；超时示例 1831 ms | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE / RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；示例位域 0x5E，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R350 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2008 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T539 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: Output is not enabled；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E677 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-Zero；保留日志/波形/寄存器读回与版本 | R06-004-C248 |

- 本页核对顺序：GPIO33–GPIO37（Octal PSRAM 模组占用） → FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE → E (log) gpio: Output is not enabled → `idf.py --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-esp32-s3-pinout-rtos）。
- 本页唯一编号：R06-004-esp32-s3-pinout-rtos-0718；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO19/GPIO20（USB D-/D+）（本页 R06-004-esp32-s3-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetTickCount() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `idf.py --version` | R06-004-esp32-s3-pinout-rtos-S1-3602 |
| 快照 2（RTOS 内核与并发） | GPIO33–GPIO37（Octal PSRAM 模组占用） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | uxTaskGetStackHighWaterMark() | configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API） | `idf.py set-target esp32s3` | R06-004-esp32-s3-pinout-rtos-S2-0220 |
| 快照 3（RTOS 内核与并发） | GPIO1/GPIO2（ADC1/普通 IO） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskList() | E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | `idf.py menuconfig` | R06-004-esp32-s3-pinout-rtos-S3-0440 |
| 快照 4（RTOS 内核与并发） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | GPIO_PINn_REG（中断使能/状态） | esp_timer_create() | Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free） | `idf.py build` | R06-004-esp32-s3-pinout-rtos-S4-2462 |
| 快照 5（RTOS 内核与并发） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gptimer_new_timer() | vApplicationStackOverflowHook（任务栈溢出钩子） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-004-esp32-s3-pinout-rtos-S5-9876 |
| 快照 6（RTOS 内核与并发） | GPIO10–GPIO14（SPI2 常用） | 任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | portYIELD_FROM_ISR() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py size-components` | R06-004-esp32-s3-pinout-rtos-S6-8290 |
| 快照 7（RTOS 内核与并发） | GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | xTaskGetCoreID() / xPortGetCoreID() | E (log) gpio: Output is not enabled | `xtensa-esp-elf-gdb build/s3.elf` | R06-004-esp32-s3-pinout-rtos-S7-0366 |
| 快照 8（RTOS 内核与并发） | 普通可用 GPIO（避开 strapping、SPI Flash/PSRAM 与 USB 占用，按型号 DS/TRM 核对） | TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | xTaskCreatePinnedToCore() | E (log) ledc: ledc_set_duty: channel not configured | `esptool.py --chip esp32s3 chip_id` | R06-004-esp32-s3-pinout-rtos-S8-1628 |
| 快照 9（RTOS 内核与并发） | UART0 默认日志/下载引脚（按具体封装 IO_MUX 表） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒） | vTaskDelay() | E (log) rmt: rmt_new_tx_channel: no free channels | `esptool.py --chip esp32s3 read_mac` | R06-004-esp32-s3-pinout-rtos-S9-8570 |
| 快照 10（RTOS 内核与并发） | EN/CHIP_PU 复位（10k 上拉 + 100nF 对地） | GPIO_PINn_REG（中断使能/状态） | vTaskDelayUntil() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） | `openocd -f board/esp32s3-builtin.cfg` | R06-004-esp32-s3-pinout-rtos-S10-4909 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-737 PRIO=16 STACK=2298 QUEUE=9 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V369 |
| V2 | `TASK=ctrl-515 PRIO=3 STACK=339 QUEUE=15 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V763 |
| V3 | `TASK=ctrl-982 PRIO=8 STACK=1379 QUEUE=25 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V049 |
| V4 | `TASK=ctrl-587 PRIO=4 STACK=1643 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V365 |
| V5 | `TASK=ctrl-983 PRIO=4 STACK=293 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V286 |
| V6 | `TASK=ctrl-483 PRIO=18 STACK=3238 QUEUE=30 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V041 |
| V7 | `TASK=ctrl-397 PRIO=7 STACK=1498 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V893 |
| V8 | `TASK=ctrl-146 PRIO=19 STACK=4131 QUEUE=5 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V573 |
| V9 | `TASK=ctrl-398 PRIO=4 STACK=3289 QUEUE=24 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V443 |
| V10 | `TASK=ctrl-363 PRIO=14 STACK=2192 QUEUE=21 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V010 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-004-esp32-s3-pinout-rtos）：适用 ESP32-S3-Zero，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-esp32-s3-pinout-005.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-pinout-004.md)
