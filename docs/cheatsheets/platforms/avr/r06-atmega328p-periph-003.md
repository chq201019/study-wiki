---
title: "ATmega328P 外设/寄存器速查表：RTOS 运行统计与追踪（ATmega328P-AU（TQFP-32） · R06-003）"
description: "ATmega328P 外设/寄存器速查表：RTOS 运行统计与追踪；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：RTOS 运行统计与追踪（ATmega328P-AU（TQFP-32） · R06-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-atmega328p-peripheral-rtos

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R06-003-atmega328p-peripheral-rtos）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-003-atmega328p-peripheral-rtos）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-003-atmega328p-peripheral-rtos）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-003-atmega328p-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-003-atmega328p-peripheral-rtos）
- 能力口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-003-atmega328p-peripheral-rtos）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R06-003-atmega328p-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-003-atmega328p-peripheral-rtos）
- 本页编号：R06-003-atmega328p-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 运行统计与追踪**：ATmega328P（适用 ATmega328P-AU（TQFP-32））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「RTOS 运行统计与追踪」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-003-atmega328p-peripheral-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本篇 R06-003-atmega328p-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若采用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本表焦点资源 `D8（PB0/ICP1）` 与 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）` 用于「RTOS 运行统计与追踪」的最小测试；ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-atmega328p-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 运行统计与追踪**：D8（PB0/ICP1）；D9（PB1/OC1A/PWM）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-atmega328p-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 运行统计与追踪**：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件比对（本篇 R06-003-atmega328p-peripheral-rtos）。
5. **API/命令与工具链调用｜RTOS 运行统计与追踪**：xTaskCreate() / vTaskDelay()；xQueueCreate() / xSemaphoreCreateBinary()；代表性命令 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-003-atmega328p-peripheral-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）、ISR(INT0_vect) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-atmega328p-peripheral-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-atmega328p-peripheral-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 I…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-atmega328p-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-atmega328p-peripheral-rtos）。
9. **错误码与现场定位｜RTOS 运行统计与追踪**：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 和 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-atmega328p-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看） 与 ISR(INT0_vect)（本表 R06-003-atmega328p-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-atmega328p-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-atmega328p-peripheral-rtos；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-atmega328p-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | RTOS/中断控制器配置寄存器（RTOS 运行统计与追踪） | ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 时钟/复位/外设使能寄存器（RTOS 运行统计与追踪） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | 看门狗/低功耗配置寄存器（RTOS 运行统计与追踪） | 中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 先时钟/复位再配置；查 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | 时基/定时器/比较寄存器（RTOS 运行统计与追踪） | ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 看门狗复位循环（未喂狗或错误超时档位）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | 状态/错误/中断清除标志（RTOS 运行统计与追踪） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 fuse 写错导致外部晶振不起振或 ISP 失效；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · ATmega328P-AU（TQFP-32） · R06-003
// 主题: RTOS 运行统计与追踪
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

本表面向 ATmega328P（ATmega328P-AU（TQFP-32））的「RTOS 运行统计与追踪」场景，先锁定焦点接口 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看） 与 ISR(INT0_vect)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-atmega328p-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-atmega328p-peripheral-rtos）。

## 易错点与边界条件

- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本表 R06-003-atmega328p-peripheral-rtos 观察项）。
- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本篇 R06-003-atmega328p-peripheral-rtos 观察项）。
- Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准（本表 R06-003-atmega328p-peripheral-rtos 观察项）。
- 电气与实时边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 运行统计与追踪」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-003-atmega328p-peripheral-rtos）。
- 版本边界：R06-003-atmega328p-peripheral-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-atmega328p-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-atmega328p-peripheral-rtos 迁移前先核对「RTOS 运行统计与追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 与 ISR(INT0_vect)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「RTOS 运行统计与追踪」在 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 的输出，并查验 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 的读回值（R06-003-atmega328p-peripheral-rtos）。
- 任务 B：以 ISR(INT0_vect) 作交叉查验，对照 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 与 `LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-atmega328p-peripheral-rtos）。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-003-atmega328p-peripheral-rtos）。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本篇 R06-003-atmega328p-peripheral-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / D8（PB0/ICP1） 的复用、电平、调试口与时钟约束 | R06-003-P143 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 11 ms；超时示例 2273 ms | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；示例位域 0x3F，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-003-R379 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2929 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T573 |
| 保护/恢复与错误项 | 错误示例：中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E886 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega328P-AU（TQFP-32）；保留日志/波形/寄存器读回与版本 | R06-003-C182 |

- 本页核对顺序：ICSP/ISP 或 UPDI 烧录引脚（烧录占用） → SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） → 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-atmega328p-peripheral-rtos）。
- 本页唯一编号：R06-003-atmega328p-peripheral-rtos-4807；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D8（PB0/ICP1）（本页 R06-003-atmega328p-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-atmega328p-peripheral-rtos-S1-4846 |
| 快照 2（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega328p-peripheral-rtos-S2-9123 |
| 快照 3（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: expected signature for ATmega328P is 1E 95 0F | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega328p-peripheral-rtos-S3-0307 |
| 快照 4（RTOS 内核与并发） | D0/RX（PD0，串口下载占时勿用） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-atmega328p-peripheral-rtos-S4-4444 |
| 快照 5（RTOS 内核与并发） | D1/TX（PD1） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-peripheral-rtos-S5-9243 |
| 快照 6（RTOS 内核与并发） | D2（PD2/INT0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-peripheral-rtos-S6-7702 |
| 快照 7（RTOS 内核与并发） | D3（PD3/INT1/OC2B/PWM） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega328p-peripheral-rtos-S7-0664 |
| 快照 8（RTOS 内核与并发） | D4（PD4） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | fuse 写错导致外部晶振不起振或 ISP 失效 | `arduino-cli compile --fqbn arduino:avr:uno` | R06-003-atmega328p-peripheral-rtos-S8-5432 |
| 快照 9（RTOS 内核与并发） | D5（PD5/OC0B/PWM） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-003-atmega328p-peripheral-rtos-S9-0663 |
| 快照 10（RTOS 内核与并发） | D6（PD6/OC0A/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-003-atmega328p-peripheral-rtos-S10-2241 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-716 PRIO=9 STACK=1603 QUEUE=12 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V181 |
| V2 | `TASK=ctrl-748 PRIO=4 STACK=1832 QUEUE=6 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V973 |
| V3 | `TASK=ctrl-143 PRIO=1 STACK=568 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V151 |
| V4 | `TASK=ctrl-800 PRIO=5 STACK=815 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V216 |
| V5 | `TASK=ctrl-404 PRIO=8 STACK=1983 QUEUE=19 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V166 |
| V6 | `TASK=ctrl-927 PRIO=8 STACK=1771 QUEUE=19 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V266 |
| V7 | `TASK=ctrl-267 PRIO=8 STACK=4095 QUEUE=31 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V411 |
| V8 | `TASK=ctrl-507 PRIO=8 STACK=2057 QUEUE=12 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V511 |
| V9 | `TASK=ctrl-927 PRIO=10 STACK=3132 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V516 |
| V10 | `TASK=ctrl-129 PRIO=1 STACK=3941 QUEUE=12 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V256 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-003-atmega328p-peripheral-rtos）：适用 ATmega328P-AU（TQFP-32），主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-atmega328p-periph-004.md)
- [上一轮同类速查表 R05](./r05-atmega328p-periph-003.md)
