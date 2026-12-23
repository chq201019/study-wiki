---
title: "ATmega2560 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega2560-16AU（TQFP-100））"
description: "ATmega2560 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega2560-16AU（TQFP-100））

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：ATmega2560（ATmega2560-16AU（TQFP-100））运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：PCMSK0–PCMSK2、EICRA/EICRB、EIMSK 覆盖方向/复用/上下拉/数据；模拟 A0–A15 相应 PF0–PF7 与 PK0–PK7；Mega2560 端口扩展到 A–L，DDRx/PORTx/PINx 用法同 AVR。重点查验 EIMSK 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；典型向量/中断源 INT0_vect、INT1_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：Timer0/1/3/4/5 支持 15 路 PWM（Arduino Mega）；PWM 资源：15 路 PWM：D2–D13（除 D4 外的 11 个 PWM 引脚）与 D44–D46，由 Timer0/1/3/4/5 产生；关键寄存器 TCCR0A/B、ICR1；Timer0 并且用于 Arduino millis/delay，改其设定会影响时基；16-bit 定时器可设定输入捕获/输出比较/快速或相位修正 PWM
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：SMCR 控制，WDT/INT/PCINT/TWI 可唤醒；相关寄存器 SMCR（SE/SM2:0）、MCUCR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 EIMSK 的外设时钟/复位是否已使能；avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 EIMSK） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 EIMSK 与 DDRA–DDRL 核实写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：INT2_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega2560；INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA） 是「ADC/比较器触发与采样寄存器」高发故障；对照本页手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h、arduino-cli compile --fqbn arduino:avr:mega 或调试器读回 EIMSK 与外设状态寄存器；结合 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PCMSK0–PCMSK2 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；参照 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PCMSK0–PCMSK2 | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | EIMSK | 写前核实时钟已使能；INT0_vect 标志需按手册清除 |
| EICRA/EICRB | 中断/复用设定（ADC/比较器触发与采样寄存器） | EIMSK | 写前查明时钟已使能；INT1_vect 标志需按手册清除 |
| EIMSK | 定时器/PWM（ADC/比较器触发与采样寄存器） | EIMSK | 写前校验时钟已使能；INT2_vect 标志需按手册清除 |
| TCCR0A/B | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | EIMSK | 写前核实时钟已使能；INT3_vect 标志需按手册清除 |
| OCR0A/B | 外设时钟/状态（ADC/比较器触发与采样寄存器） | EIMSK | 写前核实时钟已使能；INT4_vect 标志需按手册清除 |
| SMCR（SE/SM2:0） | 看门狗/复位（ADC/比较器触发与采样寄存器） | EIMSK | 写前核实时钟已使能；INT5_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega2560 · ATmega2560-16AU（TQFP-100） · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: EIMSK */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) { PORTB ^= (1 << PB5); }
void r02_exti_init(void) {
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

本页面向 ATmega2560（ATmega2560-16AU（TQFP-100））的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 EIMSK 与 DDRA–DDRL，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA）。
- analogWrite 在非 PWM 引脚无输出。
- Timer0 改预分频导致 millis 变慢。
- 边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「ADC/比较器触发与采样寄存器」在 EIMSK 上搭建最小测试，记录 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `PCICR` 的读回值。
- 任务 B：以 DDRA–DDRL 作交叉排查，对照 `OCR3A/B/C` 与 `INT5_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: ADC/比较器触发与采样寄存器 | 焦点: EIMSK
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega2560 的 EIMSK 与 DDRA–DDRL 相关数据来自 Microchip ATmega2560 Datasheet DS40002200 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-periph-009.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（Arduino](./r02-atmega2560-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega2560-1](./r02-atmega2560-periph-009.md)
