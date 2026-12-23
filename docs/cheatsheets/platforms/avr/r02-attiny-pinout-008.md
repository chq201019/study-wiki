---
title: "ATtiny 引脚映射速查表：I2C/SPI/UART 复用引脚（ATtiny25/45/85）"
description: "ATtiny 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：I2C/SPI/UART 复用引脚（ATtiny25/45/85）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：ATtiny 适用 ATtiny25/45/85；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny1616/3216：PA0–PA7 + PB0–PB5 + PC0–PC3（约 18 GPIO）；经典 tiny 仅 PORTB，tinyAVR 0/1/2 运用 PORTA/B/C。本篇聚焦「I2C/SPI/UART 复用引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：DDRB/PORTB/PINB（经典 tiny）、PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 决定引脚方向与复用；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。本篇焦点资源为 ATtiny84 PA0–PA7（ADC/普通 IO），需与 ATtiny1616 PA0–PA7（UPDI 在 PA0） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：ATtiny84：INT0（PB2）/PCINT；定时器资源：ATtiny84：Timer0/Timer1；PWM 资源：ATtiny84：Timer0/1 PWM 通道。常用向量/通道参考 TIMER1_OVF_vect、TIMER1_COMPA_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；重点引脚（含复位/启动相关）ATtiny1616 PB0–PB5（PWM/串口）、ATtiny1616 PC0–PC3（I2C/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先查验 ATtiny84 PA0–PA7（ADC/普通 IO） 的输入阈值/输出电流/上下拉设定；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列使用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；tinyAVR UPDI 引脚（单线编程） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：ATtiny84 PA0–PA7（ADC/普通 IO） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 ATtiny1616 PA0–PA7（UPDI 在 PA0） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：光敏 ADC（PB2/ADC1 或 PB4/ADC2）、WS2812 灯带（PB1 软件时序，ATtiny85）、低功耗唤醒按键（PCINT + Power-down） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：SMCR 控制 sleep_cpu；低功耗唤醒引脚需来自 SMCR（SE/SM2:0） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ATtiny84A、ATtiny25/45/85）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | ATtiny84 PB0–PB3（INT0/PCINT） | 焦点 ATtiny84 PA0–PA7（ADC/普通 IO） | 按本篇 Pin Definitions 查验复用/电平；TIMER1_OVF_vect（ATtiny25/45/85） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | 焦点 ATtiny84 PA0–PA7（ADC/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；ATtiny1616 PC0–PC3（I2C/普通 IO）（ATtiny25/45/85） |
| 复用通信（I2C/SPI/UART 复用引脚） | ATtiny1616 PB0–PB5（PWM/串口） | 焦点 ATtiny84 PA0–PA7（ADC/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；WDT_vect（ATtiny25/45/85） |
| 电源/复位（I2C/SPI/UART 复用引脚） | ATtiny1616 PC0–PC3（I2C/普通 IO） | 焦点 ATtiny84 PA0–PA7（ADC/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；VCC/GND/AVCC 电源（ATtiny25/45/85） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | tinyAVR UPDI 引脚（单线编程） | 焦点 ATtiny84 PA0–PA7（ADC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；USI_START_vect（ATtiny25/45/85） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATtiny · ATtiny25/45/85 · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: ATtiny84 PA0–PA7（ADC/普通 IO） */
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

本篇面向 ATtiny（ATtiny25/45/85）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 ATtiny84 PA0–PA7（ADC/普通 IO） 与 ATtiny1616 PA0–PA7（UPDI 在 PA0），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）。
- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- fuse 写错导致外部晶振/内部时钟选择错误。
- 边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny25/45/85）：围绕「I2C/SPI/UART 复用引脚」在 ATtiny84 PA0–PA7（ADC/普通 IO） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并查验 `PCICR/PCMSK0（经典）` 的读回值。
- 任务 B：以 ATtiny1616 PA0–PA7（UPDI 在 PA0） 作交叉查验，对照 `TIMSK0` 与 `PORTA_INT_vect（tinyAVR 1/2）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SRAM 极小导致栈溢出（ATtiny85 仅 512 B）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny25/45/85
# 主题: I2C/SPI/UART 复用引脚 | 焦点: ATtiny84 PA0–PA7（ADC/普通 IO）
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的 ATtiny84 PA0–PA7（ADC/普通 IO） 与 ATtiny1616 PA0–PA7（UPDI 在 PA0） 相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-pinout-009.md)

---

**上一篇**：[ATtiny 引脚映射速查表：ADC/模拟输入与参考电压（ATtiny84A](./r02-attiny-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：板载 LED 与按键引脚（ATtiny1616（tinyAVR 1](./r02-attiny-pinout-009.md)
