---
title: "ESP32-C2 API 对照速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-C2-DevKitM-1 · R06-006）"
description: "ESP32-C2 API 对照速查表：临界区与中断屏蔽（portENTER_CRITICAL）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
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
sheet_type: "API 对照"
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

# ESP32-C2 API 对照速查表：临界区与中断屏蔽（portENTER_CRITICAL）（ESP32-C2-DevKitM-1 · R06-006）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-esp32-others-api-interrupt

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R06-006-esp32-others-api-interrupt）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R06-006-esp32-others-api-interrupt）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R06-006-esp32-others-api-interrupt）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R06-006-esp32-others-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：临界区与中断屏蔽（portENTER_CRITICAL）（本页 R06-006-esp32-others-api-interrupt）
- 能力口径：ESP32-C2 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 120 MHz（CPU，APB/外设时钟按型号 TRM）（本页 R06-006-esp32-others-api-interrupt）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R06-006-esp32-others-api-interrupt）
- 核验日期：2026-12-17（本页 R06-006-esp32-others-api-interrupt）
- 本页编号：R06-006-esp32-others-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜临界区与中断屏蔽（portENTER_CRITICAL）**：ESP32-C2（适用 ESP32-C2-DevKitM-1）运用 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准），本页聚焦「临界区与中断屏蔽（portENTER_CRITICAL）」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-006-esp32-others-api-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与页首为准（本表 R06-006-esp32-others-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：GPIO 中断矩阵 + RISC-V 中断控制器（CLIC/PLIC 风格，按型号 TRM）；Interrupt Matrix 把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒； RISC-V 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界； 本篇焦点资源 `GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准）` 与 `中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）` 用于「临界区与中断屏蔽（portENTER_CRITICAL）」的最小复验；ESP32-C2 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 120 MHz（CPU，APB/外设时钟按型号 TRM）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-esp32-others-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜临界区与中断屏蔽（portENTER_CRITICAL）**：GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准）；GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-006-esp32-others-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜临界区与中断屏蔽（portENTER_CRITICAL）**：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；FreeRTOS 设置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 SDK 头文件比对（本表 R06-006-esp32-others-api-interrupt）。
5. **API/命令与工具链调用｜临界区与中断屏蔽（portENTER_CRITICAL）**：portYIELD_FROM_ISR()；portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()；代表性命令 `idf.py build`；以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-006-esp32-others-api-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 UART0 日志/下载与 EN 复位（中断调试时保留串口日志）、esp_intr_alloc() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-esp32-others-api-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-esp32-others-api-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 自带的 FreeRTOS，ESP32-C2 运用 ESP-IDF FreeRTOS 单核…；时钟树与定时源（时钟）：时钟树：120 MHz（CPU，APB/外设时钟按型号 TRM），主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设置项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-esp32-others-api-interrupt）。
8. **调试探针、仪器与接线/保护**：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-esp32-others-api-interrupt）。
9. **错误码与现场定位｜临界区与中断屏蔽（portENTER_CRITICAL）**：中断反复进入（未清 GPIO_STATUS 或外设中断标志）；Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOS 设定：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()` 和 `riscv32-esp-elf-gdb build/c2.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-esp32-others-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C2 为 RISC-V 单核 120 MHz，RAM 与外设规模较小，FreeRTOS 任务数量、栈与堆需按型号内存裁剪，无 SMP 多核；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 UART0 日志/下载与 EN 复位（中断调试时保留串口日志） 与 esp_intr_alloc()（本篇 R06-006-esp32-others-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C2 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-esp32-others-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-esp32-others-api-interrupt；依据 Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验） 与 Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验），并对照 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-esp32-others-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（临界区与中断屏蔽（portENTER_CRITICAL）） | `portYIELD_FROM_ISR()` | `中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）`（错误：中断反复进入（未清 GPIO_STATUS 或外设中断标志）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） |
| 中断优先级与响应 功能 2（临界区与中断屏蔽（portENTER_CRITICAL）） | `portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR()` | `FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()`（错误：Brownout detector was triggered（ISR 大电流/供电跌落）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） |
| 中断优先级与响应 功能 3（临界区与中断屏蔽（portENTER_CRITICAL）） | `taskENTER_CRITICAL() / taskEXIT_CRITICAL()` | `RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）`（错误：ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 |
| 中断优先级与响应 功能 4（临界区与中断屏蔽（portENTER_CRITICAL）） | `gpio_install_isr_service(ESP_INTR_FLAG_IRAM)` | `GPIO_INTR_ANYEDGE`（错误：E (log) gpio: Output is not enabled） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 UART0 日志/下载与 EN 复位（中断调试时保留串口日志） |
| 中断优先级与响应 功能 5（临界区与中断屏蔽（portENTER_CRITICAL）） | `gpio_install_isr_service()` | `GPIO_INTR_POSEDGE`（错误：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、返回值与重试；焦点 GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2 · ESP32-C2-DevKitM-1 · R06-006
// 主题: 临界区与中断屏蔽（portENTER_CRITICAL）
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

围绕 ESP32-C2 的「临界区与中断屏蔽（portENTER_CRITICAL）」，先在实板或仿真中复验 UART0 日志/下载与 EN 复位（中断调试时保留串口日志），再对照 esp_intr_alloc() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-006-esp32-others-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-esp32-others-api-interrupt）。

## 易错点与边界条件

