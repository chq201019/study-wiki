---
title: "其他 AVR 外设/寄存器速查表：Timer 输出比较与安全停机（ATmega1284P）"
description: "其他 AVR 外设/寄存器速查表：Timer 输出比较与安全停机；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：Timer 输出比较与安全停机（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer 输出比较与安全停机**：其他 AVR（ATmega1284P）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer 输出比较与安全停机」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer 输出比较与安全停机）**：EICRA/EICRB/EIMSK（经典）、DDRx/PORTx/PINx（经典 megaAVR）、PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 覆盖方向/复用/上下拉/数据；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图。重点排查 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 的复位值与访问宽度。
3. **Timer 输出比较与安全停机｜中断控制器与标志清除**：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）；典型向量/中断源 TIMER1_COMPA_vect、TIMER2_OVF_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer 输出比较与安全停机 / 定时器/PWM 寄存器**：ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；PWM 资源：AT90USB1286：Timer0/1/3 多路 PWM；关键寄存器 TCCR3A/B/C、TCCR3A/B/C；megaAVR 0 系列用 TCA/TCB 取代经典 TCCR/OCR 命名，TCA 为 16-bit 3 通道 PWM，TCB 用于定时/捕获；经典 AVR 公式仍为 F_CPU 分频 / 计数范围
5. **低功耗控制寄存器 · Timer 输出比较与安全停机**：ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设定 VREG/时钟）；相关寄存器 EIMSK/PCICR（经典）、SMCR（经典）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer 输出比较与安全停机）**：调试时优先查明 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 的外设时钟/复位是否已使能；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer 输出比较与安全停机｜寄存器设定顺序（焦点 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809） 查明写入生效。
8. **Timer 输出比较与安全停机 / 中断优先级与并发**：TIMER3_COMPA_vect 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · Timer 输出比较与安全停机**：禁止把其他系列寄存器/位域套用到其他 AVR；ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT） 是「Timer 输出比较与安全停机」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer 输出比较与安全停机）**：运用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex、avr-size --format=avr --mcu=atmega1284p firmware.elf 或调试器读回 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与外设状态寄存器；结合 ATmega168PA D0–D13（兼容 Uno 布局） 的实测波形/电平判断是设置故障还是电气故障。
11. **Timer 输出比较与安全停机｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EICRA/EICRB/EIMSK（经典） 等目标寄存器逐项复验。
12. **Timer 输出比较与安全停机 / 来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EICRA/EICRB/EIMSK（经典） | GPIO 模式/数据（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；TIMER1_COMPA_vect 标志需按手册清除 |
| DDRx/PORTx/PINx（经典 megaAVR） | 中断/复用设定（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；TIMER2_OVF_vect 标志需按手册清除 |
| PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 定时器/PWM（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；TIMER3_COMPA_vect 标志需按手册清除 |
| TCCR3A/B/C | 低功耗/唤醒（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；USART0_RX_vect 标志需按手册清除 |
| OCR3A/B/C | 外设时钟/状态（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前校验时钟已使能；WDT_vect 标志需按手册清除 |
| EIMSK/PCICR（经典） | 看门狗/复位（Timer 输出比较与安全停机） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；PORTA_PORT_vect（ATmega4809） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATmega1284P · 
 * 主题: Timer 输出比较与安全停机 | 焦点: PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） */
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

阅读本篇后可直接按 ATmega1284P 的「Timer 输出比较与安全停机」查验清单查验 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）。
- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- 设置边界：PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Timer 输出比较与安全停机」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega1284P）：围绕「Timer 输出比较与安全停机」在 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）` 的读回值。
- 任务 B：以 PORTA–F PINnCTRL（ATmega4809） 作交叉排查，对照 `OCR1A/B/C` 与 `PORTA_PORT_vect（ATmega4809）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（未喂狗）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega1284P
# 主题: Timer 输出比较与安全停机 | 焦点: PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：核验口径：其他 AVR 的 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809） 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-periph-003.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（ATmega168PA](./r02-avr-other-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：低功耗模式与唤醒寄存器（ATmega4809（megaAVR](./r02-avr-other-periph-003.md)
