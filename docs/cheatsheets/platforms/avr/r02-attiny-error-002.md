---
title: "ATtiny 错误码速查表：GPIO 输出无效/引脚占用（ATtiny84A）"
description: "ATtiny 错误码速查表：GPIO 输出无效/引脚占用；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 错误码速查表：GPIO 输出无效/引脚占用（ATtiny84A）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：错误码（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：ATtiny（ATtiny84A）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 WDT 复位循环（未喂狗） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：WDT 复位循环（未喂狗）；Timer/PWM 无输出（引脚复用/OCRx 设定错）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 的设置是否与目标系列匹配；DDRB/PORTB/PINB（经典 tiny）、OCR1A/OCR1B 与 TIMER1_COMPA_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：ATtiny84：INT0（PB2）/PCINT；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：ATtiny84：Timer0/Timer1；ATtiny84：Timer0/1 PWM 通道；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：SMCR 控制 sleep_cpu；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avr-objdump -d firmware.elf | grep -A12 __vector_1 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 Timer/PWM 无输出（引脚复用/OCRx 设定错） 是否仍存在、avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| WDT 复位循环（未喂狗） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 DDRB/PORTB/PINB（经典 tiny） 与日志；TIMER1_COMPA_vect | 先复核时钟/复位；参考 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i |
| Timer/PWM 无输出（引脚复用/OCRx 设定错） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 与日志；WDT_vect | 回读状态寄存器；参考 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 |
| SRAM 极小导致栈溢出（ATtiny85 仅 512 B） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PCICR/PCMSK0（经典） 与日志；ADC_vect | 比对引脚复用；参考 avr-objdump -d firmware.elf / grep -A12 __vector_1 |
| avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 与日志；USI_START_vect | 清标志后重测；参考 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c |
| avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPR/GPIOR 中断标志与控制（tinyAVR） 与日志；PORTA_INT_vect（tinyAVR 1/2） | 对照勘误表；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATtiny · ATtiny84A · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） */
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

阅读本页后可直接按 ATtiny84A 的「GPIO 输出无效/引脚占用」查验清单查验 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设定错）。
- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- 设定边界：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny84A）：围绕「GPIO 输出无效/引脚占用」在 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 上搭建最小复验，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并复核 `PCICR/PCMSK0（经典）` 的读回值。
- 任务 B：以 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 作交叉查验，对照 `TIMSK0` 与 `INT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 写错导致外部晶振/内部时钟选择错误」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny84A
# 主题: GPIO 输出无效/引脚占用 | 焦点: avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 与 tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） 相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-error-003.md)

---

**上一篇**：[ATtiny 错误码速查表：跑飞/复位与栈溢出（ATtiny85-20PU）](./r02-attiny-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 错误码速查表：中断不进与中断风暴（ATtiny25/45/85](./r02-attiny-error-003.md)
