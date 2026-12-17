---
title: "ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——中断标志清除与重复进入（RP2040 → ESP32-C3 · R06-005）"
description: "ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——中断标志清除与重复进入；适用 ESP32-C3-WROOM-02 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-C3 / ESP32-C3-WROOM-02 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——中断标志清除与重复进入（RP2040 → ESP32-C3 · R06-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-esp32-c3-porting-interrupt

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R06-005-esp32-c3-porting-interrupt）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R06-005-esp32-c3-porting-interrupt）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-005-esp32-c3-porting-interrupt）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R06-005-esp32-c3-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志清除与重复进入（本页 R06-005-esp32-c3-porting-interrupt）
- 源平台口径：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-005-esp32-c3-porting-interrupt）
- 目标平台口径：ESP32-C3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-005-esp32-c3-porting-interrupt）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R06-005-esp32-c3-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-005-esp32-c3-porting-interrupt）
- 本页编号：R06-005-esp32-c3-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-C3 平台**：本页比较 RP2040 与 ESP32-C3 在「中断标志清除与重复进入」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-esp32-c3-porting-interrupt；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32-C3 Technical Reference Manual v1.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-esp32-c3-porting-interrupt）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 IO_IRQ_BANK0 与 gpio_isr_handler_add() 分别来自源/目标，逐项查明后再动手改写（本表 R06-005-esp32-c3-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；GPIO4/GPIO5（I2C0 SDA/SCL）；ESP32-C3：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置）；调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-esp32-c3-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动）；NVIC->ISER / IPR（使能与优先级）；ESP32-C3：GPIO_INTR_NEGEDGE；GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32-C3 Technical Reference Manual v1.3 和 SDK 头文件为准（本表 R06-005-esp32-c3-porting-interrupt）。
5. **API/命令/工具链迁移**：RP2040：gpio_set_irq_enabled()；gpio_acknowledge_irq()；命令 `echo verify`；ESP32-C3：gpio_intr_enable() / gpio_intr_disable()；xQueueSendFromISR()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-005-esp32-c3-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：RP2040：SDK 的 alarm 池、PIO 与 DMA 中断也会占用 NVIC 通道，实时任务优先级规划时需统一列出所有中断源；ESP32-C3：ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-005-esp32-c3-porting-interrupt 定位码；先按 量产签核前复核 IO_IRQ_BANK0 与 gpio_isr_handler_add() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-005-esp32-c3-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；ESP32-C3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-C3 采用 ESP-IDF FreeRTOS …；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-005-esp32-c3-porting-interrupt）。
8. **模块接线与电源/保护迁移**：RP2040：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；ESP32-C3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-C3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-esp32-c3-porting-interrupt）。
9. **错误码/日志定位与失败回退**：RP2040：panic: ...（assert/内存越界）；中断反复进入（未清 IO_BANK0 INTRx 状态）；GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调）；ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-005-esp32-c3-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；ESP32-C3：ESP32-C3 的 GPIO 中断经 GPIO_PINn_REG 设定触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32-C3 Technical Reference Manual v1.3 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-005-esp32-c3-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32-C3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 RP2040 与 ESP32-C3 两侧版本、实测值与遗留差异（本篇 R06-005-esp32-c3-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-esp32-c3-porting-interrupt；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-esp32-c3-porting-interrupt）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | ESP32-C3：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | 按「中断标志清除与重复进入」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | RP2040：IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | ESP32-C3：GPIO_INTR_NEGEDGE | 按「中断标志清除与重复进入」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | RP2040：gpio_set_irq_enabled() | ESP32-C3：gpio_intr_enable() / gpio_intr_disable() | 按「中断标志清除与重复进入」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | RP2040：panic: ...（assert/内存越界） | ESP32-C3：E (log) gpio: gpio_set_level: GPIO output not enabled | 按「中断标志清除与重复进入」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | RP2040：arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0 | ESP32-C3：idf.py size | 按「中断标志清除与重复进入」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-005
// 主题: 中断标志清除与重复进入
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · R06-005
// 主题: 中断标志清除与重复进入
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

处理 ESP32-C3（ESP32-C3-WROOM-02）的「中断标志清除与重复进入」时，把 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 作为入口、gpio_isr_handler_add() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-005-esp32-c3-porting-interrupt）。 本页给出从 RP2040 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-esp32-c3-porting-interrupt）。

## 易错点与边界条件

- E (log) gpio: gpio_set_level: GPIO output not enabled（本表 R06-005-esp32-c3-porting-interrupt 观察项）。
- E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）（本篇 R06-005-esp32-c3-porting-interrupt 观察项）。
- E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）（本表 R06-005-esp32-c3-porting-interrupt 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-005-esp32-c3-porting-interrupt）。
- 版本边界：R06-005-esp32-c3-porting-interrupt 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-esp32-c3-porting-interrupt）。

