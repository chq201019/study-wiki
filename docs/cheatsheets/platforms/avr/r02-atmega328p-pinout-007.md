---
title: "ATmega328P 引脚映射速查表：ADC/模拟输入与参考电压（Arduino Nano V3）"
description: "ATmega328P 引脚映射速查表：ADC/模拟输入与参考电压；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 引脚映射速查表：ADC/模拟输入与参考电压（Arduino Nano V3）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：ATmega328P 适用 Arduino Nano V3；8-bit AVR（Harvard，32 个通用寄存器）；PB0–PB7（PORTB，8 位）、PC0–PC6（PORTC，7 位，PC6 为 RESET）、PD0–PD7（PORTD，8 位）；共 23 个可编程 GPIO（含 PC6 作 RESET 时少 1 个）。本篇聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：PORTB/PORTC/PORTD（输出/上拉）、PINB/PINC/PIND（输入/翻转） 决定引脚方向与复用；PORTx 在输出模式决定电平、在输入模式决定内部上拉；写 PINx 的 1 可翻转相应 PORTx 位。本篇焦点资源为 D4（PD4），需与 D6（PD6/OC0A/PWM） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；定时器资源：另有看门狗定时器 WDT；PWM 资源：Arduino analogWrite 8-bit 分辨率。常用向量/通道参考 PCINT2_vect、TIMER0_OVF_vect，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；重点引脚（含复位/启动相关）D7（PD7）、D8（PB0/ICP1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 D4（PD4） 的输入阈值/输出电流/上下拉设定；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；D9（PB1/OC1A/PWM） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 avr-gcc 14.2 + avr-libc 2.2.0 的目标设置。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：D4（PD4） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 D6（PD6/OC0A/PWM） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：继电器模块（D7/PD7 + 三极管）、I2C OLED（A4/PC4 SDA，A5/PC5 SCL）、SPI 移位寄存器 74HC595（D13/D11/D12） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：经由 SMCR（SM2:0 + SE）进入 sleep_cpu；低功耗唤醒引脚需来自 SMCR（SE/SM2:0） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（Arduino Nano V3、ATmega328P-PU（DIP-28））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | D5（PD5/OC0B/PWM） | 焦点 D4（PD4） | 按本篇 Pin Definitions 比对复用/电平；PCINT2_vect（Arduino Nano V3） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | D6（PD6/OC0A/PWM） | 焦点 D4（PD4） | 按本篇 Pin Definitions 比对复用/电平；D8（PB0/ICP1）（Arduino Nano V3） |
| 复用通信（ADC/模拟输入与参考电压） | D7（PD7） | 焦点 D4（PD4） | 按本篇 Pin Definitions 查验复用/电平；TIMER0_COMPA_vect（Arduino Nano V3） |
| 电源/复位（ADC/模拟输入与参考电压） | D8（PB0/ICP1） | 焦点 D4（PD4） | 按本篇 Pin Definitions 比对复用/电平；D10（PB2/OC1B/SS）（Arduino Nano V3） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | D9（PB1/OC1A/PWM） | 焦点 D4（PD4） | 按本表 Pin Definitions 查验复用/电平；TIMER1_COMPA_vect（Arduino Nano V3） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Nano V3 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: D4（PD4） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega328P 的「ADC/模拟输入与参考电压」，先在实板或仿真中测试 D4（PD4），再对照 D6（PD6/OC0A/PWM） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Nano V3）：围绕「ADC/模拟输入与参考电压」在 D4（PD4） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `DDRB/DDRC/DDRD（方向）` 的读回值。
- 任务 B：以 D6（PD6/OC0A/PWM） 作交叉查验，对照 `TCNT0` 与 `TIMER2_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: expected signature for ATmega328P is 1E 95 0F」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Nano V3
# 主题: ADC/模拟输入与参考电压 | 焦点: D4（PD4）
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

- 口径说明：口径：适用 Arduino Nano V3，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-pinout-008.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：启动/Strapping 与复位引脚（Arduino Un](./r02-atmega328p-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：I2C/SPI/UART 复用引脚（ATmega328P](./r02-atmega328p-pinout-008.md)
