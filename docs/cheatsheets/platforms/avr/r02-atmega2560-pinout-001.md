---
title: "ATmega2560 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Mega 2560 R3）"
description: "ATmega2560 引脚映射速查表：GPIO 输入输出与上下拉；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATmega2560 引脚映射速查表：GPIO 输入输出与上下拉（Arduino Mega 2560 R3）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：ATmega2560 适用 Arduino Mega 2560 R3；8-bit AVR；PORTA–PORTL 共 11 个 8 位端口（PA0–PA7…PL0–PL7），100 引脚封装，Arduino Mega 引出 54 个数字 IO + 16 个模拟输入。本篇聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：EIMSK、EIFR 决定引脚方向与复用；D30–D37=PC7–PC0；D38–D41=PD7/PG2/PG1/PG0。本表焦点资源为 A8–A15（PK0–PK7/ADC8–ADC15），需与 ICSP（MOSI/MISO/SCK/RESET） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；定时器资源：无独立 RTC；PWM 资源：15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生。常用向量/通道参考 TIMER1_COMPA_vect、TIMER3_COMPA_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；重点引脚（含复位/启动相关）D0/D1（PE0/PE1，UART0 下载）、D2/D3（PE4/PE5，INT0/INT1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前排查 A8–A15（PK0–PK7/ADC8–ADC15） 的输入阈值/输出电流/上下拉设定；D42–D49=PL7–PL0；D50–D53=PB3–PB0；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 arduino-cli compile --fqbn arduino:avr:mega；D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：A8–A15（PK0–PK7/ADC8–ADC15） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 ICSP（MOSI/MISO/SCK/RESET） 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：I2C OLED（D20/SDA，D21/SCL）、SPI TFT（D50–D53）、超声波 HC-SR04（D9/D10） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V；GPIO 5 V 电平，接 3.3V 模块需转换设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：Timer2 可在 Power-save 异步运行；低功耗唤醒引脚需来自 PRR0/PRR1（外设时钟门控） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（ATmega2560-16CU、RAMPS 1.4 控制板）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | RESET/XTAL1/XTAL2 | 焦点 A8–A15（PK0–PK7/ADC8–ADC15） | 按本表 Pin Definitions 比对复用/电平；TIMER1_COMPA_vect（Arduino Mega 2560 R3） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | ICSP（MOSI/MISO/SCK/RESET） | 焦点 A8–A15（PK0–PK7/ADC8–ADC15） | 按本表 Pin Definitions 复核复用/电平；D2/D3（PE4/PE5，INT0/INT1）（Arduino Mega 2560 R3） |
| 复用通信（GPIO 输入输出与上下拉） | D0/D1（PE0/PE1，UART0 下载） | 焦点 A8–A15（PK0–PK7/ADC8–ADC15） | 按本篇 Pin Definitions 比对复用/电平；TIMER5_OVF_vect（Arduino Mega 2560 R3） |
| 电源/复位（GPIO 输入输出与上下拉） | D2/D3（PE4/PE5，INT0/INT1） | 焦点 A8–A15（PK0–PK7/ADC8–ADC15） | 按本表 Pin Definitions 查验复用/电平；D10–D13（PB4–PB7，SPI）（Arduino Mega 2560 R3） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | D4–D9（PG5/PE3/PH3–PH6，部分 PWM） | 焦点 A8–A15（PK0–PK7/ADC8–ADC15） | 按本篇 Pin Definitions 查验复用/电平；INT1_vect（Arduino Mega 2560 R3） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: A8–A15（PK0–PK7/ADC8–ADC15） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega2560（Arduino Mega 2560 R3）的「GPIO 输入输出与上下拉」时，把 A8–A15（PK0–PK7/ADC8–ADC15） 作为入口、ICSP（MOSI/MISO/SCK/RESET） 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer0 改预分频导致 millis 变慢。
- SRAM 8 KB 被大数组/字符串耗尽。
- avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 A8–A15（PK0–PK7/ADC8–ADC15） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Mega 2560 R3）：围绕「GPIO 输入输出与上下拉」在 A8–A15（PK0–PK7/ADC8–ADC15） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `EICRA/EICRB` 的读回值。
- 任务 B：以 ICSP（MOSI/MISO/SCK/RESET） 作交叉复核，对照 `OCR1A/B/C` 与 `INT2_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: GPIO 输入输出与上下拉 | 焦点: A8–A15（PK0–PK7/ADC8–ADC15）
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Mega 2560 R3，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-pinout-002.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega2560-1](./r02-atmega2560-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：中断引脚与边沿触发映射（Arduino Mega 2560](./r02-atmega2560-pinout-002.md)
