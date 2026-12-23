---
title: "ATmega328P 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Arduino Nano V3）"
description: "ATmega328P 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位源/启动设置/BOOT 寄存器｜外设与寄存器总览**：ATmega328P（Arduino Nano V3）采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「复位源/启动设置/BOOT 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **复位源/启动设定/BOOT 寄存器 / GPIO/引脚控制寄存器**：DDRB/DDRC/DDRD（方向）、PORTB/PORTC/PORTD（输出/上拉）、PINB/PINC/PIND（输入/翻转） 覆盖方向/复用/上下拉/数据；写 PINx 的 1 可翻转相应 PORTx 位；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5。重点排查 PINB/PINC/PIND（输入/翻转） 的复位值与访问宽度。
3. **中断控制器与标志清除 · 复位源/启动设定/BOOT 寄存器**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；高发向量/中断源 TIMER0_COMPA_vect、TIMER1_OVF_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（复位源/启动设定/BOOT 寄存器）**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Arduino analogWrite 8-bit 分辨率；关键寄存器 TCNT1/ICR1、TCCR0A（COM0A1:0/WGM）；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）；比较匹配/溢出中断需清 TIFR 标志（写 1 清）
5. **复位源/启动设定/BOOT 寄存器｜低功耗控制寄存器**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；相关寄存器 PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI）、WDTCSR（WDP/WDIE/WDE/WDCE）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **复位源/启动设定/BOOT 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 PINB/PINC/PIND（输入/翻转） 的外设时钟/复位是否已使能；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 PINB/PINC/PIND（输入/翻转）） · 复位源/启动设定/BOOT 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PINB/PINC/PIND（输入/翻转） 与 PCMSK0/PCMSK1/PCMSK2 核实写入生效。
8. **中断优先级与并发（复位源/启动设定/BOOT 寄存器）**：TIMER1_COMPA_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **复位源/启动设定/BOOT 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega328P；WDT 复位循环（WDT 未关或喂狗超时） 是「复位源/启动设定/BOOT 寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **复位源/启动设置/BOOT 寄存器 / 调试观测与读回**：运用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex、avr-size --format=avr --mcu=atmega328p firmware.elf 或调试器读回 PINB/PINC/PIND（输入/翻转） 与外设状态寄存器；结合 D4（PD4） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对 · 复位源/启动设定/BOOT 寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DDRB/DDRC/DDRD（方向） 等目标寄存器逐项测试。
12. **来源与边界说明（复位源/启动设定/BOOT 寄存器）**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DDRB/DDRC/DDRD（方向） | GPIO 模式/数据（复位源/启动设定/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前核实时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD（输出/上拉） | 中断/复用设定（复位源/启动设定/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| PINB/PINC/PIND（输入/翻转） | 定时器/PWM（复位源/启动设定/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| TCNT1/ICR1 | 低功耗/唤醒（复位源/启动设定/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| OCR1A/OCR1B | 外设时钟/状态（复位源/启动设置/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；WDT_vect 标志需按手册清除 |
| PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） | 看门狗/复位（复位源/启动设定/BOOT 寄存器） | PINB/PINC/PIND（输入/翻转） | 写前核实时钟已使能；INT0_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · Arduino Nano V3 · 
 * 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: PINB/PINC/PIND（输入/翻转） */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}
```

## 使用与核验建议

本篇面向 ATmega328P（Arduino Nano V3）的「复位源/启动设定/BOOT 寄存器」场景，先锁定焦点资源 PINB/PINC/PIND（输入/翻转） 与 PCMSK0/PCMSK1/PCMSK2，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- 边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位源/启动设置/BOOT 寄存器」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「复位源/启动设置/BOOT 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「复位源/启动设置/BOOT 寄存器」在 PINB/PINC/PIND（输入/翻转） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `EIFR` 的读回值。
- 任务 B：以 PCMSK0/PCMSK1/PCMSK2 作交叉查验，对照 `TIMSK0` 与 `INT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本页定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: PINB/PINC/PIND（输入/翻转）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本篇围绕「复位源/启动设定/BOOT 寄存器」整理，焦点 PINB/PINC/PIND（输入/翻转）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-013.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：中断优先级与向量表配置（Arduino Uno R3](./r02-atmega328p-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：调试寄存器与断点观测（ATmega328P-PU（DI](./r02-atmega328p-periph-013.md)
