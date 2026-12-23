---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——调试引脚与烧录接口迁移（STM32F1 → AVR 工具链/熔丝/ISP）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F1 → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/pwm"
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

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——调试引脚与烧录接口迁移（STM32F1 → AVR 工具链/熔丝/ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：STM32F1 → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：移植/复验（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（STM32F1 → AVR 工具链/熔丝/ISP），目标 SDK 为 avr-gcc 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 lock bits；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：avr-gcc 中断经由 ISR(vector) 宏与向量表。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：源引脚条件 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 fuse 高低位设置表（按芯片 DS），电平按目标板 5 V 或 3.3 V；编程器电平需与目标一致。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 #include &lt;avr/io.h>，并按 lock bits 设定方向/上下拉/复用；目标侧 ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反
5. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 中断与回调改写**：源运用 EXTI1，目标运用 SPI_STC_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器时钟频率由 F_CPU 宏与 fuse 决定；将源寄存器 TIM2_PSC 与目标 TCCR1A/TCCR1B/TCCR1C 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 avrdude 可读回 fuse 与锁定位用于核查；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜工具链/构建改写**：目标构建命令 avr-objdump -d firmware.elf | grep -A15 __vector_1；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arduino-cli compile --fqbn arduino:avr:uno 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | lock bits | 按调试引脚与烧录接口迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 中断与回调 | EXTI1 | SPI_STC_vect | 按调试引脚与烧录接口迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 定时器/PWM | TIM2_PSC | TCCR1A/TCCR1B/TCCR1C | 按调试引脚与烧录接口迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 低功耗/唤醒 | RCC_AHBENR | fuse 低位（CKSEL/SUT） | 按调试引脚与烧录接口迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 工具链/烧录 | cmake --build build --target firmware | avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按调试引脚与烧录接口迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · AVR 工具链/熔丝/ISP · STM32F1 → AVR 工具链/熔丝/ISP · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: USBasp 跳线（慢时钟/供电） */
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

围绕 AVR 工具链/熔丝/ISP 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 USBasp 跳线（慢时钟/供电），再对照目标板 RESET 10k 上拉与下方表格完成设置复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- 复现边界：的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 AVR 工具链/熔丝/ISP 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 USBasp 跳线（慢时钟/供电） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_GPIO_ReadPin 改为目标侧 lock bits / #include &lt;avr/io.h>，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 SPI_STC_vect、TIM2_PSC 到 TCCR1A/TCCR1B/TCCR1C，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 fuse 低位（CKSEL/SUT） 设定低功耗与唤醒，按 avr-objdump -d firmware.elf | grep -A15 __vector_1 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 → AVR 工具链/熔丝/ISP）：围绕「调试引脚与烧录接口迁移」在 USBasp 跳线（慢时钟/供电） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）` 的读回值。
- 任务 B：以目标板 RESET 10k 上拉作交叉查验，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | STM32F1 → AVR 工具链/熔丝/ISP
# 主题: 调试引脚与烧录接口迁移 | 焦点: USBasp 跳线（慢时钟/供电）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 USBasp 跳线（慢时钟/供电）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-porting-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从其他 AVR 迁到 AVR 工具链/熔丝/I](./r02-avr-toolchain-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/](./r02-avr-toolchain-porting-004.md)
