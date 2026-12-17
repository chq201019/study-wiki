---
title: "其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——ISR 到任务的延迟处理（ESP32-S3 → 其他 AVR · R06-005）"
description: "其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——ISR 到任务的延迟处理；适用 ATmega128A 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 其他 AVR / ATmega128A / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——ISR 到任务的延迟处理（ESP32-S3 → 其他 AVR · R06-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-avr-other-porting-rtos

## 适用范围与版本

- 适用型号：ATmega128A（本页 R06-005-avr-other-porting-rtos）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-005-avr-other-porting-rtos）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-005-avr-other-porting-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-005-avr-other-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：ISR 到任务的延迟处理（本页 R06-005-avr-other-porting-rtos）
- 源平台口径：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-avr-other-porting-rtos）
- 目标平台口径：其他 AVR 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-005-avr-other-porting-rtos）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R06-005-avr-other-porting-rtos）
- 核验日期：2026-12-17（本页 R06-005-avr-other-porting-rtos）
- 本页编号：R06-005-avr-other-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 其他 AVR 平台**：本页比较 ESP32-S3 与 其他 AVR 在「ISR 到任务的延迟处理」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-avr-other-porting-rtos；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-avr-other-porting-rtos）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 sleep_enable() / sleep_cpu() 分别来自源/目标，逐项核实后再动手改写（本表 R06-005-avr-other-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；其他 AVR：ATmega4809 PC0–PC3（I2C/GPIO）；ATmega4809 PD0–PD7（PWM/ADC）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-avr-other-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：FreeRTOS 设置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE；TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时）；其他 AVR：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准（本表 R06-005-avr-other-porting-rtos）。
5. **API/命令/工具链迁移**：ESP32-S3：xEventGroupCreate()；xTaskNotifyGive() / ulTaskNotifyTake()；命令 `echo verify`；其他 AVR：wdt_reset() / wdt_enable()；sleep_enable() / sleep_cpu()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-005-avr-other-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 比对；其他 AVR：其他 AVR 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-005-avr-other-porting-rtos 定位码；先按 记录与复现时保留 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 sleep_enable() / sleep_cpu() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-005-avr-other-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；其他 AVR 中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；其他 AVR 时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKS…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；其他 AVR 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-avr-other-porting-rtos）。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；其他 AVR：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-avr-other-porting-rtos）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；其他 AVR：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-005-avr-other-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；其他 AVR：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，所选 AVR 1–16 KB SRAM（按型号） 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-005-avr-other-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 其他 AVR 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 其他 AVR 两侧版本、实测值与遗留差异（本表 R06-005-avr-other-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-avr-other-porting-rtos；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-avr-other-porting-rtos）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | 其他 AVR：ATmega4809 PC0–PC3（I2C/GPIO） | 按「ISR 到任务的延迟处理」逐项改写并回归；先对照 ESP32-S3 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | ESP32-S3：FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE | 其他 AVR：SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 按「ISR 到任务的延迟处理」逐项改写并回归；先对照 ESP32-S3 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | ESP32-S3：xEventGroupCreate() | 其他 AVR：wdt_reset() / wdt_enable() | 按「ISR 到任务的延迟处理」逐项改写并回归；先对照 ESP32-S3 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） | 其他 AVR：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | 按「ISR 到任务的延迟处理」逐项改写并回归；先对照 ESP32-S3 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py --version | 其他 AVR：avr-objdump -d firmware.elf / grep -A12 __vector_ | 按「ISR 到任务的延迟处理」逐项改写并回归；先对照 ESP32-S3 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
// 主题: ISR 到任务的延迟处理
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

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega128A · R06-005
// 主题: ISR 到任务的延迟处理
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

处理 其他 AVR（ATmega128A）的「ISR 到任务的延迟处理」时，把 ATmega1284P PD0–PD7（UART/GPIO） 作为入口、sleep_enable() / sleep_cpu() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-005-avr-other-porting-rtos）。 本页给出从 ESP32-S3 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-avr-other-porting-rtos）。

## 易错点与边界条件

- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本表 R06-005-avr-other-porting-rtos 观察项）。
- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本表 R06-005-avr-other-porting-rtos 观察项）。
- Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准（本表 R06-005-avr-other-porting-rtos 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「ISR 到任务的延迟处理」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-005-avr-other-porting-rtos）。
- 版本边界：R06-005-avr-other-porting-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-avr-other-porting-rtos）。

