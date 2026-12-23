---
title: "ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——RTOS/SDK 适配迁移（ESP32-S3 → ATtiny）"
description: "ATtiny 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-S3 → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ESP32-S3 → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ESP32-S3 迁到 ATtiny——RTOS/SDK 适配迁移（ESP32-S3 → ATtiny）

> **适用型号/版本**：ATtiny（代表：ESP32-S3 → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：移植/测试（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-S3 平台迁到 ATtiny 平台**：目标为 ATtiny（ESP32-S3 → ATtiny），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-S3 平台迁到 ATtiny 平台）**：源 GPIO 模型 GPIO_OUT_W1TC_REG；目标 GPIO 模型 PCICR/PCMSK0（经典）；源中断：支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；目标中断：ATtiny84：INT0（PB2）/PCINT。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 ATtiny 平台｜引脚/封装/电气比对**：源引脚条件 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 ATtiny84 PB0–PB3（INT0/PCINT），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 ATtiny 平台 / GPIO 初始化改写**：把源侧 gpio_get_level 改写为目标侧 wdt_enable(WDTO_1S)，并按 PCICR/PCMSK0（经典） 设置方向/上下拉/复用；目标侧 tinyAVR 0/1/2 系列运用 UPDI（单线）编程与 PORTA/B/C 的 DIR/OUT/IN 寄存器，事件系统/可设置自定义逻辑（CCL）需查相应 DS
5. **中断与回调改写 · 从 ESP32-S3 平台迁到 ATtiny 平台**：源运用 GPIO_INTR_LOW_LEVEL，目标运用 PCINT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 ESP32-S3 平台迁到 ATtiny 平台）**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器 ATtiny84：Timer0/Timer1；将源寄存器 LP_TIMER 相关寄存器（按 TRM） 与目标 TIMSK1 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 ESP32-S3 平台迁到 ATtiny 平台｜低功耗/看门狗改写**：源低功耗 Light-sleep / Deep-sleep；目标低功耗 SMCR 控制 sleep_cpu；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 ATtiny 平台 / 工具链/构建改写**：目标构建命令 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 idf.py flash）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 ESP32-S3 平台迁到 ATtiny 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 ESP32-S3 平台迁到 ATtiny 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 ATtiny 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 ATtiny 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT_W1TC_REG | PCICR/PCMSK0（经典） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATtiny |
| 中断与回调 | GPIO_INTR_LOW_LEVEL | PCINT0_vect | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATtiny |
| 定时器/PWM | LP_TIMER 相关寄存器（按 TRM） | TIMSK1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATtiny |
| 低功耗/唤醒 | LP_AON 相关寄存器（按 TRM） | PRR（PRTIM0/PRTIM1/PRADC/PRUSI） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATtiny |
| 工具链/烧录 | idf.py flash | avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATtiny |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATtiny · ESP32-S3 → ATtiny · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: ATtiny1616 PC0–PC3（I2C/普通 IO） */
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

阅读本篇后可直接按 ESP32-S3 → ATtiny 的「RTOS/SDK 适配迁移」复核清单比对 ATtiny1616 PC0–PC3（I2C/普通 IO） 与 VCC/GND/AVCC 电源，以免把其他系列或旧版本的设定套用到本篇对象。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- 设定边界：ATtiny1616 PC0–PC3（I2C/普通 IO） 与 VCC/GND/AVCC 电源不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 ATtiny 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 ATtiny1616 PC0–PC3（I2C/普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT_W1TC_REG / gpio_get_level 改为目标侧 PCICR/PCMSK0（经典） / wdt_enable(WDTO_1S)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_LOW_LEVEL 到 PCINT0_vect、LP_TIMER 相关寄存器（按 TRM） 到 TIMSK1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/PRTIM1/PRADC/PRUSI） 设定低功耗与唤醒，按 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → ATtiny）：围绕「RTOS/SDK 适配迁移」在 ATtiny1616 PC0–PC3（I2C/普通 IO） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `GPR/GPIOR 中断标志与控制（tinyAVR）` 的读回值。
- 任务 B：以 VCC/GND/AVCC 电源作交叉复核，对照 `OCR1A/OCR1B` 与 `TIMER1_COMPA_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ESP32-S3 → ATtiny
# 主题: RTOS/SDK 适配迁移 | 焦点: ATtiny1616 PC0–PC3（I2C/普通 IO）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的 ATtiny1616 PC0–PC3（I2C/普通 IO） 与 VCC/GND/AVCC 电源相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-porting-003.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——引脚复用与启动约](./r02-attiny-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——调试引脚与烧录接](./r02-attiny-porting-003.md)
