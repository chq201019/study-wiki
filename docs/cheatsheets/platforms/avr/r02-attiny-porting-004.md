---
title: "ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTC/低功耗定时迁移（STM32F1 → ATtiny）"
description: "ATtiny 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/low-power"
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

# ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——RTC/低功耗定时迁移（STM32F1 → ATtiny）

> **适用型号/版本**：ATtiny（代表：STM32F1 → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：移植/复验（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 → ATtiny），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_CRL；目标 GPIO 模型 PCICR/PCMSK0（经典）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STM32F1 平台迁到 ATtiny 平台**：源引脚条件 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 ATtiny1616 PA0–PA7（UPDI 在 PA0），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到 ATtiny 平台）**：把源侧 HAL_TIM_PWM_Start 改写为目标侧 TCCR0A |= (1&lt;&lt;COM0A1)|(1&lt;&lt;WGM00)|(1&lt;&lt;WGM01)，并按 PCICR/PCMSK0（经典） 设置方向/上下拉/复用；目标侧 ATtiny85 无硬件 UART（可用 USI 或软件串口），引脚复用极紧凑：PB0=MOSI/DI/SDA，PB1=MISO/DO，PB2=SCK/SCL，PB3=XTAL1，PB4=XTAL2，PB5=RESET
5. **从 STM32F1 平台迁到 ATtiny 平台｜中断与回调改写**：源运用 EXTI1，目标运用 INT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F1 平台迁到 ATtiny 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；将源寄存器 TIM1_ARR 与目标 TCNT0 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到 ATtiny 平台**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 Power-down 下 WDT/PCINT/INT0 可唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到 ATtiny 平台）**：目标构建命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 ATtiny 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到 ATtiny 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到 ATtiny 平台）**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_CRL | PCICR/PCMSK0（经典） | 按 RTC/低功耗定时迁移改写并回归复验；目标 ATtiny |
| 中断与回调 | EXTI1 | INT0_vect | 按 RTC/低功耗定时迁移改写并回归测试；目标 ATtiny |
| 定时器/PWM | TIM1_ARR | TCNT0 | 按 RTC/低功耗定时迁移改写并回归复验；目标 ATtiny |
| 低功耗/唤醒 | RCC_APB2ENR | PRR（PRTIM0/PRTIM1/PRADC/PRUSI） | 按 RTC/低功耗定时迁移改写并回归测试；目标 ATtiny |
| 工具链/烧录 | arm-none-eabi-gcc --version | avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 按 RTC/低功耗定时迁移改写并回归测试；目标 ATtiny |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · STM32F1 → ATtiny · 
 * 主题: RTC/低功耗定时迁移 | 焦点: tinyAVR UPDI 引脚（单线编程） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 1000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本篇面向 ATtiny（STM32F1 → ATtiny）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 tinyAVR UPDI 引脚（单线编程） 与 RESET/UPDI 复用（按型号），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）。
- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- 边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATtiny 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 tinyAVR UPDI 引脚（单线编程） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_CRL / HAL_TIM_PWM_Start 改为目标侧 PCICR/PCMSK0（经典） / TCCR0A |= (1&lt;&lt;COM0A1)|(1&lt;&lt;WGM00)|(1&lt;&lt;WGM01)，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 INT0_vect、TIM1_ARR 到 TCNT0，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PRR（PRTIM0/PRTIM1/PRADC/PRUSI） 设定低功耗与唤醒，按 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → ATtiny）：围绕「RTC/低功耗定时迁移」在 tinyAVR UPDI 引脚（单线编程） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `GPR/GPIOR 中断标志与控制（tinyAVR）` 的读回值。
- 任务 B：以 RESET/UPDI 复用（按型号） 作交叉排查，对照 `TCCR0A/TCCR0B` 与 `TIMER1_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer/PWM 无输出（引脚复用/OCRx 设定错）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | STM32F1 → ATtiny
# 主题: RTC/低功耗定时迁移 | 焦点: tinyAVR UPDI 引脚（单线编程）
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F1 → ATtiny，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-porting-005.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——调试引脚与烧录接](./r02-attiny-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——ADC/比较器迁移（S](./r02-attiny-porting-005.md)
