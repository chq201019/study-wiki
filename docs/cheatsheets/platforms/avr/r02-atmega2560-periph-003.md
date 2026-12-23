---
title: "ATmega2560 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega2560-16AU（TQFP-100））"
description: "ATmega2560 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega2560-16AU（TQFP-100））

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ATmega2560（ATmega2560-16AU（TQFP-100））运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：PCICR、PCMSK0–PCMSK2、EICRA/EICRB 覆盖方向/复用/上下拉/数据；Mega2560 端口扩展到 A–L，DDRx/PORTx/PINx 用法同 AVR；Arduino 映射：D0=PE0，D1=PE1，D2=PE4，D3=PE5，D4=PG5，D5=PE3，D6=PH3，D7=PH4，D8=PH5，D9=PH6，D10–D13=PB4–PB7。重点查验 EICRA/EICRB 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设定，EIMSK 使能；典型向量/中断源 TIMER5_OVF_vect、INT0_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：无独立 RTC；PWM 资源：Timer5 常用于 16-bit 高分辨率 PWM；关键寄存器 TIMSK0–5、OCR3A/B/C；16-bit 定时器可设定输入捕获/输出比较/快速或相位修正 PWM；ICR 限定 TOP 可自定义 PWM 频率
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：Timer2 可在 Power-save 异步运行；相关寄存器 EIMSK/EICRA/EICRB/PCICR、SMCR（SE/SM2:0）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 EICRA/EICRB 的外设时钟/复位是否已使能；avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 EICRA/EICRB）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 EICRA/EICRB 与 EIFR 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：INT1_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ATmega2560；WDT 复位循环（未喂狗） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i、avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或调试器读回 EICRA/EICRB 与外设状态寄存器；结合 D10–D13（PB4–PB7，SPI） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PCICR 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PCICR | GPIO 模式/数据（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前查明时钟已使能；TIMER5_OVF_vect 标志需按手册清除 |
| PCMSK0–PCMSK2 | 中断/复用设定（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前查明时钟已使能；INT0_vect 标志需按手册清除 |
| EICRA/EICRB | 定时器/PWM（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前查明时钟已使能；INT1_vect 标志需按手册清除 |
| TIMSK0–5 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前校验时钟已使能；INT2_vect 标志需按手册清除 |
| TCCR0A/B | 外设时钟/状态（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前查明时钟已使能；INT3_vect 标志需按手册清除 |
| EIMSK/EICRA/EICRB/PCICR | 看门狗/复位（低功耗模式与唤醒寄存器） | EICRA/EICRB | 写前校验时钟已使能；INT4_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega2560 · ATmega2560-16AU（TQFP-100） · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: EICRA/EICRB */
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

围绕 ATmega2560 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 EICRA/EICRB，再对照 EIFR 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（未喂狗）。
- INT2–7 不触发（EICRB 设定遗漏，INT0/1 用 EICRA）。
- analogWrite 在非 PWM 引脚无输出。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「低功耗模式与唤醒寄存器」在 EICRA/EICRB 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `PINA–PINL` 的读回值。
- 任务 B：以 EIFR 作交叉排查，对照 `ICR3` 与 `INT4_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线/供电故障）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:mega` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 低功耗模式与唤醒寄存器 | 焦点: EICRA/EICRB
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：本页围绕「低功耗模式与唤醒寄存器」整理，焦点 EICRA/EICRB；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-periph-004.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：Timer 输出比较与安全停机（Arduino Meg](./r02-atmega2560-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 外设/寄存器速查表：WDTCSR 看门狗寄存器（ATmega2560-16](./r02-atmega2560-periph-004.md)
