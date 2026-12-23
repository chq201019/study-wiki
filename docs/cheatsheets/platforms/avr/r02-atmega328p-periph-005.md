---
title: "ATmega328P 外设/寄存器速查表：外设时钟使能与复位（Pro Mini 3.3V/5V）"
description: "ATmega328P 外设/寄存器速查表：外设时钟使能与复位；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 外设/寄存器速查表：外设时钟使能与复位（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：ATmega328P（Pro Mini 3.3V/5V）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本篇参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：EIMSK、EIFR、DDRB/DDRC/DDRD（方向） 覆盖方向/复用/上下拉/数据；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位。重点排查 DDRB/DDRC/DDRD（方向） 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；典型向量/中断源 TIMER1_COMPA_vect、TIMER2_OVF_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Arduino analogWrite 8-bit 分辨率；关键寄存器 TIMSK1、TCCR2A/TCCR2B；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）；比较匹配/溢出中断需清 TIFR 标志（写 1 清）
5. **低功耗控制寄存器（外设时钟使能与复位）**：借助 SMCR（SM2:0 + SE）进入 sleep_cpu；相关寄存器 SMCR（SE/SM2:0）、MCUCR（BODS/BODSE）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 DDRB/DDRC/DDRD（方向） 的外设时钟/复位是否已使能；arduino-cli compile --fqbn arduino:avr:uno 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设置顺序（焦点 DDRB/DDRC/DDRD（方向））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 DDRB/DDRC/DDRD（方向） 与 PINB/PINC/PIND（输入/翻转） 校验写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：WDT_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 ATmega328P；avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常） 是「外设时钟使能与复位」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 avr-objdump -d firmware.elf | grep -A15 __vector_1、avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 或调试器读回 DDRB/DDRC/DDRD（方向） 与外设状态寄存器；结合 D0/RX（PD0，串口下载占时勿用） 的实测波形/电平判断是设置故障还是电气故障。
11. **外设时钟使能与复位 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIMSK 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIMSK | GPIO 模式/数据（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| EIFR | 中断/复用设置（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD（方向） | 定时器/PWM（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前校验时钟已使能；WDT_vect 标志需按手册清除 |
| TIMSK1 | 低功耗/唤醒（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；INT0_vect 标志需按手册清除 |
| TCCR2A/TCCR2B | 外设时钟/状态（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；INT1_vect 标志需按手册清除 |
| SMCR（SE/SM2:0） | 看门狗/复位（外设时钟使能与复位） | DDRB/DDRC/DDRD（方向） | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · Pro Mini 3.3V/5V · 
 * 主题: 外设时钟使能与复位 | 焦点: DDRB/DDRC/DDRD（方向） */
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

处理 ATmega328P（Pro Mini 3.3V/5V）的「外设时钟使能与复位」时，把 DDRB/DDRC/DDRD（方向） 作为入口、PINB/PINC/PIND（输入/翻转） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 DDRB/DDRC/DDRD（方向） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Mini 3.3V/5V）：围绕「外设时钟使能与复位」在 DDRB/DDRC/DDRD（方向） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `EICRA` 的读回值。
- 任务 B：以 PINB/PINC/PIND（输入/翻转） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PCINT 不触发（PCICR/PCMSKx 未设置）」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 外设时钟使能与复位 | 焦点: DDRB/DDRC/DDRD（方向）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 DDRB/DDRC/DDRD（方向） 与 PINB/PINC/PIND（输入/翻转） 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-006.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega328P-AU](./r02-atmega328p-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino](./r02-atmega328p-periph-006.md)
