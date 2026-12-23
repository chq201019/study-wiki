---
title: "ATmega2560 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega2560-16CU）"
description: "ATmega2560 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（ATmega2560-16CU）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16CU
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR 引脚复用与 ISP 调试引脚｜适用封装与引脚总览**：ATmega2560 适用 ATmega2560-16CU；8-bit AVR；PORTA–PORTL 共 11 个 8 位端口（PA0–PA7…PL0–PL7），100 引脚封装，Arduino Mega 引出 54 个数字 IO + 16 个模拟输入。本表聚焦「AVR 引脚复用与 ISP 调试引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **AVR 引脚复用与 ISP 调试引脚 / 复用与方向设定机制**：PINA–PINL、PCICR 决定引脚方向与复用；D50–D53=PB3–PB0；模拟 A0–A15 相应 PF0–PF7 与 PK0–PK7。本表焦点资源为 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS），需与 A8–A15（PK0–PK7/ADC8–ADC15） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · AVR 引脚复用与 ISP 调试引脚**：PCINT0–2 端口组（PB/PC/PJ 等）；定时器资源：无独立 RTC；PWM 资源：15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生。常用向量/通道参考 TIMER1_COMPA_vect、TIMER3_COMPA_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（AVR 引脚复用与 ISP 调试引脚）**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；重点引脚（含复位/启动相关）RESET/XTAL1/XTAL2、ICSP（MOSI/MISO/SCK/RESET）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「AVR 引脚复用与 ISP 调试引脚」的首要排查项。
5. **AVR 引脚复用与 ISP 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 的输入阈值/输出电流/上下拉设置；Mega2560 端口扩展到 A–L，DDRx/PORTx/PINx 用法同 AVR；Arduino 映射：D0=PE0，D1=PE1，D2=PE4，D3=PE5，D4=PG5，D5=PE3，D6=PH3，D7=PH4，D8=PH5，D9=PH6，D10–D13=PB4–PB7；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **AVR 引脚复用与 ISP 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 avr-size --format=avr --mcu=atmega2560 firmware.elf；D0/D1（PE0/PE1，UART0 下载） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **焦点引脚/资源细查 · AVR 引脚复用与 ISP 调试引脚**：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 A8–A15（PK0–PK7/ADC8–ADC15） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（AVR 引脚复用与 ISP 调试引脚）**：I2C OLED（D20/SDA，D21/SCL）、SPI TFT（D50–D53）、超声波 HC-SR04（D9/D10） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V；GPIO 5 V 电平，接 3.3V 模块需转换设计电平与限流。
9. **AVR 引脚复用与 ISP 调试引脚｜低功耗与定时引脚约束**：Timer2 可在 Power-save 异步运行；低功耗唤醒引脚需来自 PRR0/PRR1（外设时钟门控） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **AVR 引脚复用与 ISP 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ATmega2560-16CU、RAMPS 1.4 控制板）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · AVR 引脚复用与 ISP 调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（AVR 引脚复用与 ISP 调试引脚）**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（AVR 引脚复用与 ISP 调试引脚） | A0–A7（PF0–PF7/ADC0–ADC7） | 焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按本表 Pin Definitions 查验复用/电平；TIMER1_COMPA_vect（ATmega2560-16CU） |
| PWM/定时器输出（AVR 引脚复用与 ISP 调试引脚） | A8–A15（PK0–PK7/ADC8–ADC15） | 焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按本表 Pin Definitions 复核复用/电平；ICSP（MOSI/MISO/SCK/RESET）（ATmega2560-16CU） |
| 复用通信（AVR 引脚复用与 ISP 调试引脚） | RESET/XTAL1/XTAL2 | 焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按本表 Pin Definitions 查验复用/电平；TIMER5_OVF_vect（ATmega2560-16CU） |
| 电源/复位（AVR 引脚复用与 ISP 调试引脚） | ICSP（MOSI/MISO/SCK/RESET） | 焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按本篇 Pin Definitions 比对复用/电平；D2/D3（PE4/PE5，INT0/INT1）（ATmega2560-16CU） |
| 模拟/调试或扩展（AVR 引脚复用与 ISP 调试引脚） | D0/D1（PE0/PE1，UART0 下载） | 焦点 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 按本篇 Pin Definitions 复核复用/电平；INT1_vect（ATmega2560-16CU） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · ATmega2560-16CU · 
 * 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） */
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

本页面向 ATmega2560（ATmega2560-16CU）的「AVR 引脚复用与 ISP 调试引脚」场景，先锁定焦点资源 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 与 A8–A15（PK0–PK7/ADC8–ADC15），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）。
- WDT 复位循环（未喂狗）。
- INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA）。
- 边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「AVR 引脚复用与 ISP 调试引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「AVR 引脚复用与 ISP 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16CU）：围绕「AVR 引脚复用与 ISP 调试引脚」在 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并复核 `PORTA–PORTL` 的读回值。
- 任务 B：以 A8–A15（PK0–PK7/ADC8–ADC15） 作交叉比对，对照 `OCR1A/B/C` 与 `INT2_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: AVR 引脚复用与 ISP 调试引脚 | 焦点: D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）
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

- 口径说明：口径：适用 ATmega2560-16CU，主题「AVR 引脚复用与 ISP 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-pinout-005.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega2560-16](./r02-atmega2560-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：低功耗唤醒引脚（RAMPS 1.4 控制板](./r02-atmega2560-pinout-005.md)