## 从 RP2040 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-C3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 gpio_isr_handler_add() 的目标接口差异（R06-005-esp32-c3-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） 改写为目标侧 GPIO_INTR_NEGEDGE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-esp32-c3-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gpio_set_irq_enabled() 改写为目标侧 gpio_intr_enable() / gpio_intr_disable()，重写任务/队列/信号量/定时器/中断/看门狗与 E (log) gpio: gpio_set_level: GPIO output not enabled 的错误恢复（R06-005-esp32-c3-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-esp32-c3-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32-C3 版本、实测数据与遗留差异（R06-005-esp32-c3-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ESP32-C3-WROOM-02）：围绕「中断标志清除与重复进入」在 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `GPIO_INTR_ANYEDGE` 的读回值（R06-005-esp32-c3-porting-interrupt）。
- 任务 B：以 gpio_isr_handler_add() 作交叉查验，对照 `GPIO_INTR_POSEDGE` 与 `GPIO3（普通 IO/ADC1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-esp32-c3-porting-interrupt）。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/c3.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-005-esp32-c3-porting-interrupt）。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-005｜本表 R06-005-esp32-c3-porting-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 中断标志清除与重复进入 | 域: 中断优先级与响应 | 焦点: GPIO0/GPIO1（ADC1/普通 IO，RTC 域）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；GPIO9（BOOT/strapping，I2C SCL 常用） | GPIO_INTR_NEGEDGE / GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） 的复用、电平、调试口与时钟约束 | R06-005-P166 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 14 ms；超时示例 1121 ms | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） / FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；示例位域 0x10，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-005-R902 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1667 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T015 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（未清 GPIO_STATUS 或外设中断标志）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E558 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | RP2040 → ESP32-C3；保留日志/波形/寄存器读回与版本 | R06-005-C364 |

- 本页核对顺序：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） → 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） → 中断反复进入（未清 GPIO_STATUS 或外设中断标志） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-esp32-c3-porting-interrupt）。
- 本页唯一编号：R06-005-esp32-c3-porting-interrupt-3038；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置）（本页 R06-005-esp32-c3-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO10（普通 IO/RTC） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | esp_intr_free() | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-005-esp32-c3-porting-interrupt-S1-2165 |
| 快照 2（中断优先级与响应） | GPIO11–GPIO17（SPI Flash 占用） | GPIO_INTR_ANYEDGE | gpio_intr_enable() / gpio_intr_disable() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-005-esp32-c3-porting-interrupt-S2-9586 |
| 快照 3（中断优先级与响应） | GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | GPIO_INTR_POSEDGE | xQueueSendFromISR() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-005-esp32-c3-porting-interrupt-S3-7993 |
| 快照 4（中断优先级与响应） | 调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | GPIO_INTR_NEGEDGE | xTaskNotifyFromISR() / vTaskNotifyGiveFromISR() | Brownout detector was triggered（ISR 大电流/供电跌落） | `idf.py size` | R06-005-esp32-c3-porting-interrupt-S4-9212 |
| 快照 5（中断优先级与响应） | UART0 日志/下载与 EN 复位（中断调试时保留串口日志） | GPIO_PINn_REG（INT_ENA / INT_TYPE / WAKEUP） | portYIELD_FROM_ISR() | ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash） | `idf.py menuconfig` | R06-005-esp32-c3-porting-interrupt-S5-4966 |
| 快照 6（中断优先级与响应） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | portENTER_CRITICAL_ISR() / portEXIT_CRITICAL_ISR() | E (log) gpio: gpio_set_level: GPIO output not enabled | `idf.py -p /dev/ttyACM0 flash monitor` | R06-005-esp32-c3-porting-interrupt-S6-7187 |
| 快照 7（中断优先级与响应） | GPIO2（strapping，ADC1_CH2） | 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service） | `idf.py build` | R06-005-esp32-c3-porting-interrupt-S7-4575 |
| 快照 8（中断优先级与响应） | GPIO3（普通 IO/ADC1） | 中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制） | gpio_install_isr_service(ESP_INTR_FLAG_IRAM) | E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | `riscv32-esp-elf-gdb build/c3.elf` | R06-005-esp32-c3-porting-interrupt-S8-0653 |
| 快照 9（中断优先级与响应） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | FreeRTOS 配置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL() | gpio_install_isr_service() | configASSERT 触发（ISR 中调用了非 FromISR 的 FreeRTOS API） | `idf.py size-components` | R06-005-esp32-c3-porting-interrupt-S9-2770 |
| 快照 10（中断优先级与响应） | GPIO8（strapping，I2C SDA 常用） | RTC_CNTL 唤醒中断状态（低功耗 GPIO 唤醒，按型号 TRM） | gpio_isr_handler_add() | 中断反复进入（未清 GPIO_STATUS 或外设中断标志） | `riscv32-esp-elf-gdb build/app.elf` | R06-005-esp32-c3-porting-interrupt-S10-3126 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI7 PRIO=3 GROUP=NVIC_3 LAT=10us FLAGS=0x94` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V764 |
| V2 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_1 LAT=50us FLAGS=0xD7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V941 |
| V3 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_3 LAT=19us FLAGS=0x4D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V129 |
| V4 | `IRQ=EXTI1 PRIO=6 GROUP=NVIC_0 LAT=24us FLAGS=0x4F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V700 |
| V5 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_3 LAT=1us FLAGS=0x22` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V512 |
| V6 | `IRQ=EXTI0 PRIO=2 GROUP=NVIC_0 LAT=42us FLAGS=0xB1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V107 |
| V7 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_3 LAT=3us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V948 |
| V8 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_0 LAT=16us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V679 |
| V9 | `IRQ=EXTI11 PRIO=5 GROUP=NVIC_1 LAT=48us FLAGS=0x88` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V957 |
| V10 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_3 LAT=11us FLAGS=0xC4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V844 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R06-005-esp32-c3-porting-interrupt）：适用 ESP32-C3-WROOM-02，主题「中断标志清除与重复进入」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-esp32-c3-porting-006.md)
- [上一轮同类速查表 R05](./r05-esp32-c3-porting-005.md)
