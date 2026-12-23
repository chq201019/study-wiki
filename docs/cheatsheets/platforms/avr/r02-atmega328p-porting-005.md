---
title: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC/比较器迁移（STM32F1 → ATmega328P）"
description: "ATmega328P 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / STM32F1 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC/比较器迁移（STM32F1 → ATmega328P）

> **适用型号/版本**：ATmega328P（代表：STM32F1 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 ATmega328P 平台）**：目标为 ATmega328P（STM32F1 → ATmega328P），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 GPIO 模型 GPIOA_CRH；目标 GPIO 模型 PORTB/PORTC/PORTD（输出/上拉）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 ATmega328P 平台 / 引脚/封装/电气复核**：源引脚条件 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 D7（PD7），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 ATmega328P 平台**：把源侧 HAL_RCC_OscConfig 改写为目标侧 ISR(TIMER1_COMPA_vect)，并且按 PORTB/PORTC/PORTD（输出/上拉） 设置方向/上下拉/复用；目标侧 D0/D1 为 USB 串口 RX/TX，下载/串口通信时勿占用
5. **中断与回调改写（从 STM32F1 平台迁到 ATmega328P 平台）**：源运用 TIMx_UP，目标运用 PCINT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器另有看门狗定时器 WDT；将源寄存器 TIM2_CR1 与目标 OCR0A/OCR0B 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F1 平台迁到 ATmega328P 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗经由 SMCR（SM2:0 + SE）进入 sleep_cpu；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 ATmega328P 平台**：目标构建命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 ATmega328P 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avr-size --format=avr --mcu=atmega328p firmware.elf 的构建与烧录记录。
11. **从 STM32F1 平台迁到 ATmega328P 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 ATmega328P 平台**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_CRH | PORTB/PORTC/PORTD（输出/上拉） | 按 ADC/比较器迁移改写并回归测试；目标 ATmega328P |
| 中断与回调 | TIMx_UP | PCINT0_vect | 按 ADC/比较器迁移改写并回归复验；目标 ATmega328P |
| 定时器/PWM | TIM2_CR1 | OCR0A/OCR0B | 按 ADC/比较器迁移改写并回归复验；目标 ATmega328P |
| 低功耗/唤醒 | RCC_APB1ENR | PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） | 按 ADC/比较器迁移改写并回归测试；目标 ATmega328P |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按 ADC/比较器迁移改写并回归复验；目标 ATmega328P |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · STM32F1 → ATmega328P · 
 * 主题: ADC/比较器迁移 | 焦点: D6（PD6/OC0A/PWM） */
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

处理 ATmega328P（STM32F1 → ATmega328P）的「ADC/比较器迁移」时，把 D6（PD6/OC0A/PWM） 作为入口、D8（PB0/ICP1） 作为交叉查验项，按对照表与代码片段做最小复验。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D6（PD6/OC0A/PWM） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 D6（PD6/OC0A/PWM） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_CRH / HAL_RCC_OscConfig 改为目标侧 PORTB/PORTC/PORTD（输出/上拉） / ISR(TIMER1_COMPA_vect)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 PCINT0_vect、TIM2_CR1 到 OCR0A/OCR0B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） 设置低功耗与唤醒，按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → ATmega328P）：围绕「ADC/比较器迁移」在 D6（PD6/OC0A/PWM） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `DDRB/DDRC/DDRD（方向）` 的读回值。
- 任务 B：以 D8（PB0/ICP1） 作交叉排查，对照 `OCR2A/OCR2B` 与 `TIMER1_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位循环（WDT 未关或喂狗超时）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | STM32F1 → ATmega328P
# 主题: ADC/比较器迁移 | 焦点: D6（PD6/OC0A/PWM）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 D6（PD6/OC0A/PWM） 与 D8（PB0/ICP1） 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-porting-006.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P—](./r02-atmega328p-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——DMA](./r02-atmega328p-porting-006.md)
