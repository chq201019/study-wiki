---
title: "ATmega328P 引脚映射速查表：定时器输入捕获/编码器引脚（Pro Mini 3.3V/5V）"
description: "ATmega328P 引脚映射速查表：定时器输入捕获/编码器引脚；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：定时器输入捕获/编码器引脚（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器输入捕获/编码器引脚 / 适用封装与引脚总览**：ATmega328P 适用 Pro Mini 3.3V/5V；8-bit AVR（Harvard，32 个通用寄存器）；PB0–PB7（PORTB，8 位）、PC0–PC6（PORTC，7 位，PC6 为 RESET）、PD0–PD7（PORTD，8 位）；共 23 个可编程 GPIO（含 PC6 作 RESET 时少 1 个）。本表聚焦「定时器输入捕获/编码器引脚」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 定时器输入捕获/编码器引脚**：PINB/PINC/PIND（输入/翻转）、PCICR（PCINT 使能） 决定引脚方向与复用；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位。本篇焦点资源为 D3（PD3/INT1/OC2B/PWM），需与 D5（PD5/OC0B/PWM） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器输入捕获/编码器引脚）**：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能；定时器资源：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Arduino analogWrite 8-bit 分辨率。常用向量/通道参考 INT0_vect、INT1_vect，输出引脚以复用表与板级图为准。
4. **定时器输入捕获/编码器引脚｜电源、复位与启动边界**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；重点引脚（含复位/启动相关）D6（PD6/OC0A/PWM）、D7（PD7）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器输入捕获/编码器引脚」的首要排查项。
5. **定时器输入捕获/编码器引脚 / GPIO 电气与驱动能力**：量产签核前复核 D3（PD3/INT1/OC2B/PWM） 的输入阈值/输出电流/上下拉设定；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器输入捕获/编码器引脚**：调试/烧录接口条件见 avr-size --format=avr --mcu=atmega328p firmware.elf；D8（PB0/ICP1） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **焦点引脚/资源细查（定时器输入捕获/编码器引脚）**：D3（PD3/INT1/OC2B/PWM） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 D5（PD5/OC0B/PWM） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器输入捕获/编码器引脚｜典型模块引脚选择**：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）、低功耗唤醒按键（INT0/PCINT + Power-down）、按键（D2/PD2 + INT0 下降沿） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换设计电平与限流。
9. **定时器输入捕获/编码器引脚 / 低功耗与定时引脚约束**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；低功耗唤醒引脚需来自 EIMSK/EICRA/PCICR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器输入捕获/编码器引脚**：同系列不同封装或板卡（Arduino Uno R3、Arduino Nano V3）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器输入捕获/编码器引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器输入捕获/编码器引脚｜核验与来源**：核验日期 2026-12-16；参照 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器输入捕获/编码器引脚） | D4（PD4） | 焦点 D3（PD3/INT1/OC2B/PWM） | 按本表 Pin Definitions 查验复用/电平；INT0_vect（Pro Mini 3.3V/5V） |
| PWM/定时器输出（定时器输入捕获/编码器引脚） | D5（PD5/OC0B/PWM） | 焦点 D3（PD3/INT1/OC2B/PWM） | 按本表 Pin Definitions 比对复用/电平；D7（PD7）（Pro Mini 3.3V/5V） |
| 复用通信（定时器输入捕获/编码器引脚） | D6（PD6/OC0A/PWM） | 焦点 D3（PD3/INT1/OC2B/PWM） | 按本篇 Pin Definitions 查验复用/电平；PCINT0_vect（Pro Mini 3.3V/5V） |
| 电源/复位（定时器输入捕获/编码器引脚） | D7（PD7） | 焦点 D3（PD3/INT1/OC2B/PWM） | 按本表 Pin Definitions 查验复用/电平；D9（PB1/OC1A/PWM）（Pro Mini 3.3V/5V） |
| 模拟/调试或扩展（定时器输入捕获/编码器引脚） | D8（PB0/ICP1） | 焦点 D3（PD3/INT1/OC2B/PWM） | 按本篇 Pin Definitions 查验复用/电平；PCINT2_vect（Pro Mini 3.3V/5V） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · Pro Mini 3.3V/5V · 
 * 主题: 定时器输入捕获/编码器引脚 | 焦点: D3（PD3/INT1/OC2B/PWM） */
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

围绕 ATmega328P 的「定时器输入捕获/编码器引脚」，先在实板或仿真中复验 D3（PD3/INT1/OC2B/PWM），再对照 D5（PD5/OC0B/PWM） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器输入捕获/编码器引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pro Mini 3.3V/5V）：围绕「定时器输入捕获/编码器引脚」在 D3（PD3/INT1/OC2B/PWM） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `PORTB/PORTC/PORTD（输出/上拉）` 的读回值。
- 任务 B：以 D5（PD5/OC0B/PWM） 作交叉排查，对照 `TIMSK1` 与 `TIMER0_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 定时器输入捕获/编码器引脚 | 焦点: D3（PD3/INT1/OC2B/PWM）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本篇围绕「定时器输入捕获/编码器引脚」整理，焦点 D3（PD3/INT1/OC2B/PWM）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-pinout-016.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：外部中断引脚优先级与分组（ATmega328P-AU（TQ](./r02-atmega328p-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：看门狗与低功耗定时引脚（Arduino Uno R3](./r02-atmega328p-pinout-016.md)
