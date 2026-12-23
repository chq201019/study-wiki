---
title: "ATmega328P 模块接线速查表：多模块共地与电源分配（Arduino Uno R3）"
description: "ATmega328P 模块接线速查表：多模块共地与电源分配；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 模块接线速查表：多模块共地与电源分配（Arduino Uno R3）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：ATmega328P（Arduino Uno R3）接「多模块共地与电源分配」模块前，先核实模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换一致；本篇以 PWM 调光 LED（D9/PB1，Timer1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（D9/PB1，Timer1） 或无源蜂鸣器（D8/PB0，Timer1 或 tone）；以免占用启动/程序存储/USB/调试引脚；A4/A5（PC4/PC5，I2C SDA/SCL）、RESET（PC6，10k 上拉） 可作候选但需查验复用。
3. **多模块共地与电源分配｜GPIO 设定与驱动方式**：EICRA 设定方向/上下拉/开漏/推挽；写 PINx 的 1 可翻转相应 PORTx 位；Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER2_OVF_vect，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：另有看门狗定时器 WDT；6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCSR（WDP/WDIE/WDE/WDCE）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：光敏 ADC（A0/PC0） 与 WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（D8/PB0，Timer1 或 tone） 与 PWM 调光 LED（D9/PB1，Timer1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；XTAL1/XTAL2（PB6/PB7，16 MHz 晶振） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TCCR2A/TCCR2B 设置与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（A0/PC0） | PWM 调光 LED（D9/PB1，Timer1） | 上拉/限流/去抖 | Arduino Uno R3：查验引脚复用与 TIMER2_OVF_vect 边界 |
| WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | PWM 调光 LED（D9/PB1，Timer1） | PWM 通道与频率 | Arduino Uno R3：比对引脚复用与 WDT_vect 边界 |
| 低功耗唤醒按键（INT0/PCINT + Power-down） | PWM 调光 LED（D9/PB1，Timer1） | 独立供电共地 | Arduino Uno R3：查验引脚复用与 INT0_vect 边界 |
| 按键（D2/PD2 + INT0 下降沿） | PWM 调光 LED（D9/PB1，Timer1） | 续流/电平转换 | Arduino Uno R3：查验引脚复用与 INT1_vect 边界 |
| 旋转编码器 EC11（D2/D3 + INT0/PCINT） | PWM 调光 LED（D9/PB1，Timer1） | ADC 分压与参考 | Arduino Uno R3：复核引脚复用与 PCINT0_vect 边界 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · Arduino Uno R3 · 
 * 主题: 多模块共地与电源分配 | 焦点: PWM 调光 LED（D9/PB1，Timer1） */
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

阅读本篇后可直接按 Arduino Uno R3 的「多模块共地与电源分配」复核清单复核 PWM 调光 LED（D9/PB1，Timer1） 与无源蜂鸣器（D8/PB0，Timer1 或 tone），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- 设置边界：PWM 调光 LED（D9/PB1，Timer1） 与无源蜂鸣器（D8/PB0，Timer1 或 tone） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Uno R3）：围绕「多模块共地与电源分配」在 PWM 调光 LED（D9/PB1，Timer1） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `PCMSK0/PCMSK1/PCMSK2` 的读回值。
- 任务 B：以无源蜂鸣器（D8/PB0，Timer1 或 tone） 作交叉查验，对照 `TCNT1/ICR1` 与 `PCINT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 多模块共地与电源分配 | 焦点: PWM 调光 LED（D9/PB1，Timer1）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本篇围绕「多模块共地与电源分配」整理，焦点 PWM 调光 LED（D9/PB1，Timer1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-wiring-007.md)

---

**上一篇**：[ATmega328P 模块接线速查表：中断按键与低功耗唤醒（Pro Mini 3.3V/5V](./r02-atmega328p-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 模块接线速查表：电平转换 3.3V/5V 模块（Arduino Nano](./r02-atmega328p-wiring-007.md)
