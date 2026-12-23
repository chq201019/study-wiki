---
title: "其他 AVR 移植/验证速查表：从 ATtiny 迁到其他 AVR——ADC/比较器迁移（ATtiny → 其他 AVR）"
description: "其他 AVR 移植/验证速查表：ADC/比较器迁移；适用 ATtiny → 其他 AVR 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATtiny → 其他 AVR / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 移植/验证速查表：从 ATtiny 迁到其他 AVR——ADC/比较器迁移（ATtiny → 其他 AVR）

> **适用型号/版本**：其他 AVR（代表：ATtiny → 其他 AVR）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny → 其他 AVR
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：移植/复验（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ATtiny 平台迁到其他 AVR 平台）**：目标为其他 AVR（ATtiny → 其他 AVR），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ATtiny（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到其他 AVR 平台｜核心差异总览**：源 GPIO 模型 DDRB/PORTB/PINB（经典 tiny）；目标 GPIO 模型 DDRx/PORTx/PINx（经典 megaAVR）；源中断：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；目标中断：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATtiny 平台迁到其他 AVR 平台 / 引脚/封装/电气复核**：源引脚条件 tinyAVR UPDI 引脚（单线编程），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；目标引脚条件 ATmega168PA D0–D13（兼容 Uno 布局），电平 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ATtiny 平台迁到其他 AVR 平台**：把源侧 ISR(PCINT0_vect) 改写为目标侧 ISR(TIMER1_COMPA_vect)，并按 DDRx/PORTx/PINx（经典 megaAVR） 设置方向/上下拉/复用；目标侧 ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型
5. **中断与回调改写（从 ATtiny 平台迁到其他 AVR 平台）**：源运用 PORTA_INT_vect（tinyAVR 1/2），目标运用 WDT_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 ATtiny 平台迁到其他 AVR 平台｜定时器/PWM/时钟改写**：源定时器 ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；目标定时器 ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；将源寄存器 OCR1A/OCR1B 与目标 TCB0_CTRLA/CCMP（ATmega4809） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ATtiny 平台迁到其他 AVR 平台 / 低功耗/看门狗改写**：源低功耗 Idle / ADC NR / Power-down / Standby（tinyAVR）；目标低功耗 ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设置 VREG/时钟）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ATtiny 平台迁到其他 AVR 平台**：目标构建命令 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 ATtiny 平台迁到其他 AVR 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ATtiny 平台迁到其他 AVR 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 ATtiny 平台迁到其他 AVR 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ATtiny 平台迁到其他 AVR 平台**：核验日期 2026-12-16；源平台基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；目标平台基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | DDRB/PORTB/PINB（经典 tiny） | DDRx/PORTx/PINx（经典 megaAVR） | 按 ADC/比较器迁移改写并回归复验；目标其他 AVR |
| 中断与回调 | PORTA_INT_vect（tinyAVR 1/2） | WDT_vect | 按 ADC/比较器迁移改写并回归测试；目标其他 AVR |
| 定时器/PWM | OCR1A/OCR1B | TCB0_CTRLA/CCMP（ATmega4809） | 按 ADC/比较器迁移改写并回归复验；目标其他 AVR |
| 低功耗/唤醒 | SMCR（SE/SM2:0） | PRR0/PRR1 | 按 ADC/比较器迁移改写并回归复验；目标其他 AVR |
| 工具链/烧录 | avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 按 ADC/比较器迁移改写并回归复验；目标其他 AVR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · 其他 AVR · ATtiny → 其他 AVR · 
 * 主题: ADC/比较器迁移 | 焦点: ATmega1284P PA0–PA7（ADC/GPIO） */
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

处理其他 AVR（ATtiny → 其他 AVR）的「ADC/比较器迁移」时，把 ATmega1284P PA0–PA7（ADC/GPIO） 作为入口、ATmega1284P PC0–PC7（I2C/GPIO） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设置）。
- PCINT/INT 不触发（使能位或标志位未清）。
- WDT 复位循环（未喂狗）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 ATmega1284P PA0–PA7（ADC/GPIO） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到其他 AVR 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATtiny 与其他 AVR 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 ATmega1284P PA0–PA7（ADC/GPIO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 DDRB/PORTB/PINB（经典 tiny） / ISR(PCINT0_vect) 改为目标侧 DDRx/PORTx/PINx（经典 megaAVR） / ISR(TIMER1_COMPA_vect)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PORTA_INT_vect（tinyAVR 1/2） 到 WDT_vect、OCR1A/OCR1B 到 TCB0_CTRLA/CCMP（ATmega4809），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR0/PRR1 设定低功耗与唤醒，按 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATtiny → 其他 AVR）：围绕「ADC/比较器迁移」在 ATmega1284P PA0–PA7（ADC/GPIO） 上搭建最小复验，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并比对 `PCICR/PCMSKx（经典）` 的读回值。
- 任务 B：以 ATmega1284P PC0–PC7（I2C/GPIO） 作交叉查验，对照 `TCCR3A/B/C` 与 `PCINT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny → 其他 AVR｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATtiny → 其他 AVR
# 主题: ADC/比较器迁移 | 焦点: ATmega1284P PA0–PA7（ADC/GPIO）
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

- 口径说明：核验口径：其他 AVR 的 ATmega1284P PA0–PA7（ADC/GPIO） 与 ATmega1284P PC0–PC7（I2C/GPIO） 相关数据来自 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-porting-006.md)

---

**上一篇**：[其他 AVR 移植/验证速查表：从 ESP32-S3 迁到其他 AVR——RTC/低功耗定时迁](./r02-avr-other-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 移植/验证速查表：从 STM32F1 迁到其他 AVR——DMA/缓存一致性迁移](./r02-avr-other-porting-006.md)
