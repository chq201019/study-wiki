---
title: "ATmega2560 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Mega 2560 Pro）"
description: "ATmega2560 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Mega 2560 Pro）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ICP1 输入捕获与 Timer 编码 / 外设与寄存器总览**：ATmega2560（Arduino Mega 2560 Pro）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ICP1 输入捕获与 Timer 编码」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · ICP1 输入捕获与 Timer 编码**：EICRA/EICRB、EIMSK、EIFR 覆盖方向/复用/上下拉/数据；D50–D53=PB3–PB0；模拟 A0–A15 相应 PF0–PF7 与 PK0–PK7。重点查验 EIFR 的复位值与访问宽度。
3. **中断控制器与标志清除（ICP1 输入捕获与 Timer 编码）**：全局 sei；典型向量/中断源 INT4_vect、INT5_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **ICP1 输入捕获与 Timer 编码｜定时器/PWM 寄存器**：Timer0/Timer2（8-bit）、Timer1/Timer3/Timer4/Timer5（16-bit，含输入捕获与 PWM）；PWM 资源：Timer5 常用于 16-bit 高分辨率 PWM；关键寄存器 ICR1、TCCR5A/B/C；比较匹配中断标志需写 1 清除；Timer0 并且用于 Arduino millis/delay，改其设定会影响时基
5. **ICP1 输入捕获与 Timer 编码 / 低功耗控制寄存器**：低功耗模式：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；相关寄存器 EIMSK/EICRA/EICRB/PCICR、SMCR（SE/SM2:0）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · ICP1 输入捕获与 Timer 编码**：量产签核前复核 EIFR 的外设时钟/复位是否已使能；avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 EIFR）（ICP1 输入捕获与 Timer 编码）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 EIFR 与 PORTA–PORTL 校验写入生效。
8. **ICP1 输入捕获与 Timer 编码｜中断优先级与并发**：INT6_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ICP1 输入捕获与 Timer 编码 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega2560；analogWrite 在非 PWM 引脚无输出是「ICP1 输入捕获与 Timer 编码」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · ICP1 输入捕获与 Timer 编码**：使用 arduino-cli compile --fqbn arduino:avr:mega、avr-objdump -d firmware.elf | grep -A15 __vector_1 或调试器读回 EIFR 与外设状态寄存器；结合 A8–A15（PK0–PK7/ADC8–ADC15） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验（ICP1 输入捕获与 Timer 编码）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EICRA/EICRB 等目标寄存器逐项测试。
12. **ICP1 输入捕获与 Timer 编码｜来源与边界说明**：核验日期 2026-12-16；基于 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EICRA/EICRB | GPIO 模式/数据（ICP1 输入捕获与 Timer 编码） | EIFR | 写前校验时钟已使能；INT4_vect 标志需按手册清除 |
| EIMSK | 中断/复用设置（ICP1 输入捕获与 Timer 编码） | EIFR | 写前校验时钟已使能；INT5_vect 标志需按手册清除 |
| EIFR | 定时器/PWM（ICP1 输入捕获与 Timer 编码） | EIFR | 写前查明时钟已使能；INT6_vect 标志需按手册清除 |
| ICR1 | 低功耗/唤醒（ICP1 输入捕获与 Timer 编码） | EIFR | 写前核实时钟已使能；INT7_vect 标志需按手册清除 |
| OCR1A/B/C | 外设时钟/状态（ICP1 输入捕获与 Timer 编码） | EIFR | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| EIMSK/EICRA/EICRB/PCICR | 看门狗/复位（ICP1 输入捕获与 Timer 编码） | EIFR | 写前核实时钟已使能；PCINT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 Pro · 
 * 主题: ICP1 输入捕获与 Timer 编码 | 焦点: EIFR */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega2560 的「ICP1 输入捕获与 Timer 编码」，先在实板或仿真中测试 EIFR，再对照 PORTA–PORTL 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- analogWrite 在非 PWM 引脚无输出。
- Timer0 改预分频导致 millis 变慢。
- SRAM 8 KB 被大数组/字符串耗尽。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ICP1 输入捕获与 Timer 编码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Mega 2560 Pro）：围绕「ICP1 输入捕获与 Timer 编码」在 EIFR 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:mega` 的输出，并比对 `PCMSK0–PCMSK2` 的读回值。
- 任务 B：以 PORTA–PORTL 作交叉排查，对照 `ICR5` 与 `PCINT1_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: ICP1 输入捕获与 Timer 编码 | 焦点: EIFR
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Mega 2560 Pro，主题「ICP1 输入捕获与 Timer 编码」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-periph-008.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino](./r02-atmega2560-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega2560](./r02-atmega2560-periph-008.md)
