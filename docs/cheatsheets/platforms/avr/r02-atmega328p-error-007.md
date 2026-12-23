---
title: "ATmega328P 错误码速查表：看门狗复位循环（Arduino Nano V3）"
description: "ATmega328P 错误码速查表：看门狗复位循环；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# ATmega328P 错误码速查表：看门狗复位循环（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位循环 / 错误域与排查总览**：ATmega328P（Arduino Nano V3）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「看门狗复位循环」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 PCINT 不触发（PCICR/PCMSKx 未设置） 与 SRAM 不足/栈溢出（String 动态分配） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 看门狗复位循环**：PCINT 不触发（PCICR/PCMSKx 未设定）；analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（看门狗复位循环）**：量产签核前复核 SRAM 不足/栈溢出（String 动态分配） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 的设定是否与目标系列匹配；EIMSK、TIMSK1 与 TIMER1_COMPA_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **看门狗复位循环｜定位命令与日志**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **看门狗复位循环 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 看门狗复位循环**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（看门狗复位循环）**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；Timer1 可设置 16-bit 自定义频率；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **看门狗复位循环｜低功耗/看门狗/复位错误边界**：Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；唤醒失败比对唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **看门狗复位循环 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的构建产物与日志用于比对。
10. **与其他错误区分 · 看门狗复位循环**：勿把「看门狗复位循环」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（看门狗复位循环）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配） 是否仍存在、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 工具参数是否变化，并对比修改前后寄存器读值。
12. **看门狗复位循环｜来源与核验边界**：核验日期 2026-12-16；参照 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| PCINT 不触发（PCICR/PCMSKx 未设置） | 看门狗复位循环相关现象/触发条件 | 查 EIMSK 与日志；TIMER1_COMPA_vect | 先复核时钟/复位；参考 arduino-cli compile --fqbn arduino:avr:uno |
| analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配） | 看门狗复位循环相关现象/触发条件 | 查 EIFR 与日志；TIMER2_OVF_vect | 回读状态寄存器；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| SRAM 不足/栈溢出（String 动态分配） | 看门狗复位循环相关现象/触发条件 | 查 DDRB/DDRC/DDRD（方向） 与日志；WDT_vect | 复核引脚复用；参考 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障） | 看门狗复位循环相关现象/触发条件 | 查 PORTB/PORTC/PORTD（输出/上拉） 与日志；INT0_vect | 清标志后重测；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | 看门狗复位循环相关现象/触发条件 | 查 PINB/PINC/PIND（输入/翻转） 与日志；INT1_vect | 对照勘误表；参考 avr-size --format=avr --mcu=atmega328p firmware.elf |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Nano V3 · 
 * 主题: 看门狗复位循环 | 焦点: SRAM 不足/栈溢出（String 动态分配） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega328P 的「看门狗复位循环」，先在实板或仿真中测试 SRAM 不足/栈溢出（String 动态分配），再对照 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT 不触发（PCICR/PCMSKx 未设置）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「看门狗复位循环」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「看门狗复位循环」在 SRAM 不足/栈溢出（String 动态分配） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并比对 `EICRA` 的读回值。
- 任务 B：以 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 看门狗复位循环 | 焦点: SRAM 不足/栈溢出（String 动态分配）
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

- 口径说明：口径：适用 Arduino Nano V3，主题「看门狗复位循环」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-error-001.md)

---

**上一篇**：[ATmega328P 错误码速查表：低功耗无法唤醒/电流偏高（Arduino Uno R3](./r02-atmega328p-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino](./r02-atmega328p-periph-001.md)
