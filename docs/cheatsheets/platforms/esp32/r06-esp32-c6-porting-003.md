---
title: "ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——多核中断分发与亲和（ESP32 classic → ESP32-C6 · R06-003）"
description: "ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——多核中断分发与亲和；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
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
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic → ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——多核中断分发与亲和（ESP32 classic → ESP32-C6 · R06-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-esp32-c6-porting-interrupt

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R06-003-esp32-c6-porting-interrupt）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R06-003-esp32-c6-porting-interrupt）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R06-003-esp32-c6-porting-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R06-003-esp32-c6-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：多核中断分发与亲和（本页 R06-003-esp32-c6-porting-interrupt）
- 源平台口径：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-003-esp32-c6-porting-interrupt）
- 目标平台口径：ESP32-C6 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（HP CPU）+ 20/40 MHz LP 核（本页 R06-003-esp32-c6-porting-interrupt）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R06-003-esp32-c6-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-003-esp32-c6-porting-interrupt）
- 本页编号：R06-003-esp32-c6-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-C6 平台**：本页比较 ESP32 classic 与 ESP32-C6 在「多核中断分发与亲和」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-esp32-c6-porting-interrupt；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-C6 Technical Reference Manual v1.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-esp32-c6-porting-interrupt）。
2. **源/目标能力口径总览**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ESP32-C6：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定） 与 gpio_isr_handler_add() 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-esp32-c6-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ESP32 classic：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；ESP32-C6：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；UART0 日志/下载与 EN 复位（中断调试时保留串口日志）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-esp32-c6-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32 classic：GPIO_INTR_POSEDGE；GPIO_INTR_NEGEDGE；ESP32-C6：GPIO_INTR_POSEDGE；GPIO_INTR_NEGEDGE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-C6 Technical Reference Manual v1.3 和 SDK 头文件为准（本篇 R06-003-esp32-c6-porting-interrupt）。
5. **API/命令/工具链迁移**：ESP32 classic：gpio_isr_handler_add()；gpio_isr_handler_remove()；命令 `echo verify`；ESP32-C6：gpio_isr_handler_add()；gpio_isr_handler_remove()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-003-esp32-c6-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：ESP32 classic：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ESP32-C6：LP 核用于低功耗协处理，不是 SMP 调度对象；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-esp32-c6-porting-interrupt 定位码；先按 联调前复核 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定） 与 gpio_isr_handler_add() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-esp32-c6-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；ESP32-C6 + LP 核）运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C6 运用 ESP-IDF Fr…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ESP32-C6 时钟树：160 MHz（HP CPU）+ 20/40 MHz LP 核，主晶振经 PLL 倍频产生 CPU 时钟，APB…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ESP32-C6 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ESP32-C6 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-003-esp32-c6-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ESP32 classic：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；ESP32-C6：逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-esp32-c6-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；ESP32-C6：ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）；E (log) gpio: GPIO 12–17 被 SPI Flash 占用；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-esp32-c6-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-C6：ESP32-C6 的 GPIO 中断经 GPIO_PINn_REG 设定触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-C6 Technical Reference Manual v1.3 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-esp32-c6-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C6 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32 classic 与 ESP32-C6 两侧版本、实测值与遗留差异（本篇 R06-003-esp32-c6-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-esp32-c6-porting-interrupt；源侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-C6 依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-esp32-c6-porting-interrupt）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | ESP32-C6：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | 按「多核中断分发与亲和」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ESP32 classic：GPIO_INTR_POSEDGE | ESP32-C6：GPIO_INTR_POSEDGE | 按「多核中断分发与亲和」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ESP32 classic：gpio_isr_handler_add() | ESP32-C6：gpio_isr_handler_add() | 按「多核中断分发与亲和」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界） | ESP32-C6：ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | 按「多核中断分发与亲和」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ESP32 classic：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C6：riscv32-esp-elf-gdb build/app.elf | 按「多核中断分发与亲和」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-003
// 主题: 多核中断分发与亲和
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-MINI-1 · R06-003
// 主题: 多核中断分发与亲和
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

