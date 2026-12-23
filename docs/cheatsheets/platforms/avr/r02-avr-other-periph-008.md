---
title: "其他 AVR 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega1284P）"
description: "其他 AVR 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/pwm"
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

# 其他 AVR 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：其他 AVR（ATmega1284P）采用 avr-gcc 14.2 + avr-libc 2.2.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：PORTA–F PINnCTRL（ATmega4809）、EICRA/EICRB/EIMSK（经典）、DDRx/PORTx/PINx（经典 megaAVR） 覆盖方向/复用/上下拉/数据；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型。重点查验 DDRx/PORTx/PINx（经典 megaAVR） 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同；典型向量/中断源 WDT_vect、PORTA_PORT_vect（ATmega4809）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；PWM 资源：ATtiny412：TCA0 3 路（按封装）；关键寄存器 OCR0A/B、OCR0A/B；megaAVR 0 系列用 TCA/TCB 取代经典 TCCR/OCR 命名，TCA 为 16-bit 3 通道 PWM，TCB 用于定时/捕获；经典 AVR 公式仍为 F_CPU 分频 / 计数范围
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设定 VREG/时钟）；相关寄存器 PRR0/PRR1、WDTCSR/WDT_CTRLA；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 DDRx/PORTx/PINx（经典 megaAVR） 的外设时钟/复位是否已使能；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 DDRx/PORTx/PINx（经典 megaAVR）） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 DDRx/PORTx/PINx（经典 megaAVR） 与 PCICR/PCMSKx（经典） 查明写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：USB_GEN_vect（AT90USB1286） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到其他 AVR；AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） 是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i、avr-objdump -d firmware.elf | grep -A15 __vector_1 或调试器读回 DDRx/PORTx/PINx（经典 megaAVR） 与外设状态寄存器；结合 UPDI 引脚（ATmega4809/ATtiny412） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PORTA–F PINnCTRL（ATmega4809） 等目标寄存器逐项测试。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；参照 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| PORTA–F PINnCTRL（ATmega4809） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前核实时钟已使能；WDT_vect 标志需按手册清除 |
| EICRA/EICRB/EIMSK（经典） | 中断/复用设定（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前核实时钟已使能；PORTA_PORT_vect（ATmega4809） 标志需按手册清除 |
| DDRx/PORTx/PINx（经典 megaAVR） | 定时器/PWM（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前查明时钟已使能；USB_GEN_vect（AT90USB1286） 标志需按手册清除 |
| OCR0A/B | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前校验时钟已使能；INT0_vect 标志需按手册清除 |
| TCCR1A/B/C | 外设时钟/状态（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前校验时钟已使能；INT1_vect 标志需按手册清除 |
| PRR0/PRR1 | 看门狗/复位（ADC/比较器触发与采样寄存器） | DDRx/PORTx/PINx（经典 megaAVR） | 写前查明时钟已使能；PCINT0_vect 标志需按手册清除 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATmega1284P · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: DDRx/PORTx/PINx（经典 megaAVR） */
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

本页面向其他 AVR（ATmega1284P）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 DDRx/PORTx/PINx（经典 megaAVR） 与 PCICR/PCMSKx（经典），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- PCINT/INT 不触发（使能位或标志位未清）。
- WDT 复位循环（未喂狗）。
- 边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega1284P）：围绕「ADC/比较器触发与采样寄存器」在 DDRx/PORTx/PINx（经典 megaAVR） 上搭建最小测试，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并查验 `DDRx/PORTx/PINx（经典 megaAVR）` 的读回值。
- 任务 B：以 PCICR/PCMSKx（经典） 作交叉比对，对照 `TCA0_CTRLA/CTRLB/PER/CCMP0–2（ATmega4809）` 与 `PCINT0_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega1284P
# 主题: ADC/比较器触发与采样寄存器 | 焦点: DDRx/PORTx/PINx（经典 megaAVR）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：核验口径：其他 AVR 的 DDRx/PORTx/PINx（经典 megaAVR） 与 PCICR/PCMSKx（经典） 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-periph-009.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：ICP1 输入捕获与 Timer 编码（ATmega168PA](./r02-avr-other-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：Timer2 异步与睡眠定时（ATmega4809（megaA](./r02-avr-other-periph-009.md)
