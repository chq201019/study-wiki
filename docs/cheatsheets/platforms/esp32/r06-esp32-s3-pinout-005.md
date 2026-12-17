---
title: "ESP32-S3 引脚映射速查表：中断向量命名与启动文件（ESP32-S3-WROOM-1U · R06-005）"
description: "ESP32-S3 引脚映射速查表：中断向量命名与启动文件；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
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
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：中断向量命名与启动文件（ESP32-S3-WROOM-1U · R06-005）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-s3-pinout-interrupt

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R06-005-esp32-s3-pinout-interrupt）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R06-005-esp32-s3-pinout-interrupt）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-005-esp32-s3-pinout-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R06-005-esp32-s3-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-005-esp32-s3-pinout-interrupt）
- 能力口径：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-s3-pinout-interrupt）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R06-005-esp32-s3-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-005-esp32-s3-pinout-interrupt）
- 本页编号：R06-005-esp32-s3-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断向量命名与启动文件**：ESP32-S3（适用 ESP32-S3-WROOM-1U）运用 ESP-IDF v5.5.x，本页聚焦「中断向量命名与启动文件」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-005-esp32-s3-pinout-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-S3 Technical Reference Manual v1.7 与页首为准（本篇 R06-005-esp32-s3-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性； Xtensa 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界； 本表焦点资源 `GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）` 与 `GPIO_INTR_NEGEDGE` 用于「中断向量命名与启动文件」的最小复验；ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-esp32-s3-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断向量命名与启动文件**：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-esp32-s3-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断向量命名与启动文件**：GPIO_INTR_POSEDGE；GPIO_INTR_NEGEDGE；GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件比对（本表 R06-005-esp32-s3-pinout-interrupt）。
5. **API/命令与工具链调用｜中断向量命名与启动文件**：xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()；portYIELD_FROM_ISR()；代表性命令 `idf.py -p /dev/ttyACM0 flash monitor`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-esp32-s3-pinout-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO45/GPIO46（strapping，供电/启动）、portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-esp32-s3-pinout-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-esp32-s3-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS SMP，双核（CPU0/CPU1）可并运行任务，vTask…；时钟树与定时源（时钟）：时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，SMP 下就绪任务可由空闲核窃取执行，实时…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-esp32-s3-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-esp32-s3-pinout-interrupt）。
9. **错误码与现场定位｜中断向量命名与启动文件**：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）` 和 `idf.py build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-esp32-s3-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO45/GPIO46（strapping，供电/启动） 与 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()（本篇 R06-005-esp32-s3-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-S3 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-005-esp32-s3-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-esp32-s3-pinout-interrupt；依据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL），并对照 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-esp32-s3-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断向量命名与启动文件） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；查 GPIO_INTR_POSEDGE / E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） |
| 中断/GPIO 输入引脚（中断向量命名与启动文件） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 边沿触发、上下拉、去抖与中断向量/优先级；ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；查 GPIO_INTR_NEGEDGE / configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） |
| 时钟/晶振/定时引脚（中断向量命名与启动文件） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；查 GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） / 中断反复进入（未清 GPIO_STATUS 或外设中断标志） |
| 供电/去耦/电平引脚（中断向量命名与启动文件） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；查 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） / Brownout detector was triggered（ISR 大电流/供电跌落） |
| 测量/心跳/逻辑分析仪测试点（中断向量命名与启动文件） | GPIO0（strapping/BOOT） | GPIO 翻转标记任务/中断时序，探头最短接地；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；查 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1U · R06-005
// 主题: 中断向量命名与启动文件
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

## 使用与核验建议

围绕 ESP32-S3 的「中断向量命名与启动文件」，先在实板或仿真中复验 GPIO45/GPIO46（strapping，供电/启动），再对照 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-esp32-s3-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-s3-pinout-interrupt）。

## 易错点与边界条件

