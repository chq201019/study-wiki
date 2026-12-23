---
title: "ATmega328P 错误码速查表：GPIO 输出无效/引脚占用（Arduino Nano V3）"
description: "ATmega328P 错误码速查表：GPIO 输出无效/引脚占用；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 错误码速查表：GPIO 输出无效/引脚占用（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：ATmega328P（Arduino Nano V3）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 WDT 复位循环（WDT 未关或喂狗超时） 与 PCINT 不触发（PCICR/PCMSKx 未设定） 为入口，结合本页版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：WDT 复位循环（WDT 未关或喂狗超时）；INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 PCINT 不触发（PCICR/PCMSKx 未设置） 与 SRAM 不足/栈溢出（String 动态分配） 的设置是否与目标系列匹配；PCMSK0/PCMSK1/PCMSK2、TIMSK1 与 TIMER1_COMPA_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；Timer1 可设定 16-bit 自定义频率；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 arduino-cli compile --fqbn arduino:avr:uno 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） 是否仍存在、avr-objdump -d firmware.elf | grep -A15 __vector_1 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| WDT 复位循环（WDT 未关或喂狗超时） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PCMSK0/PCMSK1/PCMSK2 与日志；TIMER1_COMPA_vect | 先复核时钟/复位；参考 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i |
| INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 EICRA 与日志；TIMER2_OVF_vect | 回读状态寄存器；参考 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| PCINT 不触发（PCICR/PCMSKx 未设置） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 EIMSK 与日志；WDT_vect | 复核引脚复用；参考 arduino-cli compile --fqbn arduino:avr:uno |
| analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 EIFR 与日志；INT0_vect | 清标志后重测；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| SRAM 不足/栈溢出（String 动态分配） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 DDRB/DDRC/DDRD（方向） 与日志；INT1_vect | 对照勘误表；参考 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · Arduino Nano V3 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: PCINT 不触发（PCICR/PCMSKx 未配置） */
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

阅读本页后可直接按 Arduino Nano V3 的「GPIO 输出无效/引脚占用」比对清单查验 PCINT 不触发（PCICR/PCMSKx 未设定） 与 SRAM 不足/栈溢出（String 动态分配），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- 设定边界：PCINT 不触发（PCICR/PCMSKx 未设定） 与 SRAM 不足/栈溢出（String 动态分配） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「GPIO 输出无效/引脚占用」在 PCINT 不触发（PCICR/PCMSKx 未设定） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `PCICR（PCINT 使能）` 的读回值。
- 任务 B：以 SRAM 不足/栈溢出（String 动态分配） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: GPIO 输出无效/引脚占用 | 焦点: PCINT 不触发（PCICR/PCMSKx 未配置）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 PCINT 不触发（PCICR/PCMSKx 未设定） 与 SRAM 不足/栈溢出（String 动态分配） 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-error-003.md)

---

**上一篇**：[ATmega328P 错误码速查表：跑飞/复位与栈溢出（Arduino Uno R3](./r02-atmega328p-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：中断不进与中断风暴（ATmega328P-PU（DIP-28](./r02-atmega328p-error-003.md)
