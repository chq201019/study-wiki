---
title: "ATtiny 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（ATtiny85-20PU）"
description: "ATtiny 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：DDRx/PORTx 方向与上拉寄存器（ATtiny85-20PU）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DDRx/PORTx 方向与上拉寄存器**：ATtiny（ATtiny85-20PU）采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DDRx/PORTx 方向与上拉寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DDRx/PORTx 方向与上拉寄存器）**：GPR/GPIOR 中断标志与控制（tinyAVR）、DDRB/PORTB/PINB（经典 tiny）、PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 覆盖方向/复用/上下拉/数据；ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET；tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设定自定义逻辑（CCL）需查相应 DS。重点排查 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 的复位值与访问宽度。
3. **DDRx/PORTx 方向与上拉寄存器｜中断控制器与标志清除**：ATtiny84：INT0（PB2）/PCINT；高发向量/中断源 TIMER0_OVF_vect、TIMER0_COMPA_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DDRx/PORTx 方向与上拉寄存器 / 定时器/PWM 寄存器**：ATtiny84：Timer0/Timer1；PWM 资源：ATtiny84：Timer0/1 PWM 通道；关键寄存器 TCB0_CTRLA/CCMP（tinyAVR）、OCR0A/OCR0B；Timer1 的 PWM 引脚与晶振/复位复用需查 DS；tinyAVR 1/2 的 TCA 支持 3 路 16-bit PWM，TCB 用于定时/捕获
5. **低功耗控制寄存器 · DDRx/PORTx 方向与上拉寄存器**：SMCR 控制 sleep_cpu；相关寄存器 GIMSK/GIFR/PCMSK（经典）、SMCR（SE/SM2:0）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DDRx/PORTx 方向与上拉寄存器）**：记录与复现时保留 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 的外设时钟/复位是否已使能；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **DDRx/PORTx 方向与上拉寄存器｜寄存器设定顺序（焦点 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 与 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 核实写入生效。
8. **DDRx/PORTx 方向与上拉寄存器 / 中断优先级与并发**：TIMER1_OVF_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · DDRx/PORTx 方向与上拉寄存器**：禁止把其他系列寄存器/位域套用到 ATtiny；WDT 复位循环（未喂狗） 是「DDRx/PORTx 方向与上拉寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DDRx/PORTx 方向与上拉寄存器）**：运用 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616、avr-objdump -d firmware.elf | grep -A12 __vector_1 或调试器读回 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 与外设状态寄存器；结合 ATtiny85 PB3（XTAL1/普通 IO） 的实测波形/电平判断是设置故障还是电气故障。
11. **DDRx/PORTx 方向与上拉寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPR/GPIOR 中断标志与控制（tinyAVR） 等目标寄存器逐项测试。
12. **DDRx/PORTx 方向与上拉寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPR/GPIOR 中断标志与控制（tinyAVR） | GPIO 模式/数据（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前校验时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |
| DDRB/PORTB/PINB（经典 tiny） | 中断/复用设置（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前核实时钟已使能；TIMER0_COMPA_vect 标志需按手册清除 |
| PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 定时器/PWM（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前核实时钟已使能；TIMER1_OVF_vect 标志需按手册清除 |
| TCB0_CTRLA/CCMP（tinyAVR） | 低功耗/唤醒（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前核实时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| TCCR0A/TCCR0B | 外设时钟/状态（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前查明时钟已使能；WDT_vect 标志需按手册清除 |
| GIMSK/GIFR/PCMSK（经典） | 看门狗/复位（DDRx/PORTx 方向与上拉寄存器） | PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） | 写前查明时钟已使能；ADC_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · ATtiny85-20PU · 
 * 主题: DDRx/PORTx 方向与上拉寄存器 | 焦点: PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） */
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

阅读本篇后可直接按 ATtiny85-20PU 的「DDRx/PORTx 方向与上拉寄存器」查验清单排查 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 与 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设定错）。
- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- 设定边界：PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 与 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DDRx/PORTx 方向与上拉寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny85-20PU）：围绕「DDRx/PORTx 方向与上拉寄存器」在 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 上搭建最小测试，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并复核 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 作交叉查验，对照 `TIMSK1` 与 `ADC_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 写错导致外部晶振/内部时钟选择错误」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny85-20PU
# 主题: DDRx/PORTx 方向与上拉寄存器 | 焦点: PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：本篇围绕「DDRx/PORTx 方向与上拉寄存器」整理，焦点 PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-periph-007.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：外设时钟使能与复位（ATtiny3216 / ATtiny41](./r02-attiny-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（ATtiny84A](./r02-attiny-periph-007.md)
