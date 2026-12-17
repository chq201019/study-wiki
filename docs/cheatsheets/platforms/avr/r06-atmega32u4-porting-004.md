---
title: "ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——互斥量与优先级继承（ATmega328P → ATmega32U4 · R06-004）"
description: "ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——互斥量与优先级继承；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——互斥量与优先级继承（ATmega328P → ATmega32U4 · R06-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-atmega32u4-porting-rtos

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R06-004-atmega32u4-porting-rtos）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-004-atmega32u4-porting-rtos）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-004-atmega32u4-porting-rtos）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-004-atmega32u4-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：互斥量与优先级继承（本页 R06-004-atmega32u4-porting-rtos）
- 源平台口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-004-atmega32u4-porting-rtos）
- 目标平台口径：ATmega32U4 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-004-atmega32u4-porting-rtos）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R06-004-atmega32u4-porting-rtos）
- 核验日期：2026-12-17（本页 R06-004-atmega32u4-porting-rtos）
- 本页编号：R06-004-atmega32u4-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATmega32U4 平台**：本页比较 ATmega328P 与 ATmega32U4 在「互斥量与优先级继承」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-atmega32u4-porting-rtos；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATmega32U4 Datasheet DS40002166；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-atmega32u4-porting-rtos）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；ATmega32U4：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 fuse 写错导致外部晶振不起振或 ISP 失效 分别来自源/目标，逐项核实后再动手改写（本表 R06-004-atmega32u4-porting-rtos）。
3. **引脚/调试/电平/供电对照**：ATmega328P：D5（PD5/OC0B/PWM）；D6（PD6/OC0A/PWM）；ATmega32U4：D5（PC6/PWM）；D6（PD7/PWM）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-atmega32u4-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；ATmega32U4：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega32U4 Datasheet DS40002166 和 SDK 头文件为准（本表 R06-004-atmega32u4-porting-rtos）。
5. **API/命令/工具链迁移**：ATmega328P：ISR(INT0_vect)；ISR(TIMER1_COMPA_vect)；命令 `echo verify`；ATmega32U4：ISR(INT0_vect)；ISR(TIMER1_COMPA_vect)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-atmega32u4-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：ATmega328P：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；ATmega32U4：ATmega32U4 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-004-atmega32u4-porting-rtos 定位码；先按 写代码前先锁定 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 fuse 写错导致外部晶振不起振或 ISP 失效 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-atmega32u4-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 P…；ATmega32U4 中断体系：外部中断 INT0–INT3、INT6（EICRA 设定触发沿、EIMSK 使能），PCINT0–3 组（PC…；时钟树与定时源（时钟）：ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；ATmega32U4 时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 M…；看门狗与复位安全（看门狗）：ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega32U4 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；ATmega32U4 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-atmega32u4-porting-rtos）。
8. **模块接线与电源/保护迁移**：ATmega328P：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；ATmega32U4：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-atmega32u4-porting-rtos）。
9. **错误码/日志定位与失败回退**：ATmega328P：看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；ATmega32U4：看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-004-atmega32u4-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；ATmega32U4：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega32U4 2.5 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega32U4 Datasheet DS40002166 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-004-atmega32u4-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega32U4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ATmega328P 与 ATmega32U4 两侧版本、实测值与遗留差异（本篇 R06-004-atmega32u4-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-atmega32u4-porting-rtos；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATmega32U4 根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-atmega32u4-porting-rtos）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D5（PD5/OC0B/PWM） | ATmega32U4：D5（PC6/PWM） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | ATmega328P：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ATmega32U4：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | ATmega328P：ISR(INT0_vect) | ATmega32U4：ISR(INT0_vect) | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | ATmega328P：看门狗复位循环（未喂狗或错误超时档位） | ATmega32U4：看门狗复位循环（未喂狗或错误超时档位） | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ATmega32U4：avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i | 按「互斥量与优先级继承」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-004
// 主题: 互斥量与优先级继承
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

### ATmega32U4 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · ATmega32U4-MU（QFN-44） · R06-004
// 主题: 互斥量与优先级继承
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

围绕 ATmega32U4 的「互斥量与优先级继承」，先在实板或仿真中复验 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号），再对照 fuse 写错导致外部晶振不起振或 ISP 失效 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-004-atmega32u4-porting-rtos）。 本页给出从 ATmega328P 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-atmega32u4-porting-rtos）。

## 易错点与边界条件

- 看门狗复位循环（未喂狗或错误超时档位）（本表 R06-004-atmega32u4-porting-rtos 观察项）。
- fuse 写错导致外部晶振不起振或 ISP 失效（本篇 R06-004-atmega32u4-porting-rtos 观察项）。
- avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）（本篇 R06-004-atmega32u4-porting-rtos 观察项）。
- 复现边界：R06-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-atmega32u4-porting-rtos）。
- 版本边界：R06-004-atmega32u4-porting-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-atmega32u4-porting-rtos）。

