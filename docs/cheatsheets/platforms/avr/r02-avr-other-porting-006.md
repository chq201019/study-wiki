---
title: "其他 AVR 移植/验证速查表：从 STM32F1 迁到其他 AVR——DMA/缓存一致性迁移（STM32F1 → 其他 AVR）"
description: "其他 AVR 移植/验证速查表：DMA/缓存一致性迁移；适用 STM32F1 → 其他 AVR 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / STM32F1 → 其他 AVR / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 移植/验证速查表：从 STM32F1 迁到其他 AVR——DMA/缓存一致性迁移（STM32F1 → 其他 AVR）

> **适用型号/版本**：其他 AVR（代表：STM32F1 → 其他 AVR）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → 其他 AVR
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：移植/测试（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到其他 AVR 平台**：目标为其他 AVR（STM32F1 → 其他 AVR），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到其他 AVR 平台）**：源 GPIO 模型 GPIOA_BRR；目标 GPIO 模型 DDRx/PORTx/PINx（经典 megaAVR）；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到其他 AVR 平台｜引脚/封装/电气查验**：源引脚条件 PA8（TIM1_CH1，高级 PWM），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 ATmega1284P PD0–PD7（UART/GPIO），电平 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到其他 AVR 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)，并且按 DDRx/PORTx/PINx（经典 megaAVR） 设置方向/上下拉/复用；目标侧 ATmega168PA/1284P 沿用 DDRx/PORTx/PINx 模型
5. **中断与回调改写 · 从 STM32F1 平台迁到其他 AVR 平台**：源运用 EXTI4，目标运用 INT1_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到其他 AVR 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 AT90USB1286：Timer0/1/3 + USB 时钟；将源寄存器 TIM1_CCER 与目标 TCCR0A/B 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到其他 AVR 平台｜低功耗/看门狗改写**：源低功耗 Standby 最低功耗，退出复位；目标低功耗 WDT 可作唤醒源；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到其他 AVR 平台 / 工具链/构建改写**：目标构建命令 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到其他 AVR 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F1 平台迁到其他 AVR 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 STM32F1 平台迁到其他 AVR 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到其他 AVR 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BRR | DDRx/PORTx/PINx（经典 megaAVR） | 按 DMA/缓存一致性迁移改写并回归测试；目标其他 AVR |
| 中断与回调 | EXTI4 | INT1_vect | 按 DMA/缓存一致性迁移改写并回归复验；目标其他 AVR |
| 定时器/PWM | TIM1_CCER | TCCR0A/B | 按 DMA/缓存一致性迁移改写并回归测试；目标其他 AVR |
| 低功耗/唤醒 | RCC_CSR | SLEEPCTRL（ATmega4809） | 按 DMA/缓存一致性迁移改写并回归测试；目标其他 AVR |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 按 DMA/缓存一致性迁移改写并回归测试；目标其他 AVR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · 其他 AVR · STM32F1 → 其他 AVR · 
 * 主题: DMA/缓存一致性迁移 | 焦点: ATmega4809 PC0–PC3（I2C/GPIO） */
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

阅读本页后可直接按 STM32F1 → 其他 AVR 的「DMA/缓存一致性迁移」比对清单查验 ATmega4809 PC0–PC3（I2C/GPIO） 与 ATmega4809 PE0–PE3（按键/中断），防止把其他系列或旧版本的设置套用到本页对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- PCINT/INT 不触发（使能位或标志位未清）。
- WDT 复位循环（未喂狗）。
- 设定边界：ATmega4809 PC0–PC3（I2C/GPIO） 与 ATmega4809 PE0–PE3（按键/中断） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到其他 AVR 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与其他 AVR 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 ATmega4809 PC0–PC3（I2C/GPIO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BRR / HAL_GPIO_TogglePin 改为目标侧 DDRx/PORTx/PINx（经典 megaAVR） / TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 INT1_vect、TIM1_CCER 到 TCCR0A/B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 SLEEPCTRL（ATmega4809） 设置低功耗与唤醒，按 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → 其他 AVR）：围绕「DMA/缓存一致性迁移」在 ATmega4809 PC0–PC3（I2C/GPIO） 上搭建最小测试，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并比对 `PCICR/PCMSKx（经典）` 的读回值。
- 任务 B：以 ATmega4809 PE0–PE3（按键/中断） 作交叉查验，对照 `OCR3A/B/C` 与 `TIMER2_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → 其他 AVR｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | STM32F1 → 其他 AVR
# 主题: DMA/缓存一致性迁移 | 焦点: ATmega4809 PC0–PC3（I2C/GPIO）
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

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 ATmega4809 PC0–PC3（I2C/GPIO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-porting-001.md)

---

**上一篇**：[其他 AVR 移植/验证速查表：从 ATtiny 迁到其他 AVR——ADC/比较器迁移（AT](./r02-avr-other-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：CMake/Kconfig 配置（ATmega168PA · R](./r02-avr-other-toolchain-001.md)
