---
title: "ATmega328P 引脚映射速查表：板载 LED 与按键引脚（ATmega328P-AU（TQFP-32））"
description: "ATmega328P 引脚映射速查表：板载 LED 与按键引脚；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：板载 LED 与按键引脚（ATmega328P-AU（TQFP-32））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：ATmega328P 适用 ATmega328P-AU（TQFP-32）；8-bit AVR（Harvard，32 个通用寄存器）；PB0–PB7（PORTB，8 位）、PC0–PC6（PORTC，7 位，PC6 为 RESET）、PD0–PD7（PORTD，8 位）；共 23 个可编程 GPIO（含 PC6 作 RESET 时少 1 个）。本篇聚焦「板载 LED 与按键引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：PCMSK0/PCMSK1/PCMSK2、EICRA 决定引脚方向与复用；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用。本篇焦点资源为 D11（PB3/OC2A/MOSI/PWM），需与 D13（PB5/SCK/板载 LED） 一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：全局中断 sei/SREG.I；定时器资源：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)。常用向量/通道参考 PCINT2_vect、TIMER0_OVF_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；重点引脚（含复位/启动相关）A0–A3（PC0–PC3/ADC0–ADC3）、A4/A5（PC4/PC5，I2C SDA/SCL）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设定前比对 D11（PB3/OC2A/MOSI/PWM） 的输入阈值/输出电流/上下拉设定；AVR 用 DDRx 置 1 为输出；PORTx 在输出模式决定电平、在输入模式决定内部上拉；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；RESET（PC6，10k 上拉） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：D11（PB3/OC2A/MOSI/PWM） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 D13（PB5/SCK/板载 LED） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：按键（D2/PD2 + INT0 下降沿）、旋转编码器 EC11（D2/D3 + INT0/PCINT）、PWM 调光 LED（D9/PB1，Timer1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；低功耗唤醒引脚需来自 WDTCSR（WDP/WDIE/WDE/WDCE） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Pro Mini 3.3V/5V、Arduino Uno R3）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；参照 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | D12（PB4/MISO） | 焦点 D11（PB3/OC2A/MOSI/PWM） | 按本篇 Pin Definitions 查验复用/电平；PCINT2_vect（ATmega328P-AU（TQFP-32）） |
| PWM/定时器输出（板载 LED 与按键引脚） | D13（PB5/SCK/板载 LED） | 焦点 D11（PB3/OC2A/MOSI/PWM） | 按本篇 Pin Definitions 复核复用/电平；A4/A5（PC4/PC5，I2C SDA/SCL）（ATmega328P-AU（TQFP-32）） |
| 复用通信（板载 LED 与按键引脚） | A0–A3（PC0–PC3/ADC0–ADC3） | 焦点 D11（PB3/OC2A/MOSI/PWM） | 按本表 Pin Definitions 比对复用/电平；TIMER0_COMPA_vect（ATmega328P-AU（TQFP-32）） |
| 电源/复位（板载 LED 与按键引脚） | A4/A5（PC4/PC5，I2C SDA/SCL） | 焦点 D11（PB3/OC2A/MOSI/PWM） | 按本篇 Pin Definitions 比对复用/电平；XTAL1/XTAL2（PB6/PB7，16 MHz 晶振）（ATmega328P-AU（TQFP-32）） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | RESET（PC6，10k 上拉） | 焦点 D11（PB3/OC2A/MOSI/PWM） | 按本篇 Pin Definitions 比对复用/电平；TIMER1_COMPA_vect（ATmega328P-AU（TQFP-32）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · ATmega328P-AU（TQFP-32） · 
 * 主题: 板载 LED 与按键引脚 | 焦点: D11（PB3/OC2A/MOSI/PWM） */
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

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「板载 LED 与按键引脚」时，把 D11（PB3/OC2A/MOSI/PWM） 作为入口、D13（PB5/SCK/板载 LED） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D11（PB3/OC2A/MOSI/PWM） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「板载 LED 与按键引脚」在 D11（PB3/OC2A/MOSI/PWM） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `PCICR（PCINT 使能）` 的读回值。
- 任务 B：以 D13（PB5/SCK/板载 LED） 作交叉排查，对照 `TCNT0` 与 `TIMER2_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 板载 LED 与按键引脚 | 焦点: D11（PB3/OC2A/MOSI/PWM）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 D11（PB3/OC2A/MOSI/PWM）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-pinout-010.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：I2C/SPI/UART 复用引脚（ATmega328P](./r02-atmega328p-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：电源、地与去耦引脚（Pro Mini 3.3V/5V](./r02-atmega328p-pinout-010.md)
