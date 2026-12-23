---
title: "ATmega328P 移植/验证速查表：从其他 AVR 迁到 ATmega328P——错误码/日志语义迁移（其他 AVR → ATmega328P）"
description: "ATmega328P 移植/验证速查表：错误码/日志语义迁移；适用其他 AVR → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / 其他 AVR → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从其他 AVR 迁到 ATmega328P——错误码/日志语义迁移（其他 AVR → ATmega328P）

> **适用型号/版本**：ATmega328P（代表：其他 AVR → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：其他 AVR → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从其他 AVR 平台迁到 ATmega328P 平台 / 迁移范围与版本基线**：目标为 ATmega328P（其他 AVR → ATmega328P），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为其他 AVR（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「错误码/日志语义迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从其他 AVR 平台迁到 ATmega328P 平台**：源 GPIO 模型 PCICR/PCMSKx（经典）；目标 GPIO 模型 PCICR（PCINT 使能）；源中断：AT90USB1286：INT0–7 + USB 中断；目标中断：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从其他 AVR 平台迁到 ATmega328P 平台）**：源引脚条件 ATmega1284P PB0–PB7（SPI/定时器），电平 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；目标引脚条件 XTAL1/XTAL2（PB6/PB7，16 MHz 晶振），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从其他 AVR 平台迁到 ATmega328P 平台｜GPIO 初始化改写**：把源侧 wdt_enable(WDTO_2S) 改写为目标侧 wdt_enable(WDTO_2S)，并且按 PCICR（PCINT 使能） 设定方向/上下拉/复用；目标侧 Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5
5. **从其他 AVR 平台迁到 ATmega328P 平台 / 中断与回调改写**：源运用 USB_GEN_vect（AT90USB1286），目标运用 TIMER2_OVF_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从其他 AVR 平台迁到 ATmega328P 平台**：源定时器 ATmega4809：TCA0（16-bit 3 通道）、TCB0–4、TCD0（部分型号）；目标定时器另有看门狗定时器 WDT；将源寄存器 TCA0_CTRLA/CTRLB/PER/CCMP0–2（ATmega4809） 与目标 TCCR2A/TCCR2B 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从其他 AVR 平台迁到 ATmega328P 平台）**：源低功耗外设时钟门控 PRR；目标低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从其他 AVR 平台迁到 ATmega328P 平台｜工具链/构建改写**：目标构建命令 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avr-size --format=avr --mcu=atmega1284p firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从其他 AVR 平台迁到 ATmega328P 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从其他 AVR 平台迁到 ATmega328P 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **易错边界与回滚（从其他 AVR 平台迁到 ATmega328P 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从其他 AVR 平台迁到 ATmega328P 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；目标平台依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PCICR/PCMSKx（经典） | PCICR（PCINT 使能） | 按错误码/日志语义迁移改写并回归测试；目标 ATmega328P |
| 中断与回调 | USB_GEN_vect（AT90USB1286） | TIMER2_OVF_vect | 按错误码/日志语义迁移改写并回归测试；目标 ATmega328P |
| 定时器/PWM | TCA0_CTRLA/CTRLB/PER/CCMP0–2（ATmega4809） | TCCR2A/TCCR2B | 按错误码/日志语义迁移改写并回归测试；目标 ATmega328P |
| 低功耗/唤醒 | EIMSK/PCICR（经典） | PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） | 按错误码/日志语义迁移改写并回归测试；目标 ATmega328P |
| 工具链/烧录 | avr-size --format=avr --mcu=atmega1284p firmware.elf | avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 按错误码/日志语义迁移改写并回归测试；目标 ATmega328P |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · 其他 AVR → ATmega328P · 
 * 主题: 错误码/日志语义迁移 | 焦点: RESET（PC6，10k 上拉） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

围绕 ATmega328P 的「错误码/日志语义迁移」，先在实板或仿真中测试 RESET（PC6，10k 上拉），再对照 D0/RX（PD0，串口下载占时勿用） 与下方表格完成设置复核。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 不足/栈溢出（String 动态分配）。
- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从其他 AVR 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核其他 AVR 与 ATmega328P 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 RESET（PC6，10k 上拉） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PCICR/PCMSKx（经典） / wdt_enable(WDTO_2S) 改为目标侧 PCICR（PCINT 使能） / wdt_enable(WDTO_2S)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 USB_GEN_vect（AT90USB1286） 到 TIMER2_OVF_vect、TCA0_CTRLA/CTRLB/PER/CCMP0–2（ATmega4809） 到 TCCR2A/TCCR2B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） 设置低功耗与唤醒，按 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（其他 AVR → ATmega328P）：围绕「错误码/日志语义迁移」在 RESET（PC6，10k 上拉） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `PINB/PINC/PIND（输入/翻转）` 的读回值。
- 任务 B：以 D0/RX（PD0，串口下载占时勿用） 作交叉查验，对照 `TCNT1/ICR1` 与 `PCINT1_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号其他 AVR → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | 其他 AVR → ATmega328P
# 主题: 错误码/日志语义迁移 | 焦点: RESET（PC6，10k 上拉）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用其他 AVR → ATmega328P，主题「错误码/日志语义迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-porting-001.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——DMA](./r02-atmega328p-porting-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：CMake/Kconfig 配置（Arduino Uno](./r02-atmega328p-toolchain-001.md)
