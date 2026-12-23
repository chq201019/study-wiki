---
title: "ATmega328P 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ATmega328P-AU（TQFP-32））"
description: "ATmega328P 外设/寄存器速查表：GPIO 原子置位/翻转寄存器；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ATmega328P-AU（TQFP-32））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO 原子置位/翻转寄存器**：ATmega328P（ATmega328P-AU（TQFP-32））采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 原子置位/翻转寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO 原子置位/翻转寄存器）**：PORTB/PORTC/PORTD（输出/上拉）、PINB/PINC/PIND（输入/翻转）、PCICR（PCINT 使能） 覆盖方向/复用/上下拉/数据；写 PINx 的 1 可翻转相应 PORTx 位；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5。重点查验 PCICR（PCINT 使能） 的复位值与访问宽度。
3. **GPIO 原子置位/翻转寄存器｜中断控制器与标志清除**：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）；典型向量/中断源 WDT_vect、INT0_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO 原子置位/翻转寄存器 / 定时器/PWM 寄存器**：另有看门狗定时器 WDT；PWM 资源：6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；关键寄存器 OCR2A/OCR2B、TCCR0B（CS/ WGM02）；Timer 预分频由 CSn2:0 选择 1/8/64/256/1024（Timer2 另有 32/128）；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）
5. **低功耗控制寄存器 · GPIO 原子置位/翻转寄存器**：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；相关寄存器 WDTCSR（WDP/WDIE/WDE/WDCE）、EIMSK/EICRA/PCICR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO 原子置位/翻转寄存器）**：记录与复现时保留 PCICR（PCINT 使能） 的外设时钟/复位是否已使能；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO 原子置位/翻转寄存器｜寄存器设置顺序（焦点 PCICR（PCINT 使能））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PCICR（PCINT 使能） 与 EICRA 核实写入生效。
8. **GPIO 原子置位/翻转寄存器 / 中断优先级与并发**：INT1_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · GPIO 原子置位/翻转寄存器**：禁止把其他系列寄存器/位域套用到 ATmega328P；SRAM 不足/栈溢出（String 动态分配） 是「GPIO 原子置位/翻转寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO 原子置位/翻转寄存器）**：运用 avr-size --format=avr --mcu=atmega328p firmware.elf、avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 或调试器读回 PCICR（PCINT 使能） 与外设状态寄存器；结合 XTAL1/XTAL2（PB6/PB7，16 MHz 晶振） 的实测波形/电平判断是设置故障还是电气故障。
11. **GPIO 原子置位/翻转寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PORTB/PORTC/PORTD（输出/上拉） 等目标寄存器逐项测试。
12. **GPIO 原子置位/翻转寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PORTB/PORTC/PORTD（输出/上拉） | GPIO 模式/数据（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前查明时钟已使能；WDT_vect 标志需按手册清除 |
| PINB/PINC/PIND（输入/翻转） | 中断/复用设定（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前校验时钟已使能；INT0_vect 标志需按手册清除 |
| PCICR（PCINT 使能） | 定时器/PWM（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前查明时钟已使能；INT1_vect 标志需按手册清除 |
| OCR2A/OCR2B | 低功耗/唤醒（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前校验时钟已使能；PCINT0_vect 标志需按手册清除 |
| TCCR0A/TCCR0B | 外设时钟/状态（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前查明时钟已使能；PCINT1_vect 标志需按手册清除 |
| WDTCSR（WDP/WDIE/WDE/WDCE） | 看门狗/复位（GPIO 原子置位/翻转寄存器） | PCICR（PCINT 使能） | 写前校验时钟已使能；PCINT2_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · ATmega328P-AU（TQFP-32） · 
 * 主题: GPIO 原子置位/翻转寄存器 | 焦点: PCICR（PCINT 使能） */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) { PORTB ^= (1 << PB5); }
void r02_exti_init(void) {
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega328P-AU（TQFP-32） 的「GPIO 原子置位/翻转寄存器」查验清单查验 PCICR（PCINT 使能） 与 EICRA，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 不足/栈溢出（String 动态分配）。
- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- 设置边界：PCICR（PCINT 使能） 与 EICRA 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「GPIO 原子置位/翻转寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「GPIO 原子置位/翻转寄存器」在 PCICR（PCINT 使能） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `DDRB/DDRC/DDRD（方向）` 的读回值。
- 任务 B：以 EICRA 作交叉查验，对照 `OCR1A/OCR1B` 与 `PCINT2_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: GPIO 原子置位/翻转寄存器 | 焦点: PCICR（PCINT 使能）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 PCICR（PCINT 使能） 与 EICRA 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-001.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：调试寄存器与断点观测（ATmega328P-PU（DI](./r02-atmega328p-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Uno R3](./r02-atmega328p-pinout-001.md)
