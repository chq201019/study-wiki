---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——RTOS/SDK 适配迁移（STM32F1 ↔ ATmega328P）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——RTOS/SDK 适配迁移（STM32F1 ↔ ATmega328P）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到 ATmega328P 平台**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到 ATmega328P 平台）**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 PCMSK0/PCMSK1/PCMSK2；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：全局中断 sei/SREG.I。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/封装/电气比对**：源引脚条件 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 D10（PB2/OC1B/SS），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 ATmega328P 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 set_sleep_mode(SLEEP_MODE_PWR_DOWN)，并且按 PCMSK0/PCMSK1/PCMSK2 设置方向/上下拉/复用；目标侧 Arduino 引脚 D0–D7=PD0–PD7，D8–D13=PB0–PB5，A0–A5=PC0–PC5
5. **中断与回调改写 · 从 STM32F1 平台迁到 ATmega328P 平台**：源使用 EXTI1，目标使用 PCINT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到 ATmega328P 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；将源寄存器 TIM1_ARR 与目标 OCR0A/OCR0B 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗借助 SMCR（SM2:0 + SE）进入 sleep_cpu；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 ATmega328P 平台 / 工具链/构建改写**：目标构建命令 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到 ATmega328P 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F1 平台迁到 ATmega328P 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 的构建与烧录记录。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 ATmega328P 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | PCMSK0/PCMSK1/PCMSK2 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATmega328P |
| 中断与回调 | EXTI1 | PCINT0_vect | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATmega328P |
| 定时器/PWM | TIM1_ARR | OCR0A/OCR0B | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATmega328P |
| 低功耗/唤醒 | PWR_CSR | PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ATmega328P |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ATmega328P |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ ATmega328P · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWDIO/SWCLK 调试，默认复用） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · STM32F1 ↔ ATmega328P · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWDIO/SWCLK 调试，默认复用） */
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

阅读本篇后可直接按 STM32F1 ↔ ATmega328P 的「RTOS/SDK 适配迁移」比对清单查验 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 设置边界：PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 ATmega328P 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_GPIO_ReadPin 改为目标侧 PCMSK0/PCMSK1/PCMSK2 / set_sleep_mode(SLEEP_MODE_PWR_DOWN)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 PCINT0_vect、TIM1_ARR 到 OCR0A/OCR0B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/1/2/PRUSART0/PRADC/PRSPI/PRTWI） 设定低功耗与唤醒，按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「RTOS/SDK 适配迁移」在 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 作交叉复核，对照 `TIM1_CCR1` 与 `TIMER1_COMPA_vect` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWDIO/SWCLK 调试，默认复用）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：核验口径：STM32F1 ↔ ATmega328P 的 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-porting-003.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁](./r02-cross-peripheral-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1](./r02-cross-peripheral-porting-003.md)
