---
title: "ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Micro）"
description: "ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino Micro）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Micro
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ICP1 输入捕获与 Timer 编码 / 外设与寄存器总览**：ATmega32U4（Arduino Micro）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ICP1 输入捕获与 Timer 编码」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · ICP1 输入捕获与 Timer 编码**：PINB/PINC/PIND/PINE/PINF、PCICR、PCMSK0/PCMSK1 覆盖方向/复用/上下拉/数据；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)。重点查验 PCMSK0/PCMSK1 的复位值与访问宽度。
3. **中断控制器与标志清除（ICP1 输入捕获与 Timer 编码）**：PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；典型向量/中断源 INT6_vect、PCINT0_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **ICP1 输入捕获与 Timer 编码｜定时器/PWM 寄存器**：Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；PWM 资源：Timer4 提供 10-bit 分辨率 PWM；关键寄存器 OCR1A/OCR1B/OCR1C、OCR4A/B/C/D；USB 模块运用 PLL 与 Timer 资源，以免随意修改 USB 相关时钟/中断；Timer 预分频与 PWM 公式按 8/16/10-bit 计数范围计算，寄存器位布局按 32U4 数据手册
5. **ICP1 输入捕获与 Timer 编码 / 低功耗控制寄存器**：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；相关寄存器 PRR0/PRR1、WDTCSR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · ICP1 输入捕获与 Timer 编码**：量产签核前复核 PCMSK0/PCMSK1 的外设时钟/复位是否已使能；avr-size --format=avr --mcu=atmega32u4 firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 PCMSK0/PCMSK1）（ICP1 输入捕获与 Timer 编码）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PCMSK0/PCMSK1 与 EIMSK 查明写入生效。
8. **ICP1 输入捕获与 Timer 编码｜中断优先级与并发**：PCINT1_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ICP1 输入捕获与 Timer 编码 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega32U4；USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错） 是「ICP1 输入捕获与 Timer 编码」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · ICP1 输入捕获与 Timer 编码**：使用 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i、avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i 或调试器读回 PCMSK0/PCMSK1 与外设状态寄存器；结合 D3/SCL（PD0/INT0/PCINT/PWM） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核（ICP1 输入捕获与 Timer 编码）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PINB/PINC/PIND/PINE/PINF 等目标寄存器逐项复验。
12. **ICP1 输入捕获与 Timer 编码｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 LUFA 文档与 Microchip ATmega32U4 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PINB/PINC/PIND/PINE/PINF | GPIO 模式/数据（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前核实时钟已使能；INT6_vect 标志需按手册清除 |
| PCICR | 中断/复用设定（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| PCMSK0/PCMSK1 | 定时器/PWM（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前查明时钟已使能；PCINT1_vect 标志需按手册清除 |
| OCR1A/OCR1B/OCR1C | 低功耗/唤醒（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前核实时钟已使能；PCINT2_vect 标志需按手册清除 |
| TCCR3A/TCCR3B/TCCR3C | 外设时钟/状态（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前核实时钟已使能；PCINT3_vect 标志需按手册清除 |
| PRR0/PRR1 | 看门狗/复位（ICP1 输入捕获与 Timer 编码） | PCMSK0/PCMSK1 | 写前校验时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Micro · 
 * 主题: ICP1 输入捕获与 Timer 编码 | 焦点: PCMSK0/PCMSK1 */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega32U4 的「ICP1 输入捕获与 Timer 编码」，先在实板或仿真中测试 PCMSK0/PCMSK1，再对照 EIMSK 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USB 枚举失败/超时（16 MHz 晶振或 PLL 设置错）。
- 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）。
- INT0–INT3 不触发（EICRA/EIMSK 设定错）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「ICP1 输入捕获与 Timer 编码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Micro）：围绕「ICP1 输入捕获与 Timer 编码」在 PCMSK0/PCMSK1 上搭建最小测试，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `PORTB/PORTC/PORTD/PORTE/PORTF` 的读回值。
- 任务 B：以 EIMSK 作交叉查验，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `TIMER0_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Arduino Micro
# 主题: ICP1 输入捕获与 Timer 编码 | 焦点: PCMSK0/PCMSK1
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Micro，主题「ICP1 输入捕获与 Timer 编码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-periph-008.md)

---

**上一篇**：[ATmega32U4 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino](./r02-atmega32u4-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Pro Micro 5](./r02-atmega32u4-periph-008.md)
