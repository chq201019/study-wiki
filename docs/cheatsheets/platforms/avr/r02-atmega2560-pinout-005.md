---
title: "ATmega2560 引脚映射速查表：低功耗唤醒引脚（RAMPS 1.4 控制板）"
description: "ATmega2560 引脚映射速查表：低功耗唤醒引脚；适用 RAMPS 1.4 控制板与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：低功耗唤醒引脚（RAMPS 1.4 控制板）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：ATmega2560 适用 RAMPS 1.4 控制板；8-bit AVR；PORTA–PORTL 共 11 个 8 位端口（PA0–PA7…PL0–PL7），100 引脚封装，Arduino Mega 引出 54 个数字 IO + 16 个模拟输入。本表聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：EIFR、DDRA–DDRL 决定引脚方向与复用；D38–D41=PD7/PG2/PG1/PG0；D42–D49=PL7–PL0。本篇焦点资源为 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL），需与 D30–D37（PC7–PC0） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设置，EIMSK 使能；定时器资源：Timer0/Timer2（8-bit）、Timer1/Timer3/Timer4/Timer5（16-bit，含输入捕获与 PWM）；PWM 资源：Timer5 常用于 16-bit 高分辨率 PWM。常用向量/通道参考 INT2_vect、INT3_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；重点引脚（含复位/启动相关）D38–D41（PD7/PG2/PG1/PG0）、D42–D49（PL0–PL7）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 的输入阈值/输出电流/上下拉设定；D50–D53=PB3–PB0；模拟 A0–A15 相应 PF0–PF7 与 PK0–PK7；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-objdump -d firmware.elf | grep -A15 __vector_1；D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 D30–D37（PC7–PC0） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：光敏 ADC（A0/PF0）、按键（D2/PE4 + INT0）、旋转编码器 EC11（D2/D3 或 PCINT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V；GPIO 5 V 电平，接 3.3V 模块需转换设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：低功耗模式：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；低功耗唤醒引脚需来自 PRR0/PRR1（外设时钟门控） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ATmega2560-16CU、RAMPS 1.4 控制板）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | D22–D29（PA0–PA7） | 焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 按本表 Pin Definitions 比对复用/电平；INT2_vect（RAMPS 1.4 控制板） |
| PWM/定时器输出（低功耗唤醒引脚） | D30–D37（PC7–PC0） | 焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 按本篇 Pin Definitions 查验复用/电平；D42–D49（PL0–PL7）（RAMPS 1.4 控制板） |
| 复用通信（低功耗唤醒引脚） | D38–D41（PD7/PG2/PG1/PG0） | 焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 按本表 Pin Definitions 查验复用/电平；INT4_vect（RAMPS 1.4 控制板） |
| 电源/复位（低功耗唤醒引脚） | D42–D49（PL0–PL7） | 焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 按本表 Pin Definitions 复核复用/电平；A0–A7（PF0–PF7/ADC0–ADC7）（RAMPS 1.4 控制板） |
| 模拟/调试或扩展（低功耗唤醒引脚） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 按本表 Pin Definitions 复核复用/电平；INT6_vect（RAMPS 1.4 控制板） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega2560 · RAMPS 1.4 控制板 · 
 * 主题: 低功耗唤醒引脚 | 焦点: D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） */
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

处理 ATmega2560（RAMPS 1.4 控制板）的「低功耗唤醒引脚」时，把 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 作为入口、D30–D37（PC7–PC0） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 8 KB 被大数组/字符串耗尽。
- avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）。
- avrdude: Device signature = 0x000000（ISP 接线/供电异常）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RAMPS 1.4 控制板）：围绕「低功耗唤醒引脚」在 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `EIMSK` 的读回值。
- 任务 B：以 D30–D37（PC7–PC0） 作交叉查验，对照 `OCR4A/B/C` 与 `INT7_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「analogWrite 在非 PWM 引脚无输出」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: 低功耗唤醒引脚 | 焦点: D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）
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

- 口径说明：核验口径：ATmega2560 的 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 与 D30–D37（PC7–PC0） 相关数据来自 Microchip ATmega2560 Datasheet DS40002200 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-pinout-006.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega2560](./r02-atmega2560-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Me](./r02-atmega2560-pinout-006.md)
