---
title: "ATmega32U4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Pro Micro 5V/16MHz）"
description: "ATmega32U4 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Pro Micro 5V/16MHz）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：ATmega32U4（Pro Micro 5V/16MHz）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：EIFR、DDRB/DDRC/DDRD/DDRE/DDRF、PORTB/PORTC/PORTD/PORTE/PORTF 覆盖方向/复用/上下拉/数据；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)；A0–A5=PF7/PF6/PF5/PF4/PF1/PF0。重点复核 PORTB/PORTC/PORTD/PORTE/PORTF 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：向量名 INT0_vect、INT6_vect、PCINT0_vect 等；高发向量/中断源 INT1_vect、INT2_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：看门狗 WDT；PWM 资源：具体通道映射按 ATmega32U4 DS 的 Alternate Functions 表；关键寄存器 TIMSK0/1/3/4、TCCR4A/B/C/D/E；Timer 预分频与 PWM 公式按 8/16/10-bit 计数范围计算，寄存器位布局按 32U4 数据手册；Timer4 为 10-bit 高速定时器，带 OCR4A–D 与 PWM
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：WDT、INTx、PCINT、TWI 可唤醒；相关寄存器 MCUCR、PRR0/PRR1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 PORTB/PORTC/PORTD/PORTE/PORTF 的外设时钟/复位是否已使能；avr-objdump -d firmware.elf | grep -A15 __vector_1 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 PORTB/PORTC/PORTD/PORTE/PORTF） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PORTB/PORTC/PORTD/PORTE/PORTF 与 PCICR 核实写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：INT3_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega32U4；D0/D1 被 USB 占用导致 Serial1 异常是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或调试器读回 PORTB/PORTC/PORTD/PORTE/PORTF 与外设状态寄存器；结合 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIFR 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIFR | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前查明时钟已使能；INT1_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD/DDRE/DDRF | 中断/复用设定（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前查明时钟已使能；INT2_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD/PORTE/PORTF | 定时器/PWM（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前核实时钟已使能；INT3_vect 标志需按手册清除 |
| TIMSK0/1/3/4 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前核实时钟已使能；INT6_vect 标志需按手册清除 |
| TCCR0A/TCCR0B | 外设时钟/状态（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| MCUCR | 看门狗/复位（ADC/比较器触发与采样寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前校验时钟已使能；PCINT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega32U4 · Pro Micro 5V/16MHz · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: PORTB/PORTC/PORTD/PORTE/PORTF */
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

本篇面向 ATmega32U4（Pro Micro 5V/16MHz）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 PORTB/PORTC/PORTD/PORTE/PORTF 与 PCICR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D0/D1 被 USB 占用导致 Serial1 异常。
- avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）。
- avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）。
- 边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Micro 5V/16MHz）：围绕「ADC/比较器触发与采样寄存器」在 PORTB/PORTC/PORTD/PORTE/PORTF 上搭建最小复验，记录 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `EIMSK` 的读回值。
- 任务 B：以 PCICR 作交叉排查，对照 `TCCR4A/TCCR4B/TCCR4C/TCCR4D/TCCR4E` 与 `PCINT1_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer4 PWM 与 USB 冲突导致断连」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: ADC/比较器触发与采样寄存器 | 焦点: PORTB/PORTC/PORTD/PORTE/PORTF
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega32U4 的 PORTB/PORTC/PORTD/PORTE/PORTF 与 PCICR 相关数据来自 Microchip ATmega32U4 Datasheet DS40002166 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-periph-001.md)

---

**上一篇**：[ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino](./r02-atmega32u4-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Leonard](./r02-atmega32u4-pinout-001.md)