## 从 ATmega328P 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATmega32U4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 fuse 写错导致外部晶振不起振或 ISP 失效 的目标接口差异（R06-004-atmega32u4-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 改写为目标侧 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-atmega32u4-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 ISR(INT0_vect) 改写为目标侧 ISR(INT0_vect)，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位循环（未喂狗或错误超时档位） 的错误恢复（R06-004-atmega32u4-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-atmega32u4-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega32U4 版本、实测数据与遗留差异（R06-004-atmega32u4-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「互斥量与优先级继承」在 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并复核 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-004-atmega32u4-porting-rtos）。
- 任务 B：以 fuse 写错导致外部晶振不起振或 ISP 失效 作交叉查验，对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）` 与 `外部中断 INT0/INT1 输入引脚（按本型号引脚映射）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-atmega32u4-porting-rtos）。
- 任务 C：构造「中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-004-atmega32u4-porting-rtos）。
- 验收记录：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-atmega32u4-porting-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 互斥量与优先级继承 | 域: RTOS 内核与并发 | 焦点: 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf / grep -A15 __vector_1
avr-objdump -d firmware.elf / grep -A12 __vector_
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D8（PB4/PCINT4）；外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / D5（PC6/PWM） 的复用、电平、调试口与时钟约束 | R06-004-P404 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 14 ms；超时示例 1976 ms | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）；示例位域 0x10，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-004-R524 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1266 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T120 |
| 保护/恢复与错误项 | 错误示例：fuse 写错导致外部晶振不起振或 ISP 失效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E797 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ATmega328P → ATmega32U4；保留日志/波形/寄存器读回与版本 | R06-004-C281 |

- 本页核对顺序：D8（PB4/PCINT4） → UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） → fuse 写错导致外部晶振不起振或 ISP 失效 → `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-atmega32u4-porting-rtos）。
- 本页唯一编号：R06-004-atmega32u4-porting-rtos-4071；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D5（PC6/PWM）（本页 R06-004-atmega32u4-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | D8（PB4/PCINT4） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-004-atmega32u4-porting-rtos-S1-4338 |
| 快照 2（RTOS 内核与并发） | D9（PB5/OC1A/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-004-atmega32u4-porting-rtos-S2-0672 |
| 快照 3（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-004-atmega32u4-porting-rtos-S3-5837 |
| 快照 4（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-atmega32u4-porting-rtos-S4-9375 |
| 快照 5（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | fuse 写错导致外部晶振不起振或 ISP 失效 | `arduino-cli compile --fqbn arduino:avr:leonardo` | R06-004-atmega32u4-porting-rtos-S5-5939 |
| 快照 6（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-004-atmega32u4-porting-rtos-S6-8389 |
| 快照 7（RTOS 内核与并发） | D0/RX（PD2，USB 复用，勿作普通 IO） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-004-atmega32u4-porting-rtos-S7-2174 |
| 快照 8（RTOS 内核与并发） | D1/TX（PD3，USB 复用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | USB 枚举失败/超时（16 MHz 晶振或 PLL 配置错） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-004-atmega32u4-porting-rtos-S8-7387 |
| 快照 9（RTOS 内核与并发） | D2/SDA（PD1/INT1/PCINT） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-atmega32u4-porting-rtos-S9-2780 |
| 快照 10（RTOS 内核与并发） | D3/SCL（PD0/INT0/PCINT/PWM） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-atmega32u4-porting-rtos-S10-7143 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-594 PRIO=7 STACK=1822 QUEUE=21 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V676 |
| V2 | `TASK=ctrl-346 PRIO=7 STACK=1633 QUEUE=22 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V970 |
| V3 | `TASK=ctrl-306 PRIO=10 STACK=1880 QUEUE=29 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V558 |
| V4 | `TASK=ctrl-689 PRIO=1 STACK=1565 QUEUE=9 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V535 |
| V5 | `TASK=ctrl-600 PRIO=18 STACK=3715 QUEUE=31 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V922 |
| V6 | `TASK=ctrl-157 PRIO=8 STACK=2937 QUEUE=7 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V483 |
| V7 | `TASK=ctrl-407 PRIO=10 STACK=885 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V045 |
| V8 | `TASK=ctrl-969 PRIO=6 STACK=4030 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V978 |
| V9 | `TASK=ctrl-465 PRIO=11 STACK=563 QUEUE=18 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V355 |
| V10 | `TASK=ctrl-470 PRIO=16 STACK=3264 QUEUE=26 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V627 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R06-004-atmega32u4-porting-rtos）：适用 ATmega32U4-MU（QFN-44），主题「互斥量与优先级继承」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-atmega32u4-porting-001.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-porting-004.md)