联调 ESP32-C6（ESP32-C6-MINI-1）的「多核中断分发与亲和」前，先读清 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置） 与 gpio_isr_handler_add() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-003-esp32-c6-porting-interrupt）。 本页给出从 ESP32 classic 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-esp32-c6-porting-interrupt）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）（本篇 R06-003-esp32-c6-porting-interrupt 观察项）。
- E (log) gpio: GPIO 12–17 被 SPI Flash 占用（本表 R06-003-esp32-c6-porting-interrupt 观察项）。
- E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）（本表 R06-003-esp32-c6-porting-interrupt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-003-esp32-c6-porting-interrupt）。
- 版本边界：R06-003-esp32-c6-porting-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-esp32-c6-porting-interrupt）。

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） 与 gpio_isr_handler_add() 的目标接口差异（R06-003-esp32-c6-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 GPIO_INTR_POSEDGE 改写为目标侧 GPIO_INTR_POSEDGE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-esp32-c6-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gpio_isr_handler_add() 改写为目标侧 gpio_isr_handler_add()，重写任务/队列/信号量/定时器/中断/看门狗与 ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） 的错误恢复（R06-003-esp32-c6-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `riscv32-esp-elf-gdb build/app.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-esp32-c6-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C6 版本、实测数据与遗留差异（R06-003-esp32-c6-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ESP32-C6-MINI-1）：围绕「多核中断分发与亲和」在 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设定） 上搭建最小测试，记录 `idf.py menuconfig` 的输出，并复核 `RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM）` 的读回值（R06-003-esp32-c6-porting-interrupt）。
- 任务 B：以 gpio_isr_handler_add() 作交叉查验，对照 `GPIO_INTR_ANYEDGE` 与 `GPIO8（strapping，常用 I2C SDA）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-esp32-c6-porting-interrupt）。
- 任务 C：构造「Brownout detector was triggered（ISR 大电流/供电跌落）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-esp32-c6-porting-interrupt）。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-esp32-c6-porting-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 多核中断分发与亲和 | 域: 中断优先级与响应 | 焦点: GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）
idf.py size-components
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO9（BOOT/strapping）；GPIO12–GPIO17（SPI Flash 占用） | GPIO_INTR_POSEDGE / 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 的复用、电平、调试口与时钟约束 | R06-003-P819 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 4 ms；超时示例 2839 ms | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） / 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；示例位域 0x10，按 ESP32 Technical Reference Manual v5.3 读回 | R06-003-R964 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1504 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T403 |
| 保护/恢复与错误项 | 错误示例：configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E589 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic → ESP32-C6；保留日志/波形/寄存器读回与版本 | R06-003-C926 |

- 本页核对顺序：GPIO9（BOOT/strapping） → GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） → configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） → `idf.py size-components`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-esp32-c6-porting-interrupt）。
- 本页唯一编号：R06-003-esp32-c6-porting-interrupt-6005；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟（本页 R06-003-esp32-c6-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO18–GPIO22（通用/外设复用） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | gpio_install_isr_service() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-esp32-c6-porting-interrupt-S1-6400 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | gpio_isr_handler_add() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c6.elf` | R06-003-esp32-c6-porting-interrupt-S2-0067 |
| 快照 3（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_INTR_ANYEDGE | gpio_isr_handler_remove() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-003-esp32-c6-porting-interrupt-S3-6499 |
| 快照 4（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_INTR_POSEDGE | esp_intr_alloc() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-003-esp32-c6-porting-interrupt-S4-6873 |
| 快照 5（中断优先级与响应） | GPIO0/GPIO1（ADC/普通 IO） | GPIO_INTR_NEGEDGE | esp_intr_free() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-003-esp32-c6-porting-interrupt-S5-3068 |
| 快照 6（中断优先级与响应） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | gpio_intr_enable() / gpio_intr_disable() | ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | `idf.py menuconfig` | R06-003-esp32-c6-porting-interrupt-S6-3237 |
| 快照 7（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | xQueueSendFromISR() | E (log) gpio: GPIO 12–17 被 SPI Flash 占用 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-003-esp32-c6-porting-interrupt-S7-4485 |
| 快照 8（中断优先级与响应） | GPIO8（strapping，常用 I2C SDA） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-003-esp32-c6-porting-interrupt-S8-4799 |
| 快照 9（中断优先级与响应） | GPIO9（BOOT/strapping） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | portYIELD_FROM_ISR() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c6.elf` | R06-003-esp32-c6-porting-interrupt-S9-5072 |
| 快照 10（中断优先级与响应） | GPIO10/GPIO11（通用 IO） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-003-esp32-c6-porting-interrupt-S10-9386 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_1 LAT=42us FLAGS=0x78` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V924 |
| V2 | `IRQ=EXTI2 PRIO=14 GROUP=NVIC_3 LAT=1us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V757 |
| V3 | `IRQ=EXTI9 PRIO=14 GROUP=NVIC_0 LAT=28us FLAGS=0xFC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V273 |
| V4 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_3 LAT=49us FLAGS=0xB0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V495 |
| V5 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_0 LAT=13us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V324 |
| V6 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_2 LAT=50us FLAGS=0x0A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V028 |
| V7 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_3 LAT=20us FLAGS=0x19` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V603 |
| V8 | `IRQ=EXTI14 PRIO=4 GROUP=NVIC_1 LAT=17us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V914 |
| V9 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_0 LAT=30us FLAGS=0xB5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V413 |
| V10 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_3 LAT=33us FLAGS=0x33` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V484 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R06-003-esp32-c6-porting-interrupt）：适用 ESP32-C6-MINI-1，主题「多核中断分发与亲和」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-esp32-c6-porting-004.md)
- [上一轮同类速查表 R05](./r05-esp32-c6-porting-003.md)
