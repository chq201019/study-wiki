---
title: "ATmega328P 引脚映射速查表：电机驱动/舵机 PWM 引脚（Arduino Nano V3）"
description: "ATmega328P 引脚映射速查表：电机驱动/舵机 PWM 引脚；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATmega328P 引脚映射速查表：电机驱动/舵机 PWM 引脚（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（电机驱动/舵机 PWM 引脚）**：ATmega328P 适用 Arduino Nano V3；8-bit AVR（Harvard，32 个通用寄存器）；PB0–PB7（PORTB，8 位）、PC0–PC6（PORTC，7 位，PC6 为 RESET）、PD0–PD7（PORTD，8 位）；共 23 个可编程 GPIO（含 PC6 作 RESET 时少 1 个）。本篇聚焦「电机驱动/舵机 PWM 引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **电机驱动/舵机 PWM 引脚｜复用与方向设定机制**：EIFR、DDRB/DDRC/DDRD（方向） 决定引脚方向与复用；写 PINx 的 1 可翻转相应 PORTx 位；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5。本篇焦点资源为 D2（PD2/INT0），需与 D4（PD4） 一并比对是否共享同一端口/定时器/中断组。
3. **电机驱动/舵机 PWM 引脚 / 中断/定时器/PWM 引脚**：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发）；定时器资源：另有看门狗定时器 WDT；PWM 资源：Arduino analogWrite 8-bit 分辨率。常用向量/通道参考 TIMER1_COMPA_vect、TIMER2_OVF_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 电机驱动/舵机 PWM 引脚**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；重点引脚（含复位/启动相关）D5（PD5/OC0B/PWM）、D6（PD6/OC0A/PWM）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电机驱动/舵机 PWM 引脚」的首要排查项。
5. **GPIO 电气与驱动能力（电机驱动/舵机 PWM 引脚）**：设定前查验 D2（PD2/INT0） 的输入阈值/输出电流/上下拉设定；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用；AVR 用 DDRx 置 1 为输出；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **电机驱动/舵机 PWM 引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-objdump -d firmware.elf | grep -A15 __vector_1；D7（PD7） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **电机驱动/舵机 PWM 引脚 / 焦点引脚/资源细查**：D2（PD2/INT0） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 D4（PD4） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 电机驱动/舵机 PWM 引脚**：舵机 SG90（D9/PB1，Timer1 50 Hz）、无源蜂鸣器（D8/PB0，Timer1 或 tone）、继电器模块（D7/PD7 + 三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换设计电平与限流。
9. **低功耗与定时引脚约束（电机驱动/舵机 PWM 引脚）**：借助 SMCR（SM2:0 + SE）进入 sleep_cpu；低功耗唤醒引脚需来自 MCUCR（BODS/BODSE） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **电机驱动/舵机 PWM 引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28）、ATmega328P-AU（TQFP-32））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **电机驱动/舵机 PWM 引脚 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 电机驱动/舵机 PWM 引脚**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电机驱动/舵机 PWM 引脚） | D3（PD3/INT1/OC2B/PWM） | 焦点 D2（PD2/INT0） | 按本篇 Pin Definitions 比对复用/电平；TIMER1_COMPA_vect（Arduino Nano V3） |
| PWM/定时器输出（电机驱动/舵机 PWM 引脚） | D4（PD4） | 焦点 D2（PD2/INT0） | 按本篇 Pin Definitions 查验复用/电平；D6（PD6/OC0A/PWM）（Arduino Nano V3） |
| 复用通信（电机驱动/舵机 PWM 引脚） | D5（PD5/OC0B/PWM） | 焦点 D2（PD2/INT0） | 按本篇 Pin Definitions 复核复用/电平；WDT_vect（Arduino Nano V3） |
| 电源/复位（电机驱动/舵机 PWM 引脚） | D6（PD6/OC0A/PWM） | 焦点 D2（PD2/INT0） | 按本篇 Pin Definitions 查验复用/电平；D8（PB0/ICP1）（Arduino Nano V3） |
| 模拟/调试或扩展（电机驱动/舵机 PWM 引脚） | D7（PD7） | 焦点 D2（PD2/INT0） | 按本表 Pin Definitions 复核复用/电平；INT1_vect（Arduino Nano V3） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · Arduino Nano V3 · 
 * 主题: 电机驱动/舵机 PWM 引脚 | 焦点: D2（PD2/INT0） */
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

处理 ATmega328P（Arduino Nano V3）的「电机驱动/舵机 PWM 引脚」时，把 D2（PD2/INT0） 作为入口、D4（PD4） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D2（PD2/INT0） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「电机驱动/舵机 PWM 引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「电机驱动/舵机 PWM 引脚」在 D2（PD2/INT0） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `EIMSK` 的读回值。
- 任务 B：以 D4（PD4） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 电机驱动/舵机 PWM 引脚 | 焦点: D2（PD2/INT0）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 D2（PD2/INT0） 与 D4（PD4） 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-pinout-001.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：看门狗与低功耗定时引脚（Arduino Uno R3](./r02-atmega328p-pinout-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——引脚](./r02-atmega328p-porting-001.md)
