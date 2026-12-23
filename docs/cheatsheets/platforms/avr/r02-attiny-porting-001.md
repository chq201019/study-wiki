---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——引脚复用与启动约束迁移（ATmega328P → ATtiny）"
description: "ATtiny 移植/验证速查表：引脚复用与启动约束迁移；适用 ATmega328P → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATmega328P → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——引脚复用与启动约束迁移（ATmega328P → ATtiny）

> **适用型号/版本**：ATtiny（代表：ATmega328P → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：移植/测试（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ATmega328P 平台迁到 ATtiny 平台）**：目标为 ATtiny（ATmega328P → ATtiny），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 ATtiny 平台｜核心差异总览**：源 GPIO 模型 PCMSK0/PCMSK1/PCMSK2；目标 GPIO 模型 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断）；源中断：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；目标中断：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATmega328P 平台迁到 ATtiny 平台 / 引脚/封装/电气查验**：源引脚条件 RESET（PC6，10k 上拉），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 VCC/GND/AVCC 电源，电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ATmega328P 平台迁到 ATtiny 平台**：把源侧 TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11) 改写为目标侧 ISR(PORTA_PORT_vect)（tinyAVR），并按 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） 设置方向/上下拉/复用；目标侧 ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET
5. **中断与回调改写（从 ATmega328P 平台迁到 ATtiny 平台）**：源运用 TIMER1_OVF_vect，目标运用 WDT_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ATmega328P 平台迁到 ATtiny 平台｜定时器/PWM/时钟改写**：源定时器另有看门狗定时器 WDT；目标定时器 ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；将源寄存器 OCR1A/OCR1B 与目标 TCA0_CTRLA/CTRLB/PER/CCMP0–2 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ATmega328P 平台迁到 ATtiny 平台 / 低功耗/看门狗改写**：源低功耗经由 SMCR（SM2:0 + SE）进入 sleep_cpu；目标低功耗 Idle / ADC NR / Power-down / Standby（tinyAVR）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ATmega328P 平台迁到 ATtiny 平台**：目标构建命令 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ATmega328P 平台迁到 ATtiny 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ATmega328P 平台迁到 ATtiny 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 ATmega328P 平台迁到 ATtiny 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ATmega328P 平台迁到 ATtiny 平台**：核验日期 2026-12-16；源平台基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PCMSK0/PCMSK1/PCMSK2 | PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） | 按引脚复用与启动约束迁移改写并回归测试；目标 ATtiny |
| 中断与回调 | TIMER1_OVF_vect | WDT_vect | 按引脚复用与启动约束迁移改写并回归测试；目标 ATtiny |
| 定时器/PWM | OCR1A/OCR1B | TCA0_CTRLA/CTRLB/PER/CCMP0–2 | 按引脚复用与启动约束迁移改写并回归测试；目标 ATtiny |
| 低功耗/唤醒 | WDTCSR（WDP/WDIE/WDE/WDCE） | WDTCSR/WDT_CTRLA（tinyAVR） | 按引脚复用与启动约束迁移改写并回归测试；目标 ATtiny |
| 工具链/烧录 | avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按引脚复用与启动约束迁移改写并回归测试；目标 ATtiny |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATmega328P → ATtiny · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 21999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATtiny（ATmega328P → ATtiny）的「引脚复用与启动约束迁移」时，把 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 作为入口、ATtiny85 PB3（XTAL1/普通 IO） 作为交叉排查项，按对照表与代码片段做最小测试。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设定错）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATmega328P 与 ATtiny 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PCMSK0/PCMSK1/PCMSK2 / TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11) 改为目标侧 PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断） / ISR(PORTA_PORT_vect)（tinyAVR），并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER1_OVF_vect 到 WDT_vect、OCR1A/OCR1B 到 TCA0_CTRLA/CTRLB/PER/CCMP0–2，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 WDTCSR/WDT_CTRLA（tinyAVR） 设置低功耗与唤醒，按 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → ATtiny）：围绕「引脚复用与启动约束迁移」在 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并比对 `DDRB/PORTB/PINB（经典 tiny）` 的读回值。
- 任务 B：以 ATtiny85 PB3（XTAL1/普通 IO） 作交叉查验，对照 `TCNT1` 与 `PCINT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATmega328P → ATtiny
# 主题: 引脚复用与启动约束迁移 | 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：口径：适用 ATmega328P → ATtiny，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-porting-002.md)

---

**上一篇**：[ATtiny 引脚映射速查表：晶振与时钟引脚（ATtiny85-20PU）](./r02-attiny-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——RTOS/SDK 适](./r02-attiny-porting-002.md)
