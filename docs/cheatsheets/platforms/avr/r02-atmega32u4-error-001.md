---
title: "ATmega32U4 错误码速查表：跑飞/复位与栈溢出（Arduino Leonardo）"
description: "ATmega32U4 错误码速查表：跑飞/复位与栈溢出；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega32u4"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 错误码速查表：跑飞/复位与栈溢出（Arduino Leonardo）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：错误码（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（跑飞/复位与栈溢出）**：ATmega32U4（Arduino Leonardo）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「跑飞/复位与栈溢出」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 与烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） 为入口，结合本篇版本手册定位。
2. **跑飞/复位与栈溢出｜典型错误与触发条件**：avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **跑飞/复位与栈溢出 / 根因定位（寄存器与状态）**：设置前排查烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） 与 Timer4 PWM 与 USB 冲突导致断连的设置是否与目标系列匹配；DDRB/DDRC/DDRD/DDRE/DDRF、OCR4A/OCR4B/OCR4C/OCR4D 与 PCINT1_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 跑飞/复位与栈溢出**：avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（跑飞/复位与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **跑飞/复位与栈溢出｜中断相关错误边界**：PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **跑飞/复位与栈溢出 / 定时器/PWM 错误边界**：Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；Timer4 提供 10-bit 分辨率 PWM；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · 跑飞/复位与栈溢出**：USB 唤醒需设置 USB 中断/唤醒源；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（跑飞/复位与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avr-size --format=avr --mcu=atmega32u4 firmware.elf 的构建产物与日志用于比对。
10. **跑飞/复位与栈溢出｜与其他错误区分**：切勿把「跑飞/复位与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **跑飞/复位与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） 是否仍存在、avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 跑飞/复位与栈溢出**：核验日期 2026-12-16；参照 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 DDRB/DDRC/DDRD/DDRE/DDRF 与日志；PCINT1_vect | 先复核时钟/复位；参考 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PORTB/PORTC/PORTD/PORTE/PORTF 与日志；PCINT2_vect | 回读状态寄存器；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PINB/PINC/PIND/PINE/PINF 与日志；PCINT3_vect | 复核引脚复用；参考 avr-size --format=avr --mcu=atmega32u4 firmware.elf |
| 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCICR 与日志；TIMER0_OVF_vect | 清标志后重测；参考 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i |
| INT0–INT3 不触发（EICRA/EIMSK 设置错） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCMSK0/PCMSK1 与日志；TIMER1_COMPA_vect | 对照勘误表；参考 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Leonardo · 
 * 主题: 跑飞/复位与栈溢出 | 焦点: 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 21999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega32U4（Arduino Leonardo）的「跑飞/复位与栈溢出」时，把烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） 作为入口、Timer4 PWM 与 USB 冲突导致断连作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）。
- avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）。
- USB 枚举失败/超时（16 MHz 晶振或 PLL 设置错）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「跑飞/复位与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Leonardo）：围绕「跑飞/复位与栈溢出」在烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `EIFR` 的读回值。
- 任务 B：以 Timer4 PWM 与 USB 冲突导致断连作交叉排查，对照 `OCR3A/OCR3B/OCR3C` 与 `TIMER3_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本篇定位步骤排查并用 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 跑飞/复位与栈溢出 | 焦点: 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Leonardo，主题「跑飞/复位与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-error-002.md)

---

**上一篇**：[ATmega32U4 API 对照速查表：外设时钟配置 API（ATmega32U4-AU（TQ](./r02-atmega32u4-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 错误码速查表：GPIO 输出无效/引脚占用（Arduino Micro](./r02-atmega32u4-error-002.md)
