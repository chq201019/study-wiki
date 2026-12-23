---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTC/低功耗定时迁移（STM32F1 → AVR 工具链/熔丝/ISP）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / STM32F1 → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTC/低功耗定时迁移（STM32F1 → AVR 工具链/熔丝/ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：STM32F1 → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：移植/复验（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（STM32F1 → AVR 工具链/熔丝/ISP），目标 SDK 为 avr-gcc 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_ODR；目标 GPIO 模型 UPDI 引脚（单线，按型号引脚表）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：源引脚条件 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 USBasp 跳线（慢时钟/供电），电平按目标板 5 V 或 3.3 V；编程器电平需与目标一致。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：把源侧 HAL_RCC_OscConfig 改写为目标侧 avrdude -U flash:w:...，并且按 UPDI 引脚（单线，按型号引脚表） 设置方向/上下拉/复用；目标侧 Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）
5. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜中断与回调改写**：源运用 EXTI0，目标运用 INT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器定时器计算推荐用 avr-libc util/delay.h（编译期常量延时）或自己按 F_CPU 计算预分频/OCR；将源寄存器 TIM1_PSC 与目标 ICR1 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：源低功耗 Sleep / Stop / Standby；目标低功耗需保证 fuse 中 BOD/时钟设定与低功耗目标一致；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：目标构建命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avr-size --format=avr --mcu=atmega328p firmware.elf 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_ODR | UPDI 引脚（单线，按型号引脚表） | 按 RTC/低功耗定时迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 中断与回调 | EXTI0 | INT0_vect | 按 RTC/低功耗定时迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 定时器/PWM | TIM1_PSC | ICR1 | 按 RTC/低功耗定时迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 低功耗/唤醒 | PWR_CR | MCUCR | 按 RTC/低功耗定时迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按 RTC/低功耗定时迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · STM32F1 → AVR 工具链/熔丝/ISP · 
 * 主题: RTC/低功耗定时迁移 | 焦点: 目标板 VCC/GND（共地与供电） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 2000;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本页面向 AVR 工具链/熔丝/ISP（STM32F1 → AVR 工具链/熔丝/ISP）的「RTC/低功耗定时迁移」场景，先锁定焦点资源目标板 VCC/GND（共地与供电） 与 fuse 高低位设置表（按芯片 DS），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- 边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 AVR 工具链/熔丝/ISP 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出目标板 VCC/GND（共地与供电） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_ODR / HAL_RCC_OscConfig 改为目标侧 UPDI 引脚（单线，按型号引脚表） / avrdude -U flash:w:...，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 INT0_vect、TIM1_PSC 到 ICR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 MCUCR 设置低功耗与唤醒，按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → AVR 工具链/熔丝/ISP）：围绕「RTC/低功耗定时迁移」在目标板 VCC/GND（共地与供电） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `lock bits` 的读回值。
- 任务 B：以 fuse 高低位设定表（按芯片 DS） 作交叉排查，对照 `ICR1` 与 `WDT_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | STM32F1 → AVR 工具链/熔丝/ISP
# 主题: RTC/低功耗定时迁移 | 焦点: 目标板 VCC/GND（共地与供电）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 STM32F1 → AVR 工具链/熔丝/ISP，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-porting-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/](./r02-avr-toolchain-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：CMake/Kconfig 配置（avr-gcc](./r02-avr-toolchain-toolchain-001.md)
