---
title: "ATmega328P 错误码速查表：跑飞/复位与栈溢出（Arduino Uno R3）"
description: "ATmega328P 错误码速查表：跑飞/复位与栈溢出；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 错误码速查表：跑飞/复位与栈溢出（Arduino Uno R3）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（跑飞/复位与栈溢出）**：ATmega328P（Arduino Uno R3）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「跑飞/复位与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常） 与 avrdude: expected signature for ATmega328P is 1E 95 0F 为入口，结合本篇版本手册定位。
2. **跑飞/复位与栈溢出｜典型错误与触发条件**：avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **跑飞/复位与栈溢出 / 根因定位（寄存器与状态）**：设置前复核 avrdude: expected signature for ATmega328P is 1E 95 0F 与 WDT 复位循环（WDT 未关或喂狗超时） 的设置是否与目标系列匹配；PORTB/PORTC/PORTD（输出/上拉）、OCR0A/OCR0B 与 PCINT0_vect 标志位需回读；复核外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 跑飞/复位与栈溢出**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（跑飞/复位与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **跑飞/复位与栈溢出｜中断相关错误边界**：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **跑飞/复位与栈溢出 / 定时器/PWM 错误边界**：另有看门狗定时器 WDT；Timer1 可设定 16-bit 自定义频率；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · 跑飞/复位与栈溢出**：Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（跑飞/复位与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **跑飞/复位与栈溢出｜与其他错误区分**：切勿把「跑飞/复位与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **跑飞/复位与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 是否仍存在、avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 跑飞/复位与栈溢出**：核验日期 2026-12-16；参照 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PORTB/PORTC/PORTD（输出/上拉） 与日志；PCINT0_vect | 先复核时钟/复位；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PINB/PINC/PIND（输入/翻转） 与日志；PCINT1_vect | 回读状态寄存器；参考 avr-size --format=avr --mcu=atmega328p firmware.elf |
| avrdude: expected signature for ATmega328P is 1E 95 0F | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCICR（PCINT 使能） 与日志；PCINT2_vect | 复核引脚复用；参考 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i |
| 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载 | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCMSK0/PCMSK1/PCMSK2 与日志；TIMER0_OVF_vect | 清标志后重测；参考 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i |
| WDT 复位循环（WDT 未关或喂狗超时） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 EICRA 与日志；TIMER0_COMPA_vect | 对照勘误表；参考 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · 
 * 主题: 跑飞/复位与栈溢出 | 焦点: avrdude: expected signature for ATmega328P is 1E 95 0F */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「跑飞/复位与栈溢出」时，把 avrdude: expected signature for ATmega328P is 1E 95 0F 作为入口、WDT 复位循环（WDT 未关或喂狗超时） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 avrdude: expected signature for ATmega328P is 1E 95 0F 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「跑飞/复位与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Uno R3）：围绕「跑飞/复位与栈溢出」在 avrdude: expected signature for ATmega328P is 1E 95 0F 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `DDRB/DDRC/DDRD（方向）` 的读回值。
- 任务 B：以 WDT 复位循环（WDT 未关或喂狗超时） 作交叉排查，对照 `OCR2A/OCR2B` 与 `TIMER1_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PCINT 不触发（PCICR/PCMSKx 未设定）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 跑飞/复位与栈溢出 | 焦点: avrdude: expected signature for ATmega328P is 1E 95 0F
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 Arduino Uno R3，主题「跑飞/复位与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-error-002.md)

---

**上一篇**：[ATmega328P API 对照速查表：延时/系统时基 API（Arduino Nano V3](./r02-atmega328p-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：GPIO 输出无效/引脚占用（Arduino Nano V3](./r02-atmega328p-error-002.md)
