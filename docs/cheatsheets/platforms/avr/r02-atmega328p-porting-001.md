---
title: "ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——引脚复用与启动约束迁移（ESP32-S3 → ATmega328P）"
description: "ATmega328P 移植/验证速查表：引脚复用与启动约束迁移；适用 ESP32-S3 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ESP32-S3 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——引脚复用与启动约束迁移（ESP32-S3 → ATmega328P）

> **适用型号/版本**：ATmega328P（代表：ESP32-S3 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：移植/复验（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32-S3 平台迁到 ATmega328P 平台）**：目标为 ATmega328P（ESP32-S3 → ATmega328P），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ATmega328P 平台｜核心差异总览**：源 GPIO 模型 GPIO_PINn_REG（INT_ENA/WAKEUP）；目标 GPIO 模型 EICRA；源中断：可设置中断亲和性；目标中断：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 ATmega328P 平台 / 引脚/封装/电气比对**：源引脚条件 GPIO47/GPIO48（按模组与封装比对），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 D5（PD5/OC0B/PWM），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32-S3 平台迁到 ATmega328P 平台**：把源侧 ledc_timer_config 改写为目标侧 TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)，并且按 EICRA 设置方向/上下拉/复用；目标侧 D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用
5. **中断与回调改写（从 ESP32-S3 平台迁到 ATmega328P 平台）**：源运用 TWDT 任务看门狗，目标运用 PCINT2_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ESP32-S3 平台迁到 ATmega328P 平台｜定时器/PWM/时钟改写**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器另有看门狗定时器 WDT；将源寄存器 LP_TIMER 相关寄存器（按 TRM） 与目标 TIFR0 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 ESP32-S3 平台迁到 ATmega328P 平台 / 低功耗/看门狗改写**：源低功耗 Light-sleep / Deep-sleep；目标低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32-S3 平台迁到 ATmega328P 平台**：目标构建命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 esptool.py --chip esp32s3 read_mac）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ESP32-S3 平台迁到 ATmega328P 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-S3 平台迁到 ATmega328P 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arduino-cli compile --fqbn arduino:avr:uno 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 ATmega328P 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32-S3 平台迁到 ATmega328P 平台**：核验日期 2026-12-16；源平台参照 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台参照 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_PINn_REG（INT_ENA/WAKEUP） | EICRA | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega328P |
| 中断与回调 | TWDT 任务看门狗 | PCINT2_vect | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega328P |
| 定时器/PWM | LP_TIMER 相关寄存器（按 TRM） | TIFR0 | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega328P |
| 低功耗/唤醒 | RTC_CNTL_WAKEUP_STATE_REG | SMCR（SE/SM2:0） | 按引脚复用与启动约束迁移改写并回归测试；目标 ATmega328P |
| 工具链/烧录 | esptool.py --chip esp32s3 read_mac | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega328P |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ESP32-S3 → ATmega328P · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: D4（PD4） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega328P（ESP32-S3 → ATmega328P）的「引脚复用与启动约束迁移」时，把 D4（PD4） 作为入口、D6（PD6/OC0A/PWM） 作为交叉查验项，按对照表与代码片段做最小复验。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设定）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D4（PD4） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 ATmega328P 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 D4（PD4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_PINn_REG（INT_ENA/WAKEUP） / ledc_timer_config 改为目标侧 EICRA / TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TWDT 任务看门狗到 PCINT2_vect、LP_TIMER 相关寄存器（按 TRM） 到 TIFR0，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 SMCR（SE/SM2:0） 设置低功耗与唤醒，按 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → ATmega328P）：围绕「引脚复用与启动约束迁移」在 D4（PD4） 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并复核 `PCMSK0/PCMSK1/PCMSK2` 的读回值。
- 任务 B：以 D6（PD6/OC0A/PWM） 作交叉查验，对照 `TCNT0` 与 `TIMER2_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: expected signature for ATmega328P is 1E 95 0F」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ESP32-S3 → ATmega328P
# 主题: 引脚复用与启动约束迁移 | 焦点: D4（PD4）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：口径：适用 ESP32-S3 → ATmega328P，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-porting-002.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：电机驱动/舵机 PWM 引脚（Arduino Nano V](./r02-atmega328p-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P—](./r02-atmega328p-porting-002.md)
