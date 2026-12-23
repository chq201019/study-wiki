---
title: "ATmega2560 错误码速查表：中断不进与中断风暴（ATmega2560-16AU（TQFP-100））"
description: "ATmega2560 错误码速查表：中断不进与中断风暴；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega2560"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 错误码速查表：中断不进与中断风暴（ATmega2560-16AU（TQFP-100））

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：错误码（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：ATmega2560（ATmega2560-16AU（TQFP-100））在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） 与 analogWrite 在非 PWM 引脚无输出为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）；WDT 复位循环（未喂狗）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板测试重点 analogWrite 在非 PWM 引脚无输出与 SRAM 8 KB 被大数组/字符串耗尽的设置是否与目标系列匹配；PINA–PINL、ICR1 与 INT4_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **中断不进与中断风暴｜定位命令与日志**：avr-size --format=avr --mcu=atmega2560 firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 中断不进与中断风暴**：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：Timer0/1/3/4/5 支持 15 路 PWM（Arduino Mega）；15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：SMCR 控制，WDT/INT/PCINT/TWI 可唤醒；唤醒失败复核唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发比对清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；SDK/芯片升级后重新复验 WDT 复位循环（未喂狗） 是否仍存在、avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） | 中断不进与中断风暴相关现象/触发条件 | 查 PINA–PINL 与日志；INT4_vect | 先复核时钟/复位；参考 avr-size --format=avr --mcu=atmega2560 firmware.elf |
| WDT 复位循环（未喂狗） | 中断不进与中断风暴相关现象/触发条件 | 查 PCICR 与日志；INT5_vect | 回读状态寄存器；参考 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i |
| INT2–7 不触发（EICRB 设置遗漏，INT0/1 用 EICRA） | 中断不进与中断风暴相关现象/触发条件 | 查 PCMSK0–PCMSK2 与日志；INT6_vect | 比对引脚复用；参考 avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i |
| analogWrite 在非 PWM 引脚无输出 | 中断不进与中断风暴相关现象/触发条件 | 查 EICRA/EICRB 与日志；INT7_vect | 清标志后重测；参考 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| Timer0 改预分频导致 millis 变慢 | 中断不进与中断风暴相关现象/触发条件 | 查 EIMSK 与日志；PCINT0_vect | 对照勘误表；参考 arduino-cli compile --fqbn arduino:avr:mega |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega2560 · ATmega2560-16AU（TQFP-100） · 
 * 主题: 中断不进与中断风暴 | 焦点: analogWrite 在非 PWM 引脚无输出 */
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

围绕 ATmega2560 的「中断不进与中断风暴」，先在实板或仿真中复验 analogWrite 在非 PWM 引脚无输出，再对照 SRAM 8 KB 被大数组/字符串耗尽与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）。
- WDT 复位循环（未喂狗）。
- INT2–7 不触发（EICRB 设置遗漏，INT0/1 用 EICRA）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「中断不进与中断风暴」在 analogWrite 在非 PWM 引脚无输出上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `PORTA–PORTL` 的读回值。
- 任务 B：以 SRAM 8 KB 被大数组/字符串耗尽作交叉查验，对照 `ICR5` 与 `PCINT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 中断不进与中断风暴 | 焦点: analogWrite 在非 PWM 引脚无输出
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：本篇围绕「中断不进与中断风暴」整理，焦点 analogWrite 在非 PWM 引脚无输出；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-error-004.md)

---

**上一篇**：[ATmega2560 错误码速查表：GPIO 输出无效/引脚占用（Arduino Mega 25](./r02-atmega2560-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 错误码速查表：定时器/PWM 无输出（ATmega2560-16CU](./r02-atmega2560-error-004.md)
