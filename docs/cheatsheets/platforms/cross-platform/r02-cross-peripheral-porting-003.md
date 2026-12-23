---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——调试引脚与烧录接口迁移（STM32F1 ↔ ATtiny）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——调试引脚与烧录接口迁移（STM32F1 ↔ ATtiny）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台 / 迁移范围与版本基线**：目标为 ATtiny（STM32F1 ↔ ATtiny），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F1 平台迁到 ATtiny 平台**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 PCICR/PCMSK0（经典）；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 STM32F1 平台迁到 ATtiny 平台）**：源引脚条件 PB0/PB1（TIM3_CH3/CH4，ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 ATtiny84 PA0–PA7（ADC/普通 IO），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 ATtiny 平台｜GPIO 初始化改写**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 MCUCR |= (1&lt;&lt;ISC01)，并且按 PCICR/PCMSK0（经典） 设置方向/上下拉/复用；目标侧 ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET
5. **从 STM32F1 平台迁到 ATtiny 平台 / 中断与回调改写**：源运用 EXTI4，目标运用 TIMER0_COMPA_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写 · 从 STM32F1 平台迁到 ATtiny 平台**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；将源寄存器 TIM1_ARR 与目标 TCNT0 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F1 平台迁到 ATtiny 平台）**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗 Idle / ADC NR / Power-down / Standby（tinyAVR）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建改写**：目标构建命令 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F1 平台迁到 ATtiny 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 STM32F1 平台迁到 ATtiny 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F1 平台迁到 ATtiny 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | PCICR/PCMSK0（经典） | 按调试引脚与烧录接口迁移改写并回归测试；目标 ATtiny |
| 中断与回调 | EXTI4 | TIMER0_COMPA_vect | 按调试引脚与烧录接口迁移改写并回归复验；目标 ATtiny |
| 定时器/PWM | TIM1_ARR | TCNT0 | 按调试引脚与烧录接口迁移改写并回归复验；目标 ATtiny |
| 低功耗/唤醒 | PWR_CSR | PRR（PRTIM0/PRTIM1/PRADC/PRUSI） | 按调试引脚与烧录接口迁移改写并回归测试；目标 ATtiny |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按调试引脚与烧录接口迁移改写并回归复验；目标 ATtiny |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ ATtiny · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: PC13（LED/侵入检测，驱动弱） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · STM32F1 ↔ ATtiny · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: PC13（LED/侵入检测，驱动弱） */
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

围绕 STM32F1 ↔ ATtiny 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 PC13（LED/侵入检测，驱动弱），再对照 PD0/PD1（HSE 晶振，部分封装） 与下方表格完成设定复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设定错）。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 ATtiny 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC13（LED/侵入检测，驱动弱） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_NVIC_EnableIRQ 改为目标侧 PCICR/PCMSK0（经典） / MCUCR |= (1&lt;&lt;ISC01)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 TIMER0_COMPA_vect、TIM1_ARR 到 TCNT0，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/PRTIM1/PRADC/PRUSI） 设置低功耗与唤醒，按 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ ATtiny）：围绕「调试引脚与烧录接口迁移」在 PC13（LED/侵入检测，驱动弱） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 PD0/PD1（HSE 晶振，部分封装） 作交叉排查，对照 `TIM1_CR1` 与 `ADC_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 调试引脚与烧录接口迁移 | 焦点: PC13（LED/侵入检测，驱动弱）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 PC13（LED/侵入检测，驱动弱）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-porting-004.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM3](./r02-cross-peripheral-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1](./r02-cross-peripheral-porting-004.md)
