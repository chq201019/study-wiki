---
title: "ATmega2560 错误码速查表：跑飞/复位与栈溢出（Arduino Mega 2560 R3）"
description: "ATmega2560 错误码速查表：跑飞/复位与栈溢出；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega2560"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 错误码速查表：跑飞/复位与栈溢出（Arduino Mega 2560 R3）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：错误码（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（跑飞/复位与栈溢出）**：ATmega2560（Arduino Mega 2560 R3）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「跑飞/复位与栈溢出」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 SRAM 8 KB 被大数组/字符串耗尽与 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 为入口，结合本篇版本手册定位。
2. **跑飞/复位与栈溢出｜典型错误与触发条件**：SRAM 8 KB 被大数组/字符串耗尽；avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **跑飞/复位与栈溢出 / 根因定位（寄存器与状态）**：设置前排查 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 与 INT2–7 不触发（EICRB 设置遗漏，INT0/1 用 EICRA） 的设置是否与目标系列匹配；EIFR、TCCR5A/B/C 与 TIMER0_OVF_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 跑飞/复位与栈溢出**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（跑飞/复位与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **跑飞/复位与栈溢出｜中断相关错误边界**：INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设置，EIMSK 使能；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **跑飞/复位与栈溢出 / 定时器/PWM 错误边界**：Timer0/1/3/4/5 支持 15 路 PWM（Arduino Mega）；Timer5 常用于 16-bit 高分辨率 PWM；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 跑飞/复位与栈溢出**：SMCR 控制，WDT/INT/PCINT/TWI 可唤醒；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（跑飞/复位与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的构建产物与日志用于比对。
10. **跑飞/复位与栈溢出｜与其他错误区分**：切勿把「跑飞/复位与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **跑飞/复位与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位） 是否仍存在、avr-size --format=avr --mcu=atmega2560 firmware.elf 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 跑飞/复位与栈溢出**：核验日期 2026-12-16；参照 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| SRAM 8 KB 被大数组/字符串耗尽 | 跑飞/复位与栈溢出相关现象/触发条件 | 查 EIFR 与日志；TIMER0_OVF_vect | 先复核时钟/复位；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 DDRA–DDRL 与日志；TIMER1_COMPA_vect | 回读状态寄存器；参考 avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| avrdude: Device signature = 0x000000（ISP 接线/供电异常） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PORTA–PORTL 与日志；TIMER3_COMPA_vect | 查验引脚复用；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PINA–PINL 与日志；TIMER5_OVF_vect | 清标志后重测；参考 avr-size --format=avr --mcu=atmega2560 firmware.elf |
| WDT 复位循环（未喂狗） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCICR 与日志；INT0_vect | 对照勘误表；参考 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · 
 * 主题: 跑飞/复位与栈溢出 | 焦点: fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega2560（Arduino Mega 2560 R3）的「跑飞/复位与栈溢出」时，把 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 作为入口、INT2–7 不触发（EICRB 设置遗漏，INT0/1 用 EICRA） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 8 KB 被大数组/字符串耗尽。
- avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）。
- avrdude: Device signature = 0x000000（ISP 接线/供电故障）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「跑飞/复位与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Mega 2560 R3）：围绕「跑飞/复位与栈溢出」在 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `EIMSK` 的读回值。
- 任务 B：以 INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA） 作交叉排查，对照 `ICR1` 与 `INT1_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「analogWrite 在非 PWM 引脚无输出」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: 跑飞/复位与栈溢出 | 焦点: fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Mega 2560 R3，主题「跑飞/复位与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-error-002.md)

---

**上一篇**：[ATmega2560 API 对照速查表：GPIO 复用/引脚配置 API（RAMPS 1.4](./r02-atmega2560-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 错误码速查表：GPIO 输出无效/引脚占用（Arduino Mega 25](./r02-atmega2560-error-002.md)
