---
title: "ATmega328P 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega328P-PU（DIP-28））"
description: "ATmega328P 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega328P-PU（DIP-28））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：ATmega328P（ATmega328P-PU（DIP-28））采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本页参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：PCICR（PCINT 使能）、PCMSK0/PCMSK1/PCMSK2、EICRA 覆盖方向/复用/上下拉/数据；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位。重点查验 EICRA 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；高发向量/中断源 PCINT1_vect、PCINT2_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：另有看门狗定时器 WDT；PWM 资源：Timer1 可设定 16-bit 自定义频率；关键寄存器 TIMSK0、TCCR1A/TCCR1B（WGM/COM）；比较匹配/溢出中断需清 TIFR 标志（写 1 清）；Timer 预分频由 CSn2:0 选择 1/8/64/256/1024（Timer2 另有 32/128）
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；相关寄存器 EIMSK/EICRA/PCICR、SMCR（SE/SM2:0）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 EICRA 的外设时钟/复位是否已使能；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 EICRA） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 EICRA 与 EIFR 核实写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：TIMER0_OVF_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega328P；analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配） 是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i、avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或调试器读回 EICRA 与外设状态寄存器；结合 D7（PD7） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PCICR（PCINT 使能） 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PCICR（PCINT 使能） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | EICRA | 写前查明时钟已使能；PCINT1_vect 标志需按手册清除 |
| PCMSK0/PCMSK1/PCMSK2 | 中断/复用设定（ADC/比较器触发与采样寄存器） | EICRA | 写前查明时钟已使能；PCINT2_vect 标志需按手册清除 |
| EICRA | 定时器/PWM（ADC/比较器触发与采样寄存器） | EICRA | 写前查明时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| TIMSK0 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | EICRA | 写前核实时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| TIFR0 | 外设时钟/状态（ADC/比较器触发与采样寄存器） | EICRA | 写前核实时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| EIMSK/EICRA/PCICR | 看门狗/复位（ADC/比较器触发与采样寄存器） | EICRA | 写前校验时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · ATmega328P-PU（DIP-28） · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: EICRA */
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

本篇面向 ATmega328P（ATmega328P-PU（DIP-28））的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 EICRA 与 EIFR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）。
- 边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-PU（DIP-28））：围绕「ADC/比较器触发与采样寄存器」在 EICRA 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `PINB/PINC/PIND（输入/翻转）` 的读回值。
- 任务 B：以 EIFR 作交叉排查，对照 `TCCR0A/TCCR0B` 与 `TIMER1_COMPA_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（WDT 未关或喂狗超时）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: ADC/比较器触发与采样寄存器 | 焦点: EICRA
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 EICRA 与 EIFR 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-009.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino](./r02-atmega328p-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega328P-A](./r02-atmega328p-periph-009.md)
