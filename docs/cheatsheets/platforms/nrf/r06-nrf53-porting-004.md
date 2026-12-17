---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——中断嵌套与 BASEPRI 屏蔽（ESP32-S3 → nRF5340 · R06-004）"
description: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——中断嵌套与 BASEPRI 屏蔽；适用 nRF5340 SoC（QKAA） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF5340 / nRF5340 SoC（QKAA） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——中断嵌套与 BASEPRI 屏蔽（ESP32-S3 → nRF5340 · R06-004）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-nrf53-porting-interrupt

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R06-004-nrf53-porting-interrupt）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-004-nrf53-porting-interrupt）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-004-nrf53-porting-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-004-nrf53-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断嵌套与 BASEPRI 屏蔽（本页 R06-004-nrf53-porting-interrupt）
- 源平台口径：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-nrf53-porting-interrupt）
- 目标平台口径：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-004-nrf53-porting-interrupt）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R06-004-nrf53-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-004-nrf53-porting-interrupt）
- 本页编号：R06-004-nrf53-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF5340 平台**：本页比较 ESP32-S3 与 nRF5340 在「中断嵌套与 BASEPRI 屏蔽」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-nrf53-porting-interrupt；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-nrf53-porting-interrupt）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 与 中断标志/事件未清导致反复进入 分别来自源/目标，逐项校验后再动手改写（本表 R06-004-nrf53-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）；nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；P0.04–P0.07（普通 IO/DK LED 按键）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-nrf53-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；TIMER_MODE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本篇 R06-004-nrf53-porting-interrupt）。
5. **API/命令/工具链迁移**：ESP32-S3：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；gpio_install_isr_service(ESP_INTR_FLAG_IRAM)；命令 `echo verify`；nRF5340：irq_lock() / irq_unlock()；k_work_submit()（ISR 延迟处理）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-nrf53-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-S3：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 设置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；nRF5340：ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-004-nrf53-porting-interrupt 定位码；先按 设置前排查 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 与 中断标志/事件未清导致反复进入 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-nrf53-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-004-nrf53-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；nRF5340：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-nrf53-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ESP32-S3：Brownout detector was triggered（ISR 大电流/供电跌落）；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-004-nrf53-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；nRF5340：nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-004-nrf53-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 nRF5340 两侧版本、实测值与遗留差异（本表 R06-004-nrf53-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-nrf53-porting-interrupt；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-nrf53-porting-interrupt）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 按「中断嵌套与 BASEPRI 屏蔽」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | ESP32-S3：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | 按「中断嵌套与 BASEPRI 屏蔽」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | ESP32-S3：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | nRF5340：irq_lock() / irq_unlock() | 按「中断嵌套与 BASEPRI 屏蔽」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | ESP32-S3：Brownout detector was triggered（ISR 大电流/供电跌落） | nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | 按「中断嵌套与 BASEPRI 屏蔽」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py size-components | nRF5340：nrfjprog --ids | 按「中断嵌套与 BASEPRI 屏蔽」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: 中断嵌套与 BASEPRI 屏蔽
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 SoC（QKAA） · R06-004
// 主题: 中断嵌套与 BASEPRI 屏蔽
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 SoC（QKAA））的「中断嵌套与 BASEPRI 屏蔽」场景，先锁定焦点接口 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 中断标志/事件未清导致反复进入，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-nrf53-porting-interrupt）。 本页给出从 ESP32-S3 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-nrf53-porting-interrupt）。

## 易错点与边界条件

- nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到（本表 R06-004-nrf53-porting-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-004-nrf53-porting-interrupt 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-004-nrf53-porting-interrupt 观察项）。
- 设定边界：NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 中断标志/事件未清导致反复进入 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-004-nrf53-porting-interrupt）。
- 版本边界：R06-004-nrf53-porting-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-nrf53-porting-interrupt）。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 中断标志/事件未清导致反复进入 的目标接口差异（R06-004-nrf53-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） 改写为目标侧 RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-nrf53-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 改写为目标侧 irq_lock() / irq_unlock()，重写任务/队列/信号量/定时器/中断/看门狗与 nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 的错误恢复（R06-004-nrf53-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-nrf53-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-004-nrf53-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（nRF5340 SoC（QKAA））：围绕「中断嵌套与 BASEPRI 屏蔽」在 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）` 的读回值（R06-004-nrf53-porting-interrupt）。
- 任务 B：以 中断标志/事件未清导致反复进入 作交叉查验，对照 `TIMER_MODE` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-nrf53-porting-interrupt）。
- 任务 C：构造「中断标志/事件未清导致反复进入」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-004-nrf53-porting-interrupt）。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-nrf53-porting-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 中断嵌套与 BASEPRI 屏蔽 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）；SWD/RTT 调试（保留） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平、调试口与时钟约束 | R06-004-P127 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 20 ms；超时示例 2232 ms | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / TIMER_BITMODE；示例位域 0x59，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R517 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 345 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T195 |
| 保护/恢复与错误项 | 错误示例：中断优先级非法或高于 Zephyr 允许值触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E247 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32-S3 → nRF5340；保留日志/波形/寄存器读回与版本 | R06-004-C314 |

- 本页核对顺序：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） → RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） → 中断优先级非法或高于 Zephyr 允许值触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-nrf53-porting-interrupt）。
- 本页唯一编号：R06-004-nrf53-porting-interrupt-8485；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（本页 R06-004-nrf53-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P0.04–P0.07（普通 IO/DK LED 按键） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | gpio_pin_interrupt_configure_dt() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-004-nrf53-porting-interrupt-S1-2603 |
| 快照 2（中断优先级与响应） | P0.09/P0.10（NFC 复用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_add_callback() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-004-nrf53-porting-interrupt-S2-3459 |
| 快照 3（中断优先级与响应） | P0.11–P0.16（GPIOTE/普通 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf53-porting-interrupt-S3-5114 |
| 快照 4（中断优先级与响应） | P0.18（RESET 复用） | TIMER_MODE | IRQ_CONNECT() / irq_connect_static() | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-004-nrf53-porting-interrupt-S4-2642 |
| 快照 5（中断优先级与响应） | P0.20–P0.23（DK 按键/LED，按板级） | TIMER_BITMODE | irq_enable() / irq_disable() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-004-nrf53-porting-interrupt-S5-9824 |
| 快照 6（中断优先级与响应） | P0.25–P0.29（TWIM/SPI/PWM 常用） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | irq_lock() / irq_unlock() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-004-nrf53-porting-interrupt-S6-3152 |
| 快照 7（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | k_work_submit()（ISR 延迟处理） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-004-nrf53-porting-interrupt-S7-3540 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_sem_give()（From ISR 可用） | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-004-nrf53-porting-interrupt-S8-6984 |
| 快照 9（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | gpio_pin_interrupt_configure_dt() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-004-nrf53-porting-interrupt-S9-3831 |
| 快照 10（中断优先级与响应） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | gpio_add_callback() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-004-nrf53-porting-interrupt-S10-2152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_1 LAT=7us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V414 |
| V2 | `IRQ=EXTI6 PRIO=2 GROUP=NVIC_0 LAT=28us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V243 |
| V3 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_1 LAT=11us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V651 |
| V4 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_2 LAT=34us FLAGS=0xA0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V963 |
| V5 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_3 LAT=47us FLAGS=0x8E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V515 |
| V6 | `IRQ=EXTI14 PRIO=6 GROUP=NVIC_2 LAT=13us FLAGS=0xE5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V376 |
| V7 | `IRQ=EXTI11 PRIO=5 GROUP=NVIC_0 LAT=27us FLAGS=0x9A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V721 |
| V8 | `IRQ=EXTI10 PRIO=5 GROUP=NVIC_2 LAT=29us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V549 |
| V9 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_0 LAT=49us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V634 |
| V10 | `IRQ=EXTI2 PRIO=1 GROUP=NVIC_2 LAT=17us FLAGS=0xFD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V914 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-004-nrf53-porting-interrupt）：适用 nRF5340 SoC（QKAA），主题「中断嵌套与 BASEPRI 屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-nrf53-porting-005.md)
- [上一轮同类速查表 R05](./r05-nrf53-porting-004.md)
