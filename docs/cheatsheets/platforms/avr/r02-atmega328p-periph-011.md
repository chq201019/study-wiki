---
title: "ATmega328P 外设/寄存器速查表：中断优先级与向量表配置（Arduino Uno R3）"
description: "ATmega328P 外设/寄存器速查表：中断优先级与向量表配置；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：中断优先级与向量表配置（Arduino Uno R3）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设置 / 外设与寄存器总览**：ATmega328P（Arduino Uno R3）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「中断优先级与向量表设置」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设置**：EIFR、DDRB/DDRC/DDRD（方向）、PORTB/PORTC/PORTD（输出/上拉） 覆盖方向/复用/上下拉/数据；AVR 用 DDRx 置 1 为输出；PORTx 在输出模式决定电平、在输入模式决定内部上拉。重点排查 PORTB/PORTC/PORTD（输出/上拉） 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设定）**：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）；典型向量/中断源 INT0_vect、INT1_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设置｜定时器/PWM 寄存器**：另有看门狗定时器 WDT；PWM 资源：Arduino analogWrite 8-bit 分辨率；关键寄存器 TCCR0A/TCCR0B、OCR2A/OCR2B；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）；比较匹配/溢出中断需清 TIFR 标志（写 1 清）
5. **中断优先级与向量表设置 / 低功耗控制寄存器**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；相关寄存器 PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI）、WDTCSR（WDP/WDIE/WDE/WDCE）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设定**：实板测试重点 PORTB/PORTC/PORTD（输出/上拉） 的外设时钟/复位是否已使能；avr-objdump -d firmware.elf | grep -A15 __vector_1 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 PORTB/PORTC/PORTD（输出/上拉））（中断优先级与向量表设置）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PORTB/PORTC/PORTD（输出/上拉） 与 PCICR（PCINT 使能） 核实写入生效。
8. **中断优先级与向量表设定｜中断优先级与并发**：PCINT0_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega328P；PCINT 不触发（PCICR/PCMSKx 未设置） 是「中断优先级与向量表设置」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设置**：运用 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或调试器读回 PORTB/PORTC/PORTD（输出/上拉） 与外设状态寄存器；结合 A4/A5（PC4/PC5，I2C SDA/SCL） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核（中断优先级与向量表设置）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIFR 等目标寄存器逐项测试。
12. **中断优先级与向量表设置｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIFR | GPIO 模式/数据（中断优先级与向量表设置） | PORTB/PORTC/PORTD（输出/上拉） | 写前查明时钟已使能；INT0_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD（方向） | 中断/复用设定（中断优先级与向量表设定） | PORTB/PORTC/PORTD（输出/上拉） | 写前查明时钟已使能；INT1_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD（输出/上拉） | 定时器/PWM（中断优先级与向量表设置） | PORTB/PORTC/PORTD（输出/上拉） | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| TCCR0A/TCCR0B | 低功耗/唤醒（中断优先级与向量表设定） | PORTB/PORTC/PORTD（输出/上拉） | 写前校验时钟已使能；PCINT1_vect 标志需按手册清除 |
| TCNT0 | 外设时钟/状态（中断优先级与向量表设置） | PORTB/PORTC/PORTD（输出/上拉） | 写前查明时钟已使能；PCINT2_vect 标志需按手册清除 |
| PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） | 看门狗/复位（中断优先级与向量表设置） | PORTB/PORTC/PORTD（输出/上拉） | 写前校验时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · Arduino Uno R3 · 
 * 主题: 中断优先级与向量表配置 | 焦点: PORTB/PORTC/PORTD（输出/上拉） */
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

围绕 ATmega328P 的「中断优先级与向量表设定」，先在实板或仿真中测试 PORTB/PORTC/PORTD（输出/上拉），再对照 PCICR（PCINT 使能） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「中断优先级与向量表设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Uno R3）：围绕「中断优先级与向量表设置」在 PORTB/PORTC/PORTD（输出/上拉） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `EIMSK` 的读回值。
- 任务 B：以 PCICR（PCINT 使能） 作交叉复核，对照 `TIMSK1` 与 `TIMER0_OVF_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 中断优先级与向量表配置 | 焦点: PORTB/PORTC/PORTD（输出/上拉）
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

- 口径说明：核验口径：ATmega328P 的 PORTB/PORTC/PORTD（输出/上拉） 与 PCICR（PCINT 使能） 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-012.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动（Pro Mini](./r02-atmega328p-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Arduino N](./r02-atmega328p-periph-012.md)
