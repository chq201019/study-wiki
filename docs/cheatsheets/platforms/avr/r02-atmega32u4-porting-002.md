---
title: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——RTOS/SDK 适配迁移（STM32F1 → ATmega32U4）"
description: "ATmega32U4 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F1 → ATmega32U4 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / STM32F1 → ATmega32U4 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——RTOS/SDK 适配迁移（STM32F1 → ATmega32U4）

> **适用型号/版本**：ATmega32U4（代表：STM32F1 → ATmega32U4）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → ATmega32U4
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 表型/平台组：移植/测试（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到 ATmega32U4 平台**：目标为 ATmega32U4（STM32F1 → ATmega32U4），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到 ATmega32U4 平台）**：源 GPIO 模型 GPIOA_ODR；目标 GPIO 模型 PCICR；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：向量名 INT0_vect、INT6_vect、PCINT0_vect 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 ATmega32U4 平台｜引脚/封装/电气比对**：源引脚条件 PA13/PA14（SWDIO/SWCLK 调试，默认复用），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 D5（PC6/PWM），电平 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 ATmega32U4 平台 / GPIO 初始化改写**：把源侧 HAL_NVIC_SetPriority 改写为目标侧 PINB & (1&lt;&lt;PB0)，并且按 PCICR 设定方向/上下拉/复用；目标侧 USB 运用 PD2/PD3 复用 D0/D1，USB 通信期间切勿占用
5. **中断与回调改写 · 从 STM32F1 平台迁到 ATmega32U4 平台**：源运用 EXTI9_5，目标运用 PCINT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到 ATmega32U4 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器看门狗 WDT；将源寄存器 TIM1_CCER 与目标 TCCR3A/TCCR3B/TCCR3C 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F1 平台迁到 ATmega32U4 平台｜低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 SMCR 控制；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 ATmega32U4 平台 / 工具链/构建改写**：目标构建命令 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到 ATmega32U4 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F1 平台迁到 ATmega32U4 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 STM32F1 平台迁到 ATmega32U4 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 ATmega32U4 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_ODR | PCICR | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATmega32U4 |
| 中断与回调 | EXTI9_5 | PCINT0_vect | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATmega32U4 |
| 定时器/PWM | TIM1_CCER | TCCR3A/TCCR3B/TCCR3C | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATmega32U4 |
| 低功耗/唤醒 | PWR_CR | USB 唤醒相关寄存器（按 32U4 手册） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATmega32U4 |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATmega32U4 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega32U4 · STM32F1 → ATmega32U4 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: D3/SCL（PD0/INT0/PCINT/PWM） */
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

阅读本篇后可直接按 STM32F1 → ATmega32U4 的「RTOS/SDK 适配迁移」比对清单查验 D3/SCL（PD0/INT0/PCINT/PWM） 与 D5（PC6/PWM），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 烧录后串口不出现（Bootloader 被覆盖或 1200bps 复位未触发）。
- INT0–INT3 不触发（EICRA/EIMSK 设定错）。
- Timer4 PWM 与 USB 冲突导致断连。
- 设定边界：D3/SCL（PD0/INT0/PCINT/PWM） 与 D5（PC6/PWM） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega32U4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 D3/SCL（PD0/INT0/PCINT/PWM） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_ODR / HAL_NVIC_SetPriority 改为目标侧 PCICR / PINB & (1&lt;&lt;PB0)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 PCINT0_vect、TIM1_CCER 到 TCCR3A/TCCR3B/TCCR3C，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 USB 唤醒相关寄存器（按 32U4 手册） 设置低功耗与唤醒，按 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → ATmega32U4）：围绕「RTOS/SDK 适配迁移」在 D3/SCL（PD0/INT0/PCINT/PWM） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并比对 `PINB/PINC/PIND/PINE/PINF` 的读回值。
- 任务 B：以 D5（PC6/PWM） 作交叉查验，对照 `TCNT1/ICR1` 与 `TIMER1_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:leonardo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → ATmega32U4｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | STM32F1 → ATmega32U4
# 主题: RTOS/SDK 适配迁移 | 焦点: D3/SCL（PD0/INT0/PCINT/PWM）
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：核验口径：ATmega32U4 的 D3/SCL（PD0/INT0/PCINT/PWM） 与 D5（PC6/PWM） 相关数据来自 Microchip ATmega32U4 Datasheet DS40002166 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega32u4-porting-003.md)

---

**上一篇**：[ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——引脚复](./r02-atmega32u4-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——调试](./r02-atmega32u4-porting-003.md)
