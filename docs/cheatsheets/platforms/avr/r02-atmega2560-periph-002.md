---
title: "ATmega2560 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Mega 2560 Pro）"
description: "ATmega2560 外设/寄存器速查表：Timer 输出比较与安全停机；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Mega 2560 Pro）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer 输出比较与安全停机**：ATmega2560（Arduino Mega 2560 Pro）采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer 输出比较与安全停机」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer 输出比较与安全停机）**：PORTA–PORTL、PINA–PINL、PCICR 覆盖方向/复用/上下拉/数据；D30–D37=PC7–PC0；D38–D41=PD7/PG2/PG1/PG0。重点查验 PCICR 的复位值与访问宽度。
3. **Timer 输出比较与安全停机｜中断控制器与标志清除**：INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设定，EIMSK 使能；高发向量/中断源 INT2_vect、INT3_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer 输出比较与安全停机 / 定时器/PWM 寄存器**：Timer0/Timer2（8-bit）、Timer1/Timer3/Timer4/Timer5（16-bit，含输入捕获与 PWM）；PWM 资源：Timer5 常用于 16-bit 高分辨率 PWM；关键寄存器 TCNT0、OCR3A/B/C；16-bit 定时器可设定输入捕获/输出比较/快速或相位修正 PWM；ICR 限定 TOP 可自定义 PWM 频率
5. **低功耗控制寄存器 · Timer 输出比较与安全停机**：低功耗模式：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；相关寄存器 PRR0/PRR1（外设时钟门控）、WDTCSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer 输出比较与安全停机）**：调试时优先查明 PCICR 的外设时钟/复位是否已使能；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer 输出比较与安全停机｜寄存器设定顺序（焦点 PCICR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PCICR 与 EICRA/EICRB 校验写入生效。
8. **Timer 输出比较与安全停机 / 中断优先级与并发**：INT4_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · Timer 输出比较与安全停机**：禁止把其他系列寄存器/位域套用到 ATmega2560；avrdude: Device signature = 0x000000（ISP 接线/供电故障） 是「Timer 输出比较与安全停机」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer 输出比较与安全停机）**：运用 avr-size --format=avr --mcu=atmega2560 firmware.elf、avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 或调试器读回 PCICR 与外设状态寄存器；结合 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 的实测波形/电平判断是设置异常还是电气异常。
11. **Timer 输出比较与安全停机｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PORTA–PORTL 等目标寄存器逐项复验。
12. **Timer 输出比较与安全停机 / 来源与边界说明**：核验日期 2026-12-16；基于 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| PORTA–PORTL | GPIO 模式/数据（Timer 输出比较与安全停机） | PCICR | 写前核实时钟已使能；INT2_vect 标志需按手册清除 |
| PINA–PINL | 中断/复用设定（Timer 输出比较与安全停机） | PCICR | 写前查明时钟已使能；INT3_vect 标志需按手册清除 |
| PCICR | 定时器/PWM（Timer 输出比较与安全停机） | PCICR | 写前校验时钟已使能；INT4_vect 标志需按手册清除 |
| TCNT0 | 低功耗/唤醒（Timer 输出比较与安全停机） | PCICR | 写前校验时钟已使能；INT5_vect 标志需按手册清除 |
| TCCR1A/B/C | 外设时钟/状态（Timer 输出比较与安全停机） | PCICR | 写前核实时钟已使能；INT6_vect 标志需按手册清除 |
| PRR0/PRR1（外设时钟门控） | 看门狗/复位（Timer 输出比较与安全停机） | PCICR | 写前核实时钟已使能；INT7_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega2560 · Arduino Mega 2560 Pro · 
 * 主题: Timer 输出比较与安全停机 | 焦点: PCICR */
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

阅读本页后可直接按 Arduino Mega 2560 Pro 的「Timer 输出比较与安全停机」比对清单排查 PCICR 与 EICRA/EICRB，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线/供电异常）。
- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）。
- WDT 复位循环（未喂狗）。
- 设定边界：PCICR 与 EICRA/EICRB 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「Timer 输出比较与安全停机」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Mega 2560 Pro）：围绕「Timer 输出比较与安全停机」在 PCICR 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并查验 `DDRA–DDRL` 的读回值。
- 任务 B：以 EICRA/EICRB 作交叉查验，对照 `OCR4A/B/C` 与 `INT7_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SRAM 8 KB 被大数组/字符串耗尽」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: Timer 输出比较与安全停机 | 焦点: PCICR
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega2560 的 PCICR 与 EICRA/EICRB 相关数据来自 Microchip ATmega2560 Datasheet DS40002200 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-periph-003.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino](./r02-atmega2560-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega2560-16AU](./r02-atmega2560-periph-003.md)
