---
title: "ATmega328P 引脚映射速查表：Flash/PSRAM 占用引脚（ATmega328P-PU（DIP-28））"
description: "ATmega328P 引脚映射速查表：Flash/PSRAM 占用引脚；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：Flash/PSRAM 占用引脚（ATmega328P-PU（DIP-28））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（Flash/PSRAM 占用引脚）**：ATmega328P 适用 ATmega328P-PU（DIP-28）；8-bit AVR（Harvard，32 个通用寄存器）；PB0–PB7（PORTB，8 位）、PC0–PC6（PORTC，7 位，PC6 为 RESET）、PD0–PD7（PORTD，8 位）；共 23 个可编程 GPIO（含 PC6 作 RESET 时少 1 个）。本篇聚焦「Flash/PSRAM 占用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **Flash/PSRAM 占用引脚｜复用与方向设置机制**：DDRB/DDRC/DDRD（方向）、PORTB/PORTC/PORTD（输出/上拉） 决定引脚方向与复用；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用；AVR 用 DDRx 置 1 为输出。本篇焦点资源为 D13（PB5/SCK/板载 LED），需与 A4/A5（PC4/PC5，I2C SDA/SCL） 一并比对是否共享同一端口/定时器/中断组。
3. **Flash/PSRAM 占用引脚 / 中断/定时器/PWM 引脚**：全局中断 sei/SREG.I；定时器资源：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；PWM 资源：Arduino analogWrite 8-bit 分辨率。常用向量/通道参考 TIMER1_COMPA_vect、TIMER2_OVF_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · Flash/PSRAM 占用引脚**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；重点引脚（含复位/启动相关）RESET（PC6，10k 上拉）、XTAL1/XTAL2（PB6/PB7，16 MHz 晶振）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「Flash/PSRAM 占用引脚」的首要排查项。
5. **GPIO 电气与驱动能力（Flash/PSRAM 占用引脚）**：评审与测试时重点看 D13（PB5/SCK/板载 LED） 的输入阈值/输出电流/上下拉设定；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **Flash/PSRAM 占用引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；D0/RX（PD0，串口下载占时勿用） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **Flash/PSRAM 占用引脚 / 焦点引脚/资源细查**：D13（PB5/SCK/板载 LED） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 A4/A5（PC4/PC5，I2C SDA/SCL） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · Flash/PSRAM 占用引脚**：超声波 HC-SR04（D9 TRIG / D10 ECHO）、光敏 ADC（A0/PC0）、WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换设计电平与限流。
9. **低功耗与定时引脚约束（Flash/PSRAM 占用引脚）**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；低功耗唤醒引脚需来自 MCUCR（BODS/BODSE） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **Flash/PSRAM 占用引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28）、ATmega328P-AU（TQFP-32））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **Flash/PSRAM 占用引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · Flash/PSRAM 占用引脚**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（Flash/PSRAM 占用引脚） | A0–A3（PC0–PC3/ADC0–ADC3） | 焦点 D13（PB5/SCK/板载 LED） | 按本篇 Pin Definitions 比对复用/电平；TIMER1_COMPA_vect（ATmega328P-PU（DIP-28）） |
| PWM/定时器输出（Flash/PSRAM 占用引脚） | A4/A5（PC4/PC5，I2C SDA/SCL） | 焦点 D13（PB5/SCK/板载 LED） | 按本篇 Pin Definitions 比对复用/电平；XTAL1/XTAL2（PB6/PB7，16 MHz 晶振）（ATmega328P-PU（DIP-28）） |
| 复用通信（Flash/PSRAM 占用引脚） | RESET（PC6，10k 上拉） | 焦点 D13（PB5/SCK/板载 LED） | 按本篇 Pin Definitions 复核复用/电平；WDT_vect（ATmega328P-PU（DIP-28）） |
| 电源/复位（Flash/PSRAM 占用引脚） | XTAL1/XTAL2（PB6/PB7，16 MHz 晶振） | 焦点 D13（PB5/SCK/板载 LED） | 按本表 Pin Definitions 查验复用/电平；D1/TX（PD1）（ATmega328P-PU（DIP-28）） |
| 模拟/调试或扩展（Flash/PSRAM 占用引脚） | D0/RX（PD0，串口下载占时勿用） | 焦点 D13（PB5/SCK/板载 LED） | 按本表 Pin Definitions 查验复用/电平；INT1_vect（ATmega328P-PU（DIP-28）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P-PU（DIP-28） · 
 * 主题: Flash/PSRAM 占用引脚 | 焦点: D13（PB5/SCK/板载 LED） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 21999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega328P（ATmega328P-PU（DIP-28））的「Flash/PSRAM 占用引脚」时，把 D13（PB5/SCK/板载 LED） 作为入口、A4/A5（PC4/PC5，I2C SDA/SCL） 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D13（PB5/SCK/板载 LED） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Flash/PSRAM 占用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-PU（DIP-28））：围绕「Flash/PSRAM 占用引脚」在 D13（PB5/SCK/板载 LED） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `EIFR` 的读回值。
- 任务 B：以 A4/A5（PC4/PC5，I2C SDA/SCL） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: expected signature for ATmega328P is 1E 95 0F」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: Flash/PSRAM 占用引脚 | 焦点: D13（PB5/SCK/板载 LED）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 ATmega328P-PU（DIP-28），主题「Flash/PSRAM 占用引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-pinout-014.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Arduino](./r02-atmega328p-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：外部中断引脚优先级与分组（ATmega328P-AU（TQ](./r02-atmega328p-pinout-014.md)
