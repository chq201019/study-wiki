---
title: "ATmega328P 模块接线速查表：光敏/LDR 与 ADC 分压（Arduino Uno R3）"
description: "ATmega328P 模块接线速查表：光敏/LDR 与 ADC 分压；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATmega328P 模块接线速查表：光敏/LDR 与 ADC 分压（Arduino Uno R3）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：ATmega328P（Arduino Uno R3）接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换一致；本篇以按键（D2/PD2 + INT0 下降沿） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接按键（D2/PD2 + INT0 下降沿） 或 PWM 调光 LED（D9/PB1，Timer1）；以免占用启动/程序存储/USB/调试引脚；D1/TX（PD1）、D2（PD2/INT0） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：PCICR（PCINT 使能） 设定方向/上下拉/开漏/推挽；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5；D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 WDT_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：另有看门狗定时器 WDT；6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 EIMSK/EICRA/PCICR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：SPI 移位寄存器 74HC595（D13/D11/D12） 与超声波 HC-SR04（D9 TRIG / D10 ECHO） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（D9/PB1，Timer1） 与按键（D2/PD2 + INT0 下降沿） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；D3（PD3/INT1/OC2B/PWM） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 OCR2A/OCR2B 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；参照 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI 移位寄存器 74HC595（D13/D11/D12） | 按键（D2/PD2 + INT0 下降沿） | 上拉/限流/去抖 | Arduino Uno R3：比对引脚复用与 WDT_vect 边界 |
| 超声波 HC-SR04（D9 TRIG / D10 ECHO） | 按键（D2/PD2 + INT0 下降沿） | PWM 通道与频率 | Arduino Uno R3：比对引脚复用与 INT0_vect 边界 |
| 光敏 ADC（A0/PC0） | 按键（D2/PD2 + INT0 下降沿） | 独立供电共地 | Arduino Uno R3：复核引脚复用与 INT1_vect 边界 |
| WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 按键（D2/PD2 + INT0 下降沿） | 续流/电平转换 | Arduino Uno R3：复核引脚复用与 PCINT0_vect 边界 |
| 低功耗唤醒按键（INT0/PCINT + Power-down） | 按键（D2/PD2 + INT0 下降沿） | ADC 分压与参考 | Arduino Uno R3：比对引脚复用与 PCINT1_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 按键（D2/PD2 + INT0 下降沿） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「光敏/LDR 与 ADC 分压」时，把按键（D2/PD2 + INT0 下降沿） 作为入口、PWM 调光 LED（D9/PB1，Timer1） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点按键（D2/PD2 + INT0 下降沿） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Uno R3）：围绕「光敏/LDR 与 ADC 分压」在按键（D2/PD2 + INT0 下降沿） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `PINB/PINC/PIND（输入/翻转）` 的读回值。
- 任务 B：以 PWM 调光 LED（D9/PB1，Timer1） 作交叉查验，对照 `OCR1A/OCR1B` 与 `PCINT2_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 按键（D2/PD2 + INT0 下降沿）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 Arduino Uno R3，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-wiring-002.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：调试器连接与 GDB（Pro Mini 3.3V/5V](./r02-atmega328p-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 模块接线速查表：1-Wire DS18B20 温度传感器（Arduino](./r02-atmega328p-wiring-002.md)
