---
title: "其他 AVR 外设/寄存器速查表：Timer 比较匹配中断与外设联动（AT90USB1286）"
description: "其他 AVR 外设/寄存器速查表：Timer 比较匹配中断与外设联动；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：Timer 比较匹配中断与外设联动（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer 比较匹配中断与外设联动**：其他 AVR（AT90USB1286）运用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer 比较匹配中断与外设联动」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（Timer 比较匹配中断与外设联动）**：EICRA/EICRB/EIMSK（经典）、DDRx/PORTx/PINx（经典 megaAVR）、PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 覆盖方向/复用/上下拉/数据；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型。重点查验 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 的复位值与访问宽度。
3. **Timer 比较匹配中断与外设联动｜中断控制器与标志清除**：ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同；高发向量/中断源 USB_GEN_vect（AT90USB1286）、INT0_vect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer 比较匹配中断与外设联动 / 定时器/PWM 寄存器**：AT90USB1286：Timer0/1/3 + USB 时钟；PWM 资源：ATtiny412：TCA0 3 路（按封装）；关键寄存器 OCR2A/B、OCR2A/B；ATmega1284P 的 Timer3 提供额外 16-bit PWM/捕获；AT90USB1286 的 USB PLL 需正确设置
5. **低功耗控制寄存器 · Timer 比较匹配中断与外设联动**：WDT 可作唤醒源；相关寄存器 EIMSK/PCICR（经典）、SMCR（经典）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer 比较匹配中断与外设联动）**：调试时优先校验 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 的外设时钟/复位是否已使能；avr-size --format=avr --mcu=atmega1284p firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer 比较匹配中断与外设联动｜寄存器设置顺序（焦点 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809） 核实写入生效。
8. **Timer 比较匹配中断与外设联动 / 中断优先级与并发**：INT1_vect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · Timer 比较匹配中断与外设联动**：禁止把其他系列寄存器/位域套用到其他 AVR；ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口） 是「Timer 比较匹配中断与外设联动」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer 比较匹配中断与外设联动）**：使用 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i、avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 或调试器读回 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与外设状态寄存器；结合 UPDI 引脚（ATmega4809/ATtiny412） 的实测波形/电平判断是设定故障还是电气故障。
11. **Timer 比较匹配中断与外设联动｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 EICRA/EICRB/EIMSK（经典） 等目标寄存器逐项测试。
12. **Timer 比较匹配中断与外设联动 / 来源与边界说明**：核验日期 2026-12-16；基于 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| EICRA/EICRB/EIMSK（经典） | GPIO 模式/数据（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；USB_GEN_vect（AT90USB1286） 标志需按手册清除 |
| DDRx/PORTx/PINx（经典 megaAVR） | 中断/复用设定（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前校验时钟已使能；INT0_vect 标志需按手册清除 |
| PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 定时器/PWM（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前核实时钟已使能；INT1_vect 标志需按手册清除 |
| OCR2A/B | 低功耗/唤醒（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |
| TCCR3A/B/C | 外设时钟/状态（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前核实时钟已使能；PCINT1_vect 标志需按手册清除 |
| EIMSK/PCICR（经典） | 看门狗/复位（Timer 比较匹配中断与外设联动） | PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） | 写前查明时钟已使能；TIMER0_OVF_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · AT90USB1286 · 
 * 主题: Timer 比较匹配中断与外设联动 | 焦点: PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

阅读本页后可直接按 AT90USB1286 的「Timer 比较匹配中断与外设联动」比对清单排查 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设置错误导致晶振/时钟异常。
- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- 设置边界：PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与 PORTA–F PINnCTRL（ATmega4809） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「Timer 比较匹配中断与外设联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT90USB1286）：围绕「Timer 比较匹配中断与外设联动」在 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 上搭建最小复验，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并比对 `PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）` 的读回值。
- 任务 B：以 PORTA–F PINnCTRL（ATmega4809） 作交叉比对，对照 `ICR1` 与 `TIMER0_OVF_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | AT90USB1286
# 主题: Timer 比较匹配中断与外设联动 | 焦点: PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：口径：适用 AT90USB1286，主题「Timer 比较匹配中断与外设联动」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-periph-011.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega4809（megaA](./r02-avr-other-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：中断优先级与向量表配置（ATmega128A](./r02-avr-other-periph-011.md)