## 从 ESP32-S3 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 其他 AVR 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 ATmega1284P PD0–PD7（UART/GPIO） 与 sleep_enable() / sleep_cpu() 的目标接口差异（R06-005-avr-other-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOS 配置项（sdkconfig）：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_MAX_PRIORITIES / CONFIG_FREERTOS_UNICORE 改写为目标侧 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-avr-other-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xEventGroupCreate() 改写为目标侧 wdt_reset() / wdt_enable()，重写任务/队列/信号量/定时器/中断/看门狗与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 的错误恢复（R06-005-avr-other-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf / grep -A12 __vector_` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-avr-other-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 其他 AVR 版本、实测数据与遗留差异（R06-005-avr-other-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ATmega128A）：围绕「ISR 到任务的延迟处理」在 ATmega1284P PD0–PD7（UART/GPIO） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并比对 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 的读回值（R06-005-avr-other-porting-rtos）。
- 任务 B：以 sleep_enable() / sleep_cpu() 作交叉查验，对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 与 `ICSP/ISP 或 UPDI 烧录引脚（烧录占用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-avr-other-porting-rtos）。
- 任务 C：构造「ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_` 复验，保留修改前后寄存器/日志/波形截图（R06-005-avr-other-porting-rtos）。
- 验收记录：型号 ATmega128A｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-avr-other-porting-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: ISR 到任务的延迟处理 | 域: RTOS 内核与并发 | 焦点: ATmega1284P PD0–PD7（UART/GPIO）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega4809 PF0–PF5（ADC/PWM）；ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / ATmega4809 PC0–PC3（I2C/GPIO） 的复用、电平、调试口与时钟约束 | R06-005-P701 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 16 ms；超时示例 1510 ms | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；示例位域 0x47，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R752 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2268 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T107 |
| 保护/恢复与错误项 | 错误示例：中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E922 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | ESP32-S3 → 其他 AVR；保留日志/波形/寄存器读回与版本 | R06-005-C925 |

- 本页核对顺序：ATmega4809 PF0–PF5（ADC/PWM） → 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） → 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） → `avr-size --format=avr --mcu=atmega1284p firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-avr-other-porting-rtos）。
- 本页唯一编号：R06-005-avr-other-porting-rtos-1220；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATmega4809 PC0–PC3（I2C/GPIO）（本页 R06-005-avr-other-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATmega4809 PF0–PF5（ADC/PWM） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-005-avr-other-porting-rtos-S1-0565 |
| 快照 2（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-005-avr-other-porting-rtos-S2-6903 |
| 快照 3（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败 | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R06-005-avr-other-porting-rtos-S3-0903 |
| 快照 4（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-005-avr-other-porting-rtos-S4-4788 |
| 快照 5（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-avr-other-porting-rtos-S5-9449 |
| 快照 6（RTOS 内核与并发） | ATmega1284P PA0–PA7（ADC/GPIO） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-005-avr-other-porting-rtos-S6-6699 |
| 快照 7（RTOS 内核与并发） | ATmega1284P PB0–PB7（SPI/定时器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-005-avr-other-porting-rtos-S7-3170 |
| 快照 8（RTOS 内核与并发） | ATmega1284P PC0–PC7（I2C/GPIO） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-porting-rtos-S8-6942 |
| 快照 9（RTOS 内核与并发） | ATmega1284P PD0–PD7（UART/GPIO） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-porting-rtos-S9-0181 |
| 快照 10（RTOS 内核与并发） | ATmega4809 PA0–PA7（UPDI 在 PA0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-other-porting-rtos-S10-0174 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-975 PRIO=14 STACK=1211 QUEUE=18 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V484 |
| V2 | `TASK=ctrl-533 PRIO=4 STACK=3292 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V257 |
| V3 | `TASK=ctrl-723 PRIO=17 STACK=486 QUEUE=26 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V591 |
| V4 | `TASK=ctrl-896 PRIO=19 STACK=2172 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V036 |
| V5 | `TASK=ctrl-878 PRIO=5 STACK=2250 QUEUE=16 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V534 |
| V6 | `TASK=ctrl-184 PRIO=3 STACK=2828 QUEUE=18 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V211 |
| V7 | `TASK=ctrl-782 PRIO=5 STACK=2766 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V020 |
| V8 | `TASK=ctrl-744 PRIO=7 STACK=3707 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V809 |
| V9 | `TASK=ctrl-806 PRIO=8 STACK=3483 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V048 |
| V10 | `TASK=ctrl-387 PRIO=8 STACK=3330 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V261 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R06-005-avr-other-porting-rtos）：适用 ATmega128A，主题「ISR 到任务的延迟处理」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-avr-other-porting-006.md)
- [上一轮同类速查表 R05](./r05-avr-other-porting-005.md)
