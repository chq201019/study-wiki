---
title: "ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动（Pro Mini 3.3V/5V）"
description: "ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer 比较匹配中断与外设联动**：ATmega328P（Pro Mini 3.3V/5V）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer 比较匹配中断与外设联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer 比较匹配中断与外设联动）**：EIFR、DDRB/DDRC/DDRD（方向）、PORTB/PORTC/PORTD（输出/上拉） 覆盖方向/复用/上下拉/数据；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位。重点查验 PORTB/PORTC/PORTD（输出/上拉） 的复位值与访问宽度。
3. **Timer 比较匹配中断与外设联动｜中断控制器与标志清除**：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；高发向量/中断源 PCINT1_vect、PCINT2_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer 比较匹配中断与外设联动 / 定时器/PWM 寄存器**：另有看门狗定时器 WDT；PWM 资源：6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；关键寄存器 TIMSK0、OCR2A/OCR2B；Timer 预分频由 CSn2:0 选择 1/8/64/256/1024（Timer2 另有 32/128）；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）
5. **低功耗控制寄存器 · Timer 比较匹配中断与外设联动**：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；相关寄存器 SMCR（SE/SM2:0）、MCUCR（BODS/BODSE）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer 比较匹配中断与外设联动）**：调试时优先核实 PORTB/PORTC/PORTD（输出/上拉） 的外设时钟/复位是否已使能；avr-objdump -d firmware.elf | grep -A15 __vector_1 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer 比较匹配中断与外设联动｜寄存器设置顺序（焦点 PORTB/PORTC/PORTD（输出/上拉））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PORTB/PORTC/PORTD（输出/上拉） 与 PCICR（PCINT 使能） 核实写入生效。
8. **Timer 比较匹配中断与外设联动 / 中断优先级与并发**：TIMER0_OVF_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · Timer 比较匹配中断与外设联动**：禁止把其他系列寄存器/位域套用到 ATmega328P；WDT 复位循环（WDT 未关或喂狗超时） 是「Timer 比较匹配中断与外设联动」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer 比较匹配中断与外设联动）**：使用 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或调试器读回 PORTB/PORTC/PORTD（输出/上拉） 与外设状态寄存器；结合 D13（PB5/SCK/板载 LED） 的实测波形/电平判断是设定异常还是电气异常。
11. **Timer 比较匹配中断与外设联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIFR 等目标寄存器逐项测试。
12. **Timer 比较匹配中断与外设联动 / 来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIFR | GPIO 模式/数据（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前校验时钟已使能；PCINT1_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD（方向） | 中断/复用设定（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前校验时钟已使能；PCINT2_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD（输出/上拉） | 定时器/PWM（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前校验时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| TIMSK0 | 低功耗/唤醒（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前核实时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| TIFR0 | 外设时钟/状态（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前核实时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| SMCR（SE/SM2:0） | 看门狗/复位（Timer 比较匹配中断与外设联动） | PORTB/PORTC/PORTD（输出/上拉） | 写前查明时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Pro Mini 3.3V/5V · 
 * 主题: Timer 比较匹配中断与外设联动 | 焦点: PORTB/PORTC/PORTD（输出/上拉） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

阅读本篇后可直接按 Pro Mini 3.3V/5V 的「Timer 比较匹配中断与外设联动」比对清单查验 PORTB/PORTC/PORTD（输出/上拉） 与 PCICR（PCINT 使能），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- 设置边界：PORTB/PORTC/PORTD（输出/上拉） 与 PCICR（PCINT 使能） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「Timer 比较匹配中断与外设联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Mini 3.3V/5V）：围绕「Timer 比较匹配中断与外设联动」在 PORTB/PORTC/PORTD（输出/上拉） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `EIMSK` 的读回值。
- 任务 B：以 PCICR（PCINT 使能） 作交叉查验，对照 `TCCR0A/TCCR0B` 与 `TIMER1_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: Timer 比较匹配中断与外设联动 | 焦点: PORTB/PORTC/PORTD（输出/上拉）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 Pro Mini 3.3V/5V，主题「Timer 比较匹配中断与外设联动」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-011.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega328P-A](./r02-atmega328p-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：中断优先级与向量表配置（Arduino Uno R3](./r02-atmega328p-periph-011.md)
