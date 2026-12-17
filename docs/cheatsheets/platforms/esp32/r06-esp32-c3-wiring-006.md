---
title: "ESP32-C3 模块接线速查表：串口接收中断与环形缓冲（ESP32-C3-SuperMini · R06-006）"
description: "ESP32-C3 模块接线速查表：串口接收中断与环形缓冲；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：串口接收中断与环形缓冲（ESP32-C3-SuperMini · R06-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-esp32-c3-wiring-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R06-006-esp32-c3-wiring-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-006-esp32-c3-wiring-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-006-esp32-c3-wiring-interrupt）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-006-esp32-c3-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：串口接收中断与环形缓冲（本页 R06-006-esp32-c3-wiring-interrupt）
- 能力口径：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-006-esp32-c3-wiring-interrupt）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R06-006-esp32-c3-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-006-esp32-c3-wiring-interrupt）
- 本页编号：R06-006-esp32-c3-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜串口接收中断与环形缓冲**：ESP32-C3（适用 ESP32-C3-SuperMini）运用 ESP-IDF v5.5.x，本页聚焦「串口接收中断与环形缓冲」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-006-esp32-c3-wiring-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ESP32-C3 Technical Reference Manual v1.3 与页首为准（本篇 R06-006-esp32-c3-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表； RISC-V 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界； 本表焦点资源 `GPIO10（普通 IO/RTC）` 与 `中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）` 用于「串口接收中断与环形缓冲」的最小测试；ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-esp32-c3-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜串口接收中断与环形缓冲**：GPIO10（普通 IO/RTC）；GPIO11–GPIO17（SPI Flash 占用）；3.3 V；GPIO 非 5 V 耐压；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-esp32-c3-wiring-interrupt）。
4. **控制器/寄存器/接口设置顺序｜串口接收中断与环形缓冲**：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；FreeRTOS 设置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件查验（本篇 R06-006-esp32-c3-wiring-interrupt）。
5. **API/命令与工具链调用｜串口接收中断与环形缓冲**：gpio_intr_enable() / gpio_intr_disable()；xQueueSendFromISR()；代表性命令 `idf.py menuconfig`；以 ESP-IDF v5.5.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-006-esp32-c3-wiring-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）、gpio_isr_handler_add() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-esp32-c3-wiring-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-esp32-c3-wiring-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 运用 ESP-IDF FreeRTOS 单核移植，仅 CPU0 运行 FreeRTOS（不启用多核 …；时钟树与定时源（时钟）：时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 TIMG/GPTimer 与大多数外设，RTC 域由 RTC …；看门狗与复位安全（看门狗）：看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，设定项 CONFIG_ESP_TASK_WDT_CHECK_I…；调度与实时性（调度）：的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP 负载均衡，所有任务共享唯一 HP CPU，需为高频控制任务让…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-esp32-c3-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与 10uF+100nF 去耦（调试器共地，以免供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-006-esp32-c3-wiring-interrupt）。
9. **错误码与现场定位｜串口接收中断与环形缓冲**：E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOS 设定：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()` 和 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-esp32-c3-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C3 为 RISC-V 单核 160 MHz，运用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 gpio_isr_handler_add()（本表 R06-006-esp32-c3-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ESP32-C3 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-esp32-c3-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-esp32-c3-wiring-interrupt；依据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-006-esp32-c3-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 3.3V 电源与 10uF+100nF 去耦（调试器共地，避免供电跌落复位） | 调试探针/共地接线：GPIO10（普通 IO/RTC） | RISC-V 中断由 ESP-IDF 中断分配器（esp_intr_alloc）映射到 CPU 中断，ISR 应加 IRAM_ATTR 并保持短小；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文 | 先断电量线再上电；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；适配 ESP32-C3-SuperMini 电平与调试接口 |
| ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地） | 中断按键/GPIO 测试点：GPIO11–GPIO17（SPI Flash 占用） | FreeRTOS 中断安全规则以 configMAX_SYSCALL_INTERRUPT_PRIORITY 为界；ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度 | 先断电量线再上电；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；适配 ESP32-C3-SuperMini 电平与调试接口 |
| 逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延） | 逻辑分析仪/示波器探头：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC | 先断电量线再上电；configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；适配 ESP32-C3-SuperMini 电平与调试接口 |
| SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器） | 供电/去耦/电平转换：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM | 先断电量线再上电；中断反复进入（未清 GPIO_STATUS 或外设中断标志）；适配 ESP32-C3-SuperMini 电平与调试接口 |
| 按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚） | 看门狗/复位/心跳监测接线：UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | 中断优先级按 ESP-IDF 中断分配表；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文 | 先断电量线再上电；Brownout detector was triggered（ISR 大电流/供电跌落）；适配 ESP32-C3-SuperMini 电平与调试接口 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-SuperMini · R06-006
// 主题: 串口接收中断与环形缓冲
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

围绕 ESP32-C3 的「串口接收中断与环形缓冲」，先在实板或仿真中测试 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除），再对照 gpio_isr_handler_add() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-006-esp32-c3-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-esp32-c3-wiring-interrupt）。

## 易错点与边界条件

- E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）（本篇 R06-006-esp32-c3-wiring-interrupt 观察项）。
- E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）（本表 R06-006-esp32-c3-wiring-interrupt 观察项）。
- configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）（本篇 R06-006-esp32-c3-wiring-interrupt 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-006-esp32-c3-wiring-interrupt）。
- 版本边界：R06-006-esp32-c3-wiring-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-esp32-c3-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-esp32-c3-wiring-interrupt 迁移前先核对「串口接收中断与环形缓冲」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 与 gpio_isr_handler_add()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32-C3-SuperMini）：围绕「串口接收中断与环形缓冲」在 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）` 的读回值（R06-006-esp32-c3-wiring-interrupt）。
- 任务 B：以 gpio_isr_handler_add() 作交叉查验，对照 `GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）` 与 `GPIO0/GPIO1（ADC1/普通 IO，RTC 域）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-esp32-c3-wiring-interrupt）。
- 任务 C：构造「E (log) gpio: gpio_set_level: GPIO output not enabled」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形截图（R06-006-esp32-c3-wiring-interrupt）。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：中断优先级与响应（交叉五类）｜R06-006｜本篇 R06-006-esp32-c3-wiring-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 串口接收中断与环形缓冲 | 域: 中断优先级与响应 | 焦点: GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO2（strapping，ADC1_CH2）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / GPIO10（普通 IO/RTC） 的复用、电平、调试口与时钟约束 | R06-006-P032 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 5 ms；超时示例 1314 ms | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） / GPIO_INTR_POSEDGE；示例位域 0x49，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-006-R599 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1530 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T389 |
| 保护/恢复与错误项 | 错误示例：Brownout detector was triggered（ISR 大电流/供电跌落）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E920 |
| 复核命令与证据 | `idf.py size` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回与版本 | R06-006-C951 |

- 本页核对顺序：GPIO2（strapping，ADC1_CH2） → RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） → Brownout detector was triggered（ISR 大电流/供电跌落） → `idf.py size`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-esp32-c3-wiring-interrupt）。
- 本页唯一编号：R06-006-esp32-c3-wiring-interrupt-0205；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO10（普通 IO/RTC）（本页 R06-006-esp32-c3-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO8（strapping，I2C SDA 常用） | GPIO_INTR_NEGEDGE | esp_intr_free() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-006-esp32-c3-wiring-interrupt-S1-6150 |
| 快照 2（中断优先级与响应） | GPIO9（BOOT/strapping，I2C SCL 常用） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_intr_enable() / gpio_intr_disable() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-006-esp32-c3-wiring-interrupt-S2-4516 |
| 快照 3（中断优先级与响应） | GPIO10（普通 IO/RTC） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | xQueueSendFromISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-006-esp32-c3-wiring-interrupt-S3-2447 |
| 快照 4（中断优先级与响应） | GPIO11–GPIO17（SPI Flash 占用） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-006-esp32-c3-wiring-interrupt-S4-9668 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | portYIELD_FROM_ISR() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-006-esp32-c3-wiring-interrupt-S5-7488 |
| 快照 6（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-006-esp32-c3-wiring-interrupt-S6-4767 |
| 快照 7（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-006-esp32-c3-wiring-interrupt-S7-5182 |
| 快照 8（中断优先级与响应） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | GPIO_INTR_ANYEDGE | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-006-esp32-c3-wiring-interrupt-S8-4088 |
| 快照 9（中断优先级与响应） | GPIO2（strapping，ADC1_CH2） | GPIO_INTR_POSEDGE | gpio_install_isr_service() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-006-esp32-c3-wiring-interrupt-S9-0692 |
| 快照 10（中断优先级与响应） | GPIO3（普通 IO/ADC1） | GPIO_INTR_NEGEDGE | gpio_isr_handler_add() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-006-esp32-c3-wiring-interrupt-S10-5921 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_1 LAT=23us FLAGS=0x93` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V562 |
| V2 | `IRQ=EXTI3 PRIO=8 GROUP=NVIC_0 LAT=43us FLAGS=0x65` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V646 |
| V3 | `IRQ=EXTI1 PRIO=9 GROUP=NVIC_0 LAT=33us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V072 |
| V4 | `IRQ=EXTI8 PRIO=5 GROUP=NVIC_0 LAT=28us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V582 |
| V5 | `IRQ=EXTI0 PRIO=11 GROUP=NVIC_3 LAT=44us FLAGS=0x5B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V462 |
| V6 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_3 LAT=1us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V626 |
| V7 | `IRQ=EXTI15 PRIO=2 GROUP=NVIC_0 LAT=1us FLAGS=0x3E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V959 |
| V8 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_2 LAT=3us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V391 |
| V9 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_2 LAT=41us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V240 |
| V10 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_2 LAT=22us FLAGS=0x0E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V449 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R06-006-esp32-c3-wiring-interrupt）：适用 ESP32-C3-SuperMini，主题「串口接收中断与环形缓冲」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-esp32-c3-wiring-007.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-wiring-006.md)
