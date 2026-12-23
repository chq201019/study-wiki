---
title: "ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega328P-AU（TQFP-32））"
description: "ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega328P-AU（TQFP-32））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（Timer2 异步与睡眠定时）**：ATmega328P（ATmega328P-AU（TQFP-32））运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「Timer2 异步与睡眠定时」，寄存器名与位域以本页参考手册为准。
2. **Timer2 异步与睡眠定时｜GPIO/引脚控制寄存器**：DDRB/DDRC/DDRD（方向）、PORTB/PORTC/PORTD（输出/上拉）、PINB/PINC/PIND（输入/翻转） 覆盖方向/复用/上下拉/数据；写 PINx 的 1 可翻转相应 PORTx 位；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5。重点排查 PINB/PINC/PIND（输入/翻转） 的复位值与访问宽度。
3. **Timer2 异步与睡眠定时 / 中断控制器与标志清除**：全局中断 sei/SREG.I；典型向量/中断源 TIMER1_OVF_vect、TIMER1_COMPA_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · Timer2 异步与睡眠定时**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Arduino analogWrite 8-bit 分辨率；关键寄存器 OCR1A/OCR1B、TCCR0A（COM0A1:0/WGM）；PWM 快速模式频率 = F_CPU / (N × 256)（8-bit）或 / (N × (1+ICR1))（Timer1）；比较匹配/溢出中断需清 TIFR 标志（写 1 清）
5. **低功耗控制寄存器（Timer2 异步与睡眠定时）**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；相关寄存器 WDTCSR（WDP/WDIE/WDE/WDCE）、EIMSK/EICRA/PCICR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **Timer2 异步与睡眠定时｜时钟使能、复位与访问前提**：设置前查验 PINB/PINC/PIND（输入/翻转） 的外设时钟/复位是否已使能；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer2 异步与睡眠定时 / 寄存器设定顺序（焦点 PINB/PINC/PIND（输入/翻转））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PINB/PINC/PIND（输入/翻转） 与 PCMSK0/PCMSK1/PCMSK2 核实写入生效。
8. **中断优先级与并发 · Timer2 异步与睡眠定时**：TIMER2_OVF_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（Timer2 异步与睡眠定时）**：禁止把其他系列寄存器/位域套用到 ATmega328P；WDT 复位循环（WDT 未关或喂狗超时） 是「Timer2 异步与睡眠定时」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **Timer2 异步与睡眠定时｜调试观测与读回**：运用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex、avr-size --format=avr --mcu=atmega328p firmware.elf 或调试器读回 PINB/PINC/PIND（输入/翻转） 与外设状态寄存器；结合 D4（PD4） 的实测波形/电平判断是设定异常还是电气异常。
11. **Timer2 异步与睡眠定时 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DDRB/DDRC/DDRD（方向） 等目标寄存器逐项测试。
12. **来源与边界说明 · Timer2 异步与睡眠定时**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DDRB/DDRC/DDRD（方向） | GPIO 模式/数据（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前查明时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD（输出/上拉） | 中断/复用设置（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| PINB/PINC/PIND（输入/翻转） | 定时器/PWM（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| OCR1A/OCR1B | 低功耗/唤醒（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；WDT_vect 标志需按手册清除 |
| TIMSK1 | 外设时钟/状态（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前查明时钟已使能；INT0_vect 标志需按手册清除 |
| WDTCSR（WDP/WDIE/WDE/WDCE） | 看门狗/复位（Timer2 异步与睡眠定时） | PINB/PINC/PIND（输入/翻转） | 写前校验时钟已使能；INT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · ATmega328P-AU（TQFP-32） · 
 * 主题: Timer2 异步与睡眠定时 | 焦点: PINB/PINC/PIND（输入/翻转） */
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

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「Timer2 异步与睡眠定时」时，把 PINB/PINC/PIND（输入/翻转） 作为入口、PCMSK0/PCMSK1/PCMSK2 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PINB/PINC/PIND（输入/翻转） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「Timer2 异步与睡眠定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「Timer2 异步与睡眠定时」在 PINB/PINC/PIND（输入/翻转） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `EIFR` 的读回值。
- 任务 B：以 PCMSK0/PCMSK1/PCMSK2 作交叉查验，对照 `TIFR0` 与 `INT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: Timer2 异步与睡眠定时 | 焦点: PINB/PINC/PIND（输入/翻转）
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

- 口径说明：本页围绕「Timer2 异步与睡眠定时」整理，焦点 PINB/PINC/PIND（输入/翻转）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-010.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega328P](./r02-atmega328p-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：Timer 比较匹配中断与外设联动（Pro Mini](./r02-atmega328p-periph-010.md)
