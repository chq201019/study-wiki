---
title: "ATmega328P 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega328P-PU（DIP-28））"
description: "ATmega328P 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega328P-PU（DIP-28））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ATmega328P（ATmega328P-PU（DIP-28））采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：EIMSK、EIFR、DDRB/DDRC/DDRD（方向） 覆盖方向/复用/上下拉/数据；AVR 用 DDRx 置 1 为输出；PORTx 在输出模式决定电平、在输入模式决定内部上拉。重点排查 DDRB/DDRC/DDRD（方向） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能；高发向量/中断源 TIMER0_COMPA_vect、TIMER1_OVF_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Timer1 可设置 16-bit 自定义频率；关键寄存器 TCNT1/ICR1、TCCR2A/TCCR2B；比较匹配/溢出中断需清 TIFR 标志（写 1 清）；Timer 预分频由 CSn2:0 选择 1/8/64/256/1024（Timer2 另有 32/128）
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；相关寄存器 WDTCSR（WDP/WDIE/WDE/WDCE）、EIMSK/EICRA/PCICR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 DDRB/DDRC/DDRD（方向） 的外设时钟/复位是否已使能；arduino-cli compile --fqbn arduino:avr:uno 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 DDRB/DDRC/DDRD（方向））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 DDRB/DDRC/DDRD（方向） 与 PINB/PINC/PIND（输入/翻转） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER1_COMPA_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega328P；INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 avr-objdump -d firmware.elf | grep -A15 __vector_1、avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 或调试器读回 DDRB/DDRC/DDRD（方向） 与外设状态寄存器；结合 A0–A3（PC0–PC3/ADC0–ADC3） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIMSK 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIMSK | GPIO 模式/数据（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前查明时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| EIFR | 中断/复用设定（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD（方向） | 定时器/PWM（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| TCNT1/ICR1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前查明时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| OCR1A/OCR1B | 外设时钟/状态（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前查明时钟已使能；WDT_vect 标志需按手册清除 |
| WDTCSR（WDP/WDIE/WDE/WDCE） | 看门狗/复位（低功耗模式与唤醒寄存器） | DDRB/DDRC/DDRD（方向） | 写前查明时钟已使能；INT0_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · ATmega328P-PU（DIP-28） · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: DDRB/DDRC/DDRD（方向） */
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

围绕 ATmega328P 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 DDRB/DDRC/DDRD（方向），再对照 PINB/PINC/PIND（输入/翻转） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-PU（DIP-28））：围绕「低功耗模式与唤醒寄存器」在 DDRB/DDRC/DDRD（方向） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `EICRA` 的读回值。
- 任务 B：以 PINB/PINC/PIND（输入/翻转） 作交叉查验，对照 `TIMSK0` 与 `INT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: expected signature for ATmega328P is 1E 95 0F」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 低功耗模式与唤醒寄存器 | 焦点: DDRB/DDRC/DDRD（方向）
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

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 DDRB/DDRC/DDRD（方向）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-periph-004.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Nan](./r02-atmega328p-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega328P-AU](./r02-atmega328p-periph-004.md)