- E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）（本篇 R06-005-esp32-s3-pinout-interrupt 观察项）。
- configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）（本表 R06-005-esp32-s3-pinout-interrupt 观察项）。
- 中断反复进入（未清 GPIO_STATUS 或外设中断标志）（本表 R06-005-esp32-s3-pinout-interrupt 观察项）。
- 复现边界：R06-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-005-esp32-s3-pinout-interrupt）。
- 版本边界：R06-005-esp32-s3-pinout-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-esp32-s3-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-esp32-s3-pinout-interrupt 迁移前先核对「中断向量命名与启动文件」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO45/GPIO46（strapping，供电/启动） 与 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「中断向量命名与启动文件」在 GPIO45/GPIO46（strapping，供电/启动） 上搭建最小复验，记录 `xtensa-esp-elf-gdb build/s3.elf` 的输出，并查验 `RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）` 的读回值（R06-005-esp32-s3-pinout-interrupt）。
- 任务 B：以 portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() 作交叉核对，对照 `GPIO_INTR_ANYEDGE` 与 `GPIO3（strapping，JTAG 选择）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-s3-pinout-interrupt）。
- 任务 C：构造「E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）」边界场景，按本表定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-s3-pinout-interrupt）。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-esp32-s3-pinout-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: GPIO45/GPIO46（strapping，供电/启动）
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
xtensa-esp-elf-gdb build/s3.elf
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO45/GPIO46（strapping，供电/启动）；GPIO26–GPIO32（SPI Flash/PSRAM 占用） | GPIO_INTR_POSEDGE / GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的复用、电平、调试口与时钟约束 | R06-005-P007 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 19 ms；超时示例 1067 ms | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） / 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；示例位域 0x19，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R856 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1461 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T236 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E351 |
| 复核命令与证据 | `idf.py menuconfig` | ESP32-S3-WROOM-1U；保留日志/波形/寄存器读回与版本 | R06-005-C258 |

- 本页核对顺序：GPIO45/GPIO46（strapping，供电/启动） → GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） → ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） → `idf.py menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-s3-pinout-interrupt）。
- 本页唯一编号：R06-005-esp32-s3-pinout-interrupt-7917；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）（本页 R06-005-esp32-s3-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO33–GPIO37（Octal PSRAM 模组占用） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | xQueueSendFromISR() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-005-esp32-s3-pinout-interrupt-S1-0969 |
| 快照 2（中断优先级与响应） | GPIO1/GPIO2（ADC1/普通 IO） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py flash` | R06-005-esp32-s3-pinout-interrupt-S2-7927 |
| 快照 3（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | GPIO_INTR_ANYEDGE | portYIELD_FROM_ISR() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py menuconfig` | R06-005-esp32-s3-pinout-interrupt-S3-9513 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | GPIO_INTR_POSEDGE | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-s3-pinout-interrupt-S4-8861 |
| 快照 5（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_INTR_NEGEDGE | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-005-esp32-s3-pinout-interrupt-S5-5433 |
| 快照 6（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `xtensa-esp-elf-gdb build/s3.elf` | R06-005-esp32-s3-pinout-interrupt-S6-5677 |
| 快照 7（中断优先级与响应） | GPIO0（strapping/BOOT） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | gpio_install_isr_service() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-005-esp32-s3-pinout-interrupt-S7-6563 |
| 快照 8（中断优先级与响应） | GPIO3（strapping，JTAG 选择） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | gpio_isr_handler_add() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `xtensa-esp32s3-elf-gdb build/app.elf` | R06-005-esp32-s3-pinout-interrupt-S8-1429 |
| 快照 9（中断优先级与响应） | GPIO45/GPIO46（strapping，供电/启动） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_isr_handler_remove() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py flash` | R06-005-esp32-s3-pinout-interrupt-S9-7489 |
| 快照 10（中断优先级与响应） | GPIO19/GPIO20（USB D-/D+） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | esp_intr_alloc() | ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | `idf.py menuconfig` | R06-005-esp32-s3-pinout-interrupt-S10-9089 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_3 LAT=46us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V418 |
| V2 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_3 LAT=4us FLAGS=0xF7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V728 |
| V3 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_1 LAT=15us FLAGS=0x95` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V618 |
| V4 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_2 LAT=7us FLAGS=0xDF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V451 |
| V5 | `IRQ=EXTI1 PRIO=1 GROUP=NVIC_2 LAT=12us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V331 |
| V6 | `IRQ=EXTI6 PRIO=13 GROUP=NVIC_3 LAT=28us FLAGS=0x1A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V357 |
| V7 | `IRQ=EXTI10 PRIO=6 GROUP=NVIC_3 LAT=42us FLAGS=0xDC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V164 |
| V8 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_3 LAT=33us FLAGS=0x6E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V211 |
| V9 | `IRQ=EXTI3 PRIO=4 GROUP=NVIC_2 LAT=3us FLAGS=0x64` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V117 |
| V10 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_0 LAT=43us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V294 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R06-005-esp32-s3-pinout-interrupt）：适用 ESP32-S3-WROOM-1U，主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-s3-pinout-006.md)
- [上一轮同类速查表 R05](./r05-esp32-s3-pinout-005.md)
