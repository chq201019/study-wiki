---
title: "其他 AVR 引脚映射速查表：中断引脚与边沿触发映射（ATmega1284P）"
description: "其他 AVR 引脚映射速查表：中断引脚与边沿触发映射；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# 其他 AVR 引脚映射速查表：中断引脚与边沿触发映射（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：其他 AVR 适用 ATmega1284P；8-bit AVR（经典 megaAVR 与 megaAVR 0-series）；AT90USB1286：PORTA–PORTF + 片上 USB；ATmega168PA 与 328P 引脚兼容（PORTB/C/D）。本表聚焦「中断引脚与边沿触发映射」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（中断引脚与边沿触发映射）**：PORTA–F PINnCTRL（ATmega4809）、EICRA/EICRB/EIMSK（经典） 决定引脚方向与复用；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图。本篇焦点资源为 ATmega4809 PF0–PF5（ADC/PWM），需与 ATmega168PA D0–D13（兼容 Uno 布局） 一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：AT90USB1286：INT0–7 + USB 中断；定时器资源：ATmega4809：TCA0（16-bit 3 通道）、TCB0–4、TCD0（部分型号）；PWM 资源：ATmega4809：TCA0 6 路（WO0–WO5）可拆分。常用向量/通道参考 PORTA_PORT_vect（ATmega4809）、USB_GEN_vect（AT90USB1286），输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；重点引脚（含复位/启动相关）RESET/XTAL1/XTAL2/ICSP、UPDI 引脚（ATmega4809/ATtiny412）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先校验 ATmega4809 PF0–PF5（ADC/PWM） 的输入阈值/输出电流/上下拉设定；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；ATmega1284P PA0–PA7（ADC/GPIO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：ATmega4809 PF0–PF5（ADC/PWM） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 ATmega168PA D0–D13（兼容 Uno 布局） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：低功耗唤醒按键（PCINT/Power-down）、光敏 ADC（ADC 通道）、按键（外部中断/PCINT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：外设时钟门控 PRR；低功耗唤醒引脚需来自 WDTCSR/WDT_CTRLA 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（ATtiny412、ATmega168PA）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；基于 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | AT90USB1286 PA–PF（USB 复用引脚按 DS） | 焦点 ATmega4809 PF0–PF5（ADC/PWM） | 按本篇 Pin Definitions 复核复用/电平；PORTA_PORT_vect（ATmega4809）（ATmega1284P） |
| PWM/定时器输出（中断引脚与边沿触发映射） | ATmega168PA D0–D13（兼容 Uno 布局） | 焦点 ATmega4809 PF0–PF5（ADC/PWM） | 按本表 Pin Definitions 复核复用/电平；UPDI 引脚（ATmega4809/ATtiny412）（ATmega1284P） |
| 复用通信（中断引脚与边沿触发映射） | RESET/XTAL1/XTAL2/ICSP | 焦点 ATmega4809 PF0–PF5（ADC/PWM） | 按本表 Pin Definitions 复核复用/电平；INT0_vect（ATmega1284P） |
| 电源/复位（中断引脚与边沿触发映射） | UPDI 引脚（ATmega4809/ATtiny412） | 焦点 ATmega4809 PF0–PF5（ADC/PWM） | 按本篇 Pin Definitions 比对复用/电平；ATmega1284P PB0–PB7（SPI/定时器）（ATmega1284P） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | ATmega1284P PA0–PA7（ADC/GPIO） | 焦点 ATmega4809 PF0–PF5（ADC/PWM） | 按本篇 Pin Definitions 复核复用/电平；PCINT0_vect（ATmega1284P） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATmega1284P · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: ATmega4809 PF0–PF5（ADC/PWM） */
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

阅读本篇后可直接按 ATmega1284P 的「中断引脚与边沿触发映射」比对清单比对 ATmega4809 PF0–PF5（ADC/PWM） 与 ATmega168PA D0–D13（兼容 Uno 布局），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设定错误导致晶振/时钟异常。
- 设定边界：ATmega4809 PF0–PF5（ADC/PWM） 与 ATmega168PA D0–D13（兼容 Uno 布局） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega1284P）：围绕「中断引脚与边沿触发映射」在 ATmega4809 PF0–PF5（ADC/PWM） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `DDRx/PORTx/PINx（经典 megaAVR）` 的读回值。
- 任务 B：以 ATmega168PA D0–D13（兼容 Uno 布局） 作交叉查验，对照 `TCCR3A/B/C` 与 `PCINT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega1284P
# 主题: 中断引脚与边沿触发映射 | 焦点: ATmega4809 PF0–PF5（ADC/PWM）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：核验口径：其他 AVR 的 ATmega4809 PF0–PF5（ADC/PWM） 与 ATmega168PA D0–D13（兼容 Uno 布局） 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-pinout-003.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：GPIO 输入输出与上下拉（ATmega168PA](./r02-avr-other-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega4809（megaAV](./r02-avr-other-pinout-003.md)
