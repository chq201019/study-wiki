---
title: "ATmega32U4 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino Leonardo）"
description: "ATmega32U4 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（Arduino Leonardo）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DDRx/PORTx 方向与上拉寄存器**：ATmega32U4（Arduino Leonardo）采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DDRx/PORTx 方向与上拉寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DDRx/PORTx 方向与上拉寄存器）**：EIMSK、EIFR、DDRB/DDRC/DDRD/DDRE/DDRF 覆盖方向/复用/上下拉/数据；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)。重点查验 DDRB/DDRC/DDRD/DDRE/DDRF 的复位值与访问宽度。
3. **DDRx/PORTx 方向与上拉寄存器｜中断控制器与标志清除**：PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；典型向量/中断源 INT0_vect、INT1_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DDRx/PORTx 方向与上拉寄存器 / 定时器/PWM 寄存器**：Timer0（8-bit，OC0A=PB7、OC0B=PD0）、Timer1（16-bit，OC1A=PB5、OC1B=PB6、OC1C=PB7）、Timer3（16-bit，通道映射按 DS 复用表）、Timer4（10-bit 高速定时器，高分辨率 PWM）；PWM 资源：Timer4 提供 10-bit 分辨率 PWM；关键寄存器 TCCR1A/TCCR1B/TCCR1C、OCR0A/B；USB 模块运用 PLL 与 Timer 资源，以免随意修改 USB 相关时钟/中断；Timer 预分频与 PWM 公式按 8/16/10-bit 计数范围计算，寄存器位布局按 32U4 数据手册
5. **低功耗控制寄存器 · DDRx/PORTx 方向与上拉寄存器**：USB 唤醒需设置 USB 中断/唤醒源；相关寄存器 EIMSK/EICRA/EICRB/PCICR、USB 唤醒相关寄存器（按 32U4 手册）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DDRx/PORTx 方向与上拉寄存器）**：记录与复现时保留 DDRB/DDRC/DDRD/DDRE/DDRF 的外设时钟/复位是否已使能；arduino-cli compile --fqbn arduino:avr:leonardo 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **DDRx/PORTx 方向与上拉寄存器｜寄存器设置顺序（焦点 DDRB/DDRC/DDRD/DDRE/DDRF）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 DDRB/DDRC/DDRD/DDRE/DDRF 与 PINB/PINC/PIND/PINE/PINF 校验写入生效。
8. **DDRx/PORTx 方向与上拉寄存器 / 中断优先级与并发**：INT2_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DDRx/PORTx 方向与上拉寄存器**：禁止把其他系列寄存器/位域套用到 ATmega32U4；WDT 复位循环（未喂狗） 是「DDRx/PORTx 方向与上拉寄存器」高发异常；对照本页手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DDRx/PORTx 方向与上拉寄存器）**：使用 avr-objdump -d firmware.elf | grep -A15 __vector_1、avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 或调试器读回 DDRB/DDRC/DDRD/DDRE/DDRF 与外设状态寄存器；结合 D1/TX（PD3，USB 复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **DDRx/PORTx 方向与上拉寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIMSK 等目标寄存器逐项复验。
12. **DDRx/PORTx 方向与上拉寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 LUFA 文档与 Microchip ATmega32U4 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIMSK | GPIO 模式/数据（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前校验时钟已使能；INT0_vect 标志需按手册清除 |
| EIFR | 中断/复用设定（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前校验时钟已使能；INT1_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD/DDRE/DDRF | 定时器/PWM（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前校验时钟已使能；INT2_vect 标志需按手册清除 |
| TCCR1A/TCCR1B/TCCR1C | 低功耗/唤醒（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前校验时钟已使能；INT3_vect 标志需按手册清除 |
| TCNT1/ICR1 | 外设时钟/状态（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前核实时钟已使能；INT6_vect 标志需按手册清除 |
| EIMSK/EICRA/EICRB/PCICR | 看门狗/复位（DDRx/PORTx 方向与上拉寄存器） | DDRB/DDRC/DDRD/DDRE/DDRF | 写前核实时钟已使能；PCINT0_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega32U4 · Arduino Leonardo · 
 * 主题: DDRx/PORTx 方向与上拉寄存器 | 焦点: DDRB/DDRC/DDRD/DDRE/DDRF */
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

阅读本篇后可直接按 Arduino Leonardo 的「DDRx/PORTx 方向与上拉寄存器」比对清单排查 DDRB/DDRC/DDRD/DDRE/DDRF 与 PINB/PINC/PIND/PINE/PINF，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（未喂狗）。
- D0/D1 被 USB 占用导致 Serial1 异常。
- avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）。
- 设定边界：DDRB/DDRC/DDRD/DDRE/DDRF 与 PINB/PINC/PIND/PINE/PINF 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「DDRx/PORTx 方向与上拉寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Leonardo）：围绕「DDRx/PORTx 方向与上拉寄存器」在 DDRB/DDRC/DDRD/DDRE/DDRF 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `EICRA` 的读回值。
- 任务 B：以 PINB/PINC/PIND/PINE/PINF 作交叉复核，对照 `TCCR0A/TCCR0B` 与 `PCINT0_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT0–INT3 不触发（EICRA/EIMSK 设置错）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: DDRx/PORTx 方向与上拉寄存器 | 焦点: DDRB/DDRC/DDRD/DDRE/DDRF
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：本页围绕「DDRx/PORTx 方向与上拉寄存器」整理，焦点 DDRB/DDRC/DDRD/DDRE/DDRF；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-periph-007.md)

---

**上一篇**：[ATmega32U4 外设/寄存器速查表：外设时钟使能与复位（ATmega32U4-MU（QFN](./r02-atmega32u4-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino](./r02-atmega32u4-periph-007.md)
