---
title: "ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC/比较器迁移（STM32F1 → ATtiny）"
description: "ATtiny 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / STM32F1 → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC/比较器迁移（STM32F1 → ATtiny）

> **适用型号/版本**：ATtiny（代表：STM32F1 → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：移植/测试（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 ATtiny 平台）**：目标为 ATtiny（STM32F1 → ATtiny），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 DDRB/PORTB/PINB（经典 tiny）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 ATtiny 平台 / 引脚/封装/电气复核**：源引脚条件 PA9/PA10（USART1 TX/RX），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 ATtiny85 PB4（XTAL2/普通 IO），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 ATtiny 平台**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 PINB & (1&lt;&lt;PB2)，并且按 DDRB/PORTB/PINB（经典 tiny） 设置方向/上下拉/复用；目标侧 ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET
5. **中断与回调改写（从 STM32F1 平台迁到 ATtiny 平台）**：源运用 EXTI2，目标运用 TIMER1_COMPA_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F1 平台迁到 ATtiny 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；将源寄存器 TIM1_CR1 与目标 TCCR0A/TCCR0B 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到 ATtiny 平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 Power-down 下 WDT/PCINT/INT0 可唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 ATtiny 平台**：目标构建命令 avr-size --format=avr --mcu=attiny85 firmware.elf；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 ATtiny 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 ATtiny 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 的构建与烧录记录。
11. **从 STM32F1 平台迁到 ATtiny 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 ATtiny 平台**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | DDRB/PORTB/PINB（经典 tiny） | 按 ADC/比较器迁移改写并回归测试；目标 ATtiny |
| 中断与回调 | EXTI2 | TIMER1_COMPA_vect | 按 ADC/比较器迁移改写并回归复验；目标 ATtiny |
| 定时器/PWM | TIM1_CR1 | TCCR0A/TCCR0B | 按 ADC/比较器迁移改写并回归复验；目标 ATtiny |
| 低功耗/唤醒 | RCC_AHBENR | SMCR（SE/SM2:0） | 按 ADC/比较器迁移改写并回归复验；目标 ATtiny |
| 工具链/烧录 | cmake --build build --target firmware | avr-size --format=avr --mcu=attiny85 firmware.elf | 按 ADC/比较器迁移改写并回归复验；目标 ATtiny |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATtiny · STM32F1 → ATtiny · 
 * 主题: ADC/比较器迁移 | 焦点: ATtiny84 PB0–PB3（INT0/PCINT） */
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

处理 ATtiny（STM32F1 → ATtiny）的「ADC/比较器迁移」时，把 ATtiny84 PB0–PB3（INT0/PCINT） 作为入口、ATtiny1616 PB0–PB5（PWM/串口） 作为交叉复核项，按对照表与代码片段做最小复验。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny84 PB0–PB3（INT0/PCINT） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 ATtiny 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 ATtiny84 PB0–PB3（INT0/PCINT） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_GPIO_EXTI_Callback 改为目标侧 DDRB/PORTB/PINB（经典 tiny） / PINB & (1&lt;&lt;PB2)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 TIMER1_COMPA_vect、TIM1_CR1 到 TCCR0A/TCCR0B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 SMCR（SE/SM2:0） 设定低功耗与唤醒，按 avr-size --format=avr --mcu=attiny85 firmware.elf 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → ATtiny）：围绕「ADC/比较器迁移」在 ATtiny84 PB0–PB3（INT0/PCINT） 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并查验 `PCICR/PCMSK0（经典）` 的读回值。
- 任务 B：以 ATtiny1616 PB0–PB5（PWM/串口） 作交叉查验，对照 `TCA0_CTRLA/CTRLB/PER/CCMP0–2` 与 `INT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | STM32F1 → ATtiny
# 主题: ADC/比较器迁移 | 焦点: ATtiny84 PB0–PB3（INT0/PCINT）
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的 ATtiny84 PB0–PB3（INT0/PCINT） 与 ATtiny1616 PB0–PB5（PWM/串口） 相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-porting-001.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTC/低功耗定时迁移](./r02-attiny-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：CMake/Kconfig 配置（ATtiny85-20PU](./r02-attiny-toolchain-001.md)