- 中断反复进入（未清 GPIO_STATUS 或外设中断标志）（本篇 R06-006-esp32-others-api-interrupt 观察项）。
- Brownout detector was triggered（ISR 大电流/供电跌落）（本表 R06-006-esp32-others-api-interrupt 观察项）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围）（本篇 R06-006-esp32-others-api-interrupt 观察项）。
- 电气与实时边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「临界区与中断屏蔽（portENTER_CRITICAL）」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-006-esp32-others-api-interrupt）。
- 版本边界：R06-006-esp32-others-api-interrupt 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-esp32-others-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-esp32-others-api-interrupt 迁移前先核对「临界区与中断屏蔽（portENTER_CRITICAL）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART0 日志/下载与 EN 复位（中断调试时保留串口日志） 与 esp_intr_alloc()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「临界区与中断屏蔽（portENTER_CRITICAL）」在 UART0 日志/下载与 EN 复位（中断调试时保留串口日志） 上搭建最小复验，记录 `esptool.py --chip esp32c2 chip_id` 的输出，并查验 `GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）` 的读回值（R06-006-esp32-others-api-interrupt）。
- 任务 B：以 esp_intr_alloc() 作交叉查验，对照 `GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）` 与 `GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-esp32-others-api-interrupt）。
- 任务 C：构造「configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R06-006-esp32-others-api-interrupt）。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-006｜本表 R06-006-esp32-others-api-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 临界区与中断屏蔽（portENTER_CRITICAL） | 域: 中断优先级与响应 | 焦点: UART0 日志/下载与 EN 复位（中断调试时保留串口日志）
riscv32-esp-elf-gdb build/c2.elf
idf.py size-components
esptool.py --chip esp32c2 chip_id
idf.py menuconfig
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）；UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） 的复用、电平、调试口与时钟约束 | R06-006-P284 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 2889 ms | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） / GPIO_INTR_POSEDGE；示例位域 0x3F，按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 读回 | R06-006-R317 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 313 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T107 |
| 保护/恢复与错误项 | 错误示例：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E659 |
| 复核命令与证据 | `esptool.py --chip esp32c2 chip_id` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回与版本 | R06-006-C215 |

- 本页核对顺序：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） → RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） → E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） → `esptool.py --chip esp32c2 chip_id`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-esp32-others-api-interrupt）。
- 本页唯一编号：R06-006-esp32-others-api-interrupt-1513；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准）（本页 R06-006-esp32-others-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_INTR_NEGEDGE | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围） | `esptool.py --chip esp32c2 chip_id` | R06-006-esp32-others-api-interrupt-S1-9506 |
| 快照 2（中断优先级与响应） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | portYIELD_FROM_ISR() | E (log) gpio: Output is not enabled | `idf.py menuconfig` | R06-006-esp32-others-api-interrupt-S2-6649 |
| 快照 3（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py -p /dev/ttyACM0 flash monitor` | R06-006-esp32-others-api-interrupt-S3-3656 |
| 快照 4（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `idf.py build` | R06-006-esp32-others-api-interrupt-S4-0815 |
| 快照 5（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `riscv32-esp-elf-gdb build/c2.elf` | R06-006-esp32-others-api-interrupt-S5-4645 |
| 快照 6（中断优先级与响应） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | gpio_install_isr_service() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `idf.py size-components` | R06-006-esp32-others-api-interrupt-S6-2080 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | gpio_isr_handler_add() | Brownout detector was triggered（ISR 大电流/供电跌落） | `esptool.py --chip esp32c2 chip_id` | R06-006-esp32-others-api-interrupt-S7-4033 |
| 快照 8（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_INTR_ANYEDGE | gpio_isr_handler_remove() | ESP_ERR_INVALID_ARG（GPIO 编号超出 ESP32-C2 范围） | `idf.py menuconfig` | R06-006-esp32-others-api-interrupt-S8-1078 |
| 快照 9（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_INTR_POSEDGE | esp_intr_alloc() | E (log) gpio: Output is not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-006-esp32-others-api-interrupt-S9-0774 |
| 快照 10（中断优先级与响应） | GPIO0–GPIO5 等普通 IO（以封装/模组规格书为准） | GPIO_INTR_NEGEDGE | esp_intr_free() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-006-esp32-others-api-interrupt-S10-5722 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=6 GROUP=NVIC_2 LAT=22us FLAGS=0xEA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V367 |
| V2 | `IRQ=EXTI7 PRIO=13 GROUP=NVIC_1 LAT=36us FLAGS=0x41` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V034 |
| V3 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_1 LAT=27us FLAGS=0x31` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V008 |
| V4 | `IRQ=EXTI1 PRIO=6 GROUP=NVIC_2 LAT=36us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V568 |
| V5 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_3 LAT=9us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V938 |
| V6 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_2 LAT=49us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V195 |
| V7 | `IRQ=EXTI15 PRIO=11 GROUP=NVIC_0 LAT=22us FLAGS=0x65` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V128 |
| V8 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_3 LAT=9us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V612 |
| V9 | `IRQ=EXTI8 PRIO=12 GROUP=NVIC_2 LAT=40us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V906 |
| V10 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_1 LAT=29us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V718 |

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual（GPIO/中断/时钟/RTC 章节，2026-12 核验）
- Espressif ESP32-C2 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：FreeRTOS / Interrupts / GPTimer / Sleep Modes
- Espressif ESP32-C2 Errata List（2026-12 核验）

- 口径说明（R06-006-esp32-others-api-interrupt）：适用 ESP32-C2-DevKitM-1，主题「临界区与中断屏蔽（portENTER_CRITICAL）」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-esp32-others-api-007.md)
- [上一轮同类速查表 R05](./r05-esp32-others-api-006.md)
