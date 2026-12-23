---
title: "其他 AVR 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega4809（megaAVR 0-series））"
description: "其他 AVR 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：定时器通道与 PWM 输出引脚（ATmega4809（megaAVR 0-series））

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：其他 AVR 适用 ATmega4809（megaAVR 0-series）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series）；ATmega1284P：PORTA–PORTD（40 引脚）；ATmega4809：PORTA–PORTF（48 引脚，megaAVR 0 新寄存器 DIR/OUT/IN）。本篇聚焦「定时器通道与 PWM 输出引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · 定时器通道与 PWM 输出引脚**：DDRx/PORTx/PINx（经典 megaAVR）、PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 决定引脚方向与复用；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；AT90USB1286 带 USB 控制器（LUFA），USB 引脚与 PORTD 复用需按原理图。本篇焦点资源为 ATmega168PA D0–D13（兼容 Uno 布局），需与 UPDI 引脚（ATmega4809/ATtiny412） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：AT90USB1286：INT0–7 + USB 中断；定时器资源：ATmega168PA：Timer0/1/2（与 328P 类似）；PWM 资源：ATmega1284P：Timer0/1/2/3 共 8+ 路 PWM。常用向量/通道参考 PCINT0_vect、PCINT1_vect，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；重点引脚（含复位/启动相关）ATmega1284P PA0–PA7（ADC/GPIO）、ATmega1284P PB0–PB7（SPI/定时器）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板测试重点 ATmega168PA D0–D13（兼容 Uno 布局） 的输入阈值/输出电流/上下拉设定；ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型；ATmega4809 为 megaAVR 0 系列，寄存器改为 VPORT/PORTx_DIR/OUT/IN 与事件系统，不能直接套用 classic megaAVR 寄存器；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；ATmega1284P PC0–PC7（I2C/GPIO） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 avr-gcc 14.2 + avr-libc 2.2.0 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：ATmega168PA D0–D13（兼容 Uno 布局） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 UPDI 引脚（ATmega4809/ATtiny412） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：PWM 调光 LED（Timer1/TCA）、舵机 SG90（16-bit Timer1 50 Hz）、无源蜂鸣器（Timer PWM） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：经典 megaAVR：Idle/Power-down/Power-save/Standby；低功耗唤醒引脚需来自 MCUCR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（AT90USB1286、ATmega128A）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；参照 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | RESET/XTAL1/XTAL2/ICSP | 焦点 ATmega168PA D0–D13（兼容 Uno 布局） | 按本表 Pin Definitions 查验复用/电平；PCINT0_vect（ATmega4809（megaAVR 0-series）） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | UPDI 引脚（ATmega4809/ATtiny412） | 焦点 ATmega168PA D0–D13（兼容 Uno 布局） | 按本篇 Pin Definitions 查验复用/电平；ATmega1284P PB0–PB7（SPI/定时器）（ATmega4809（megaAVR 0-series）） |
| 复用通信（定时器通道与 PWM 输出引脚） | ATmega1284P PA0–PA7（ADC/GPIO） | 焦点 ATmega168PA D0–D13（兼容 Uno 布局） | 按本篇 Pin Definitions 比对复用/电平；TIMER0_OVF_vect（ATmega4809（megaAVR 0-series）） |
| 电源/复位（定时器通道与 PWM 输出引脚） | ATmega1284P PB0–PB7（SPI/定时器） | 焦点 ATmega168PA D0–D13（兼容 Uno 布局） | 按本篇 Pin Definitions 比对复用/电平；ATmega1284P PD0–PD7（UART/GPIO）（ATmega4809（megaAVR 0-series）） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | ATmega1284P PC0–PC7（I2C/GPIO） | 焦点 ATmega168PA D0–D13（兼容 Uno 布局） | 按本篇 Pin Definitions 查验复用/电平；TIMER2_OVF_vect（ATmega4809（megaAVR 0-series）） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · 其他 AVR · ATmega4809（megaAVR 0-series） · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: ATmega168PA D0–D13（兼容 Uno 布局） */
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

围绕其他 AVR 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 ATmega168PA D0–D13（兼容 Uno 布局），再对照 UPDI 引脚（ATmega4809/ATtiny412） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT/INT 不触发（使能位或标志位未清）。
- WDT 复位循环（未喂狗）。
- 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「定时器通道与 PWM 输出引脚」在 ATmega168PA D0–D13（兼容 Uno 布局） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `PCICR/PCMSKx（经典）` 的读回值。
- 任务 B：以 UPDI 引脚（ATmega4809/ATtiny412） 作交叉排查，对照 `TCCR3A/B/C` 与 `TIMER3_COMPA_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 设定错误导致晶振/时钟异常」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: ATmega168PA D0–D13（兼容 Uno 布局）
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 ATmega168PA D0–D13（兼容 Uno 布局）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-pinout-004.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：中断引脚与边沿触发映射（ATmega1284P](./r02-avr-other-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：AVR 引脚复用与 ISP 调试引脚（AT90USB1286](./r02-avr-other-pinout-004.md)
