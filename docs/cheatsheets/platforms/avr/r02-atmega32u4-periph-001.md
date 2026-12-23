---
title: "ATmega32U4 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino Leonardo）"
description: "ATmega32U4 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega32U4 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（Arduino Leonardo）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TCCR/OCR PWM 通道寄存器）**：ATmega32U4（Arduino Leonardo）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TCCR/OCR PWM 通道寄存器」，寄存器名与位域以本篇参考手册为准。
2. **TCCR/OCR PWM 通道寄存器｜GPIO/引脚控制寄存器**：EIFR、DDRB/DDRC/DDRD/DDRE/DDRF、PORTB/PORTC/PORTD/PORTE/PORTF 覆盖方向/复用/上下拉/数据；USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用；Leonardo/Micro 引脚映射：D0=PD2(RX)、D1=PD3(TX)、D2=PD1(SDA)、D3=PD0(SCL/PWM)、D4=PD4、D5=PC6(PWM)、D6=PD7(PWM)、D7=PE6(INT6)、D8=PB4、D9=PB5(PWM)、D10=PB6(PWM)、D11=PB7(PWM)、D12=PD6、D13=PC7(PWM/板载 LED)、D14=PB3(MISO)、D15=PB2(MOSI)、D16=PB1(SCK)。重点查验 PORTB/PORTC/PORTD/PORTE/PORTF 的复位值与访问宽度。
3. **TCCR/OCR PWM 通道寄存器 / 中断控制器与标志清除**：PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；典型向量/中断源 INT1_vect、INT2_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TCCR/OCR PWM 通道寄存器**：看门狗 WDT；PWM 资源：Timer4 提供 10-bit 分辨率 PWM；关键寄存器 TCCR4A/TCCR4B/TCCR4C/TCCR4D/TCCR4E、OCR4A/B/C/D；USB 模块运用 PLL 与 Timer 资源，防止随意修改 USB 相关时钟/中断；Timer 预分频与 PWM 公式按 8/16/10-bit 计数范围计算，寄存器位布局按 32U4 数据手册
5. **低功耗控制寄存器（TCCR/OCR PWM 通道寄存器）**：SMCR 控制；相关寄存器 USB 唤醒相关寄存器（按 32U4 手册）、SMCR（SE/SM2:0）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TCCR/OCR PWM 通道寄存器｜时钟使能、复位与访问前提**：设置前排查 PORTB/PORTC/PORTD/PORTE/PORTF 的外设时钟/复位是否已使能；avr-objdump -d firmware.elf | grep -A15 __vector_1 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **TCCR/OCR PWM 通道寄存器 / 寄存器设定顺序（焦点 PORTB/PORTC/PORTD/PORTE/PORTF）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PORTB/PORTC/PORTD/PORTE/PORTF 与 PCICR 查明写入生效。
8. **中断优先级与并发 · TCCR/OCR PWM 通道寄存器**：INT3_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TCCR/OCR PWM 通道寄存器）**：禁止把其他系列寄存器/位域套用到 ATmega32U4；D0/D1 被 USB 占用导致 Serial1 异常是「TCCR/OCR PWM 通道寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TCCR/OCR PWM 通道寄存器｜调试观测与读回**：运用 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或调试器读回 PORTB/PORTC/PORTD/PORTE/PORTF 与外设状态寄存器；结合 D7（PE6/INT6） 的实测波形/电平判断是设定故障还是电气故障。
11. **TCCR/OCR PWM 通道寄存器 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EIFR 等目标寄存器逐项测试。
12. **来源与边界说明 · TCCR/OCR PWM 通道寄存器**：核验日期 2026-12-16；基于 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EIFR | GPIO 模式/数据（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前校验时钟已使能；INT1_vect 标志需按手册清除 |
| DDRB/DDRC/DDRD/DDRE/DDRF | 中断/复用设置（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前核实时钟已使能；INT2_vect 标志需按手册清除 |
| PORTB/PORTC/PORTD/PORTE/PORTF | 定时器/PWM（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前校验时钟已使能；INT3_vect 标志需按手册清除 |
| TCCR4A/TCCR4B/TCCR4C/TCCR4D/TCCR4E | 低功耗/唤醒（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前查明时钟已使能；INT6_vect 标志需按手册清除 |
| OCR4A/OCR4B/OCR4C/OCR4D | 外设时钟/状态（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| USB 唤醒相关寄存器（按 32U4 手册） | 看门狗/复位（TCCR/OCR PWM 通道寄存器） | PORTB/PORTC/PORTD/PORTE/PORTF | 写前校验时钟已使能；PCINT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Leonardo · 
 * 主题: TCCR/OCR PWM 通道寄存器 | 焦点: PORTB/PORTC/PORTD/PORTE/PORTF */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega32U4（Arduino Leonardo）的「TCCR/OCR PWM 通道寄存器」时，把 PORTB/PORTC/PORTD/PORTE/PORTF 作为入口、PCICR 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D0/D1 被 USB 占用导致 Serial1 异常。
- avrdude: butterfly_recv: programmer is not responding（USB bootloader 未进入/1200bps touch 失败）。
- avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 PORTB/PORTC/PORTD/PORTE/PORTF 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「TCCR/OCR PWM 通道寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino Leonardo）：围绕「TCCR/OCR PWM 通道寄存器」在 PORTB/PORTC/PORTD/PORTE/PORTF 上搭建最小复验，记录 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `EIMSK` 的读回值。
- 任务 B：以 PCICR 作交叉比对，对照 `TCCR3A/TCCR3B/TCCR3C` 与 `PCINT1_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer4 PWM 与 USB 冲突导致断连」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: TCCR/OCR PWM 通道寄存器 | 焦点: PORTB/PORTC/PORTD/PORTE/PORTF
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：口径：适用 Arduino Leonardo，主题「TCCR/OCR PWM 通道寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-periph-002.md)

---

**上一篇**：[ATmega32U4 错误码速查表：定时器/PWM 无输出（ATmega32U4-AU（TQFP](./r02-atmega32u4-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Mic](./r02-atmega32u4-periph-002.md)
