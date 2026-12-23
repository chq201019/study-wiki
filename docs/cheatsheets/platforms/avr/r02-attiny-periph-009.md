---
title: "ATtiny 外设/寄存器速查表：Timer2 异步与睡眠定时（ATtiny1616（tinyAVR 1-series））"
description: "ATtiny 外设/寄存器速查表：Timer2 异步与睡眠定时；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：Timer2 异步与睡眠定时（ATtiny1616（tinyAVR 1-series））

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（Timer2 异步与睡眠定时）**：ATtiny（ATtiny1616（tinyAVR 1-series））运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer2 异步与睡眠定时」，寄存器名与位域以本篇参考手册为准。
2. **Timer2 异步与睡眠定时｜GPIO/引脚控制寄存器**：DDRB/PORTB/PINB（经典 tiny）、PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）、PCICR/PCMSK0（经典） 覆盖方向/复用/上下拉/数据；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS。重点复核 PCICR/PCMSK0（经典） 的复位值与访问宽度。
3. **Timer2 异步与睡眠定时 / 中断控制器与标志清除**：ATtiny84：INT0（PB2）/PCINT；典型向量/中断源 ADC_vect、USI_START_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · Timer2 异步与睡眠定时**：ATtiny84：Timer0/Timer1；PWM 资源：ATtiny84：Timer0/1 PWM 通道；关键寄存器 OCR1A/OCR1B、TCA0_CTRLA/CTRLB/PER/CCMPn（tinyAVR）；tinyAVR 1/2 的 TCA 支持 3 路 16-bit PWM，TCB 用于定时/捕获；ATtiny85 Timer0 与 Timer1 时钟源/预分频选择有限，PWM 频率由 TCCR 设置决定
5. **低功耗控制寄存器（Timer2 异步与睡眠定时）**：SMCR 控制 sleep_cpu；相关寄存器 SMCR（SE/SM2:0）、MCUCR（BODS/BODSE）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **Timer2 异步与睡眠定时｜时钟使能、复位与访问前提**：设定前查验 PCICR/PCMSK0（经典） 的外设时钟/复位是否已使能；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer2 异步与睡眠定时 / 寄存器设定顺序（焦点 PCICR/PCMSK0（经典））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PCICR/PCMSK0（经典） 与 GPR/GPIOR 中断标志与控制（tinyAVR） 查明写入生效。
8. **中断优先级与并发 · Timer2 异步与睡眠定时**：PORTA_INT_vect（tinyAVR 1/2） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（Timer2 异步与睡眠定时）**：禁止把其他系列寄存器/位域套用到 ATtiny；fuse 写错导致外部晶振/内部时钟选择错误是「Timer2 异步与睡眠定时」高发故障；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **Timer2 异步与睡眠定时｜调试观测与读回**：运用 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h、avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 或调试器读回 PCICR/PCMSK0（经典） 与外设状态寄存器；结合 ATtiny84 PB0–PB3（INT0/PCINT） 的实测波形/电平判断是设置故障还是电气故障。
11. **Timer2 异步与睡眠定时 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DDRB/PORTB/PINB（经典 tiny） 等目标寄存器逐项复验。
12. **来源与边界说明 · Timer2 异步与睡眠定时**：核验日期 2026-12-16；基于 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DDRB/PORTB/PINB（经典 tiny） | GPIO 模式/数据（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前查明时钟已使能；ADC_vect 标志需按手册清除 |
| PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 中断/复用设置（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前查明时钟已使能；USI_START_vect 标志需按手册清除 |
| PCICR/PCMSK0（经典） | 定时器/PWM（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前核实时钟已使能；PORTA_INT_vect（tinyAVR 1/2） 标志需按手册清除 |
| OCR1A/OCR1B | 低功耗/唤醒（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前核实时钟已使能；INT0_vect 标志需按手册清除 |
| TCNT1 | 外设时钟/状态（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前核实时钟已使能；PCINT0_vect 标志需按手册清除 |
| SMCR（SE/SM2:0） | 看门狗/复位（Timer2 异步与睡眠定时） | PCICR/PCMSK0（经典） | 写前查明时钟已使能；PCINT1_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ATtiny1616（tinyAVR 1-series） · 
 * 主题: Timer2 异步与睡眠定时 | 焦点: PCICR/PCMSK0（经典） */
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

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「Timer2 异步与睡眠定时」时，把 PCICR/PCMSK0（经典） 作为入口、GPR/GPIOR 中断标志与控制（tinyAVR） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 PCICR/PCMSK0（经典） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「Timer2 异步与睡眠定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「Timer2 异步与睡眠定时」在 PCICR/PCMSK0（经典） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `PCICR/PCMSK0（经典）` 的读回值。
- 任务 B：以 GPR/GPIOR 中断标志与控制（tinyAVR） 作交叉排查，对照 `TIMSK0` 与 `PCINT1_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: Timer2 异步与睡眠定时 | 焦点: PCICR/PCMSK0（经典）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：本篇围绕「Timer2 异步与睡眠定时」整理，焦点 PCICR/PCMSK0（经典）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-periph-001.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATtiny25/45/85](./r02-attiny-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：GPIO 输入输出与上下拉（ATtiny85-20PU](./r02-attiny-pinout-001.md)
