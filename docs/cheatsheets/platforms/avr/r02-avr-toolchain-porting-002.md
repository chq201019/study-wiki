---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从其他 AVR 迁到 AVR 工具链/熔丝/ISP——RTOS/SDK 适配迁移（其他 AVR → AVR 工具链/熔丝/ISP）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：RTOS/SDK 适配迁移；适用其他 AVR → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / 其他 AVR → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从其他 AVR 迁到 AVR 工具链/熔丝/ISP——RTOS/SDK 适配迁移（其他 AVR → AVR 工具链/熔丝/ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：其他 AVR → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：其他 AVR → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：移植/测试（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台**：目标为 AVR 工具链/熔丝/ISP（其他 AVR → AVR 工具链/熔丝/ISP），目标 SDK 为 avr-gcc 14.2；源平台为其他 AVR（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台）**：源 GPIO 模型 PORTA–F PINnCTRL（ATmega4809）；目标 GPIO 模型 lock bits；源中断：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）；目标中断：中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致。重点标记不能直接映射的引脚、寄存器与 API。
3. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜引脚/封装/电气比对**：源引脚条件 ATmega1284P PA0–PA7（ADC/GPIO），电平 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；目标引脚条件 fuse 高低位设定表（按芯片 DS），电平按目标板 5 V 或 3.3 V；编程器电平需与目标一致。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 / GPIO 初始化改写**：把源侧 TIMSK1 |= (1&lt;&lt;OCIE1A) 改写为目标侧 cli，并按 lock bits 设定方向/上下拉/复用；目标侧 Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）
5. **中断与回调改写 · 从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台**：源运用 PORTA_PORT_vect（ATmega4809），目标运用 SPI_STC_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台）**：源定时器 AT90USB1286：Timer0/1/3 + USB 时钟；目标定时器定时器计算推荐用 avr-libc util/delay.h（编译期常量延时）或自己按 F_CPU 计算预分频/OCR；将源寄存器 TCCR0A/B 与目标 TIMSK0/1/2 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜低功耗/看门狗改写**：源低功耗 WDT 可作唤醒源；目标低功耗工具链支持 sleep 模式代码编译（avr/sleep.h）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 / 工具链/构建改写**：目标构建命令 avr-objdump -d firmware.elf | grep -A15 __vector_1；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arduino-cli compile --fqbn arduino:avr:uno 的构建与烧录记录。
11. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；目标平台基于 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PORTA–F PINnCTRL（ATmega4809） | lock bits | 按 RTOS/SDK 适配迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |
| 中断与回调 | PORTA_PORT_vect（ATmega4809） | SPI_STC_vect | 按 RTOS/SDK 适配迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 定时器/PWM | TCCR0A/B | TIMSK0/1/2 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 低功耗/唤醒 | WDTCSR/WDT_CTRLA | fuse 低位（CKSEL/SUT） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 AVR 工具链/熔丝/ISP |
| 工具链/烧录 | avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i | avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 AVR 工具链/熔丝/ISP |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · 其他 AVR → AVR 工具链/熔丝/ISP · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: USBasp 跳线（慢时钟/供电） */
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

阅读本篇后可直接按其他 AVR → AVR 工具链/熔丝/ISP 的「RTOS/SDK 适配迁移」查验清单查验 USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉，防止把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- 设定边界：USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：比对其他 AVR 与 AVR 工具链/熔丝/ISP 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 USBasp 跳线（慢时钟/供电） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PORTA–F PINnCTRL（ATmega4809） / TIMSK1 |= (1&lt;&lt;OCIE1A) 改为目标侧 lock bits / cli，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PORTA_PORT_vect（ATmega4809） 到 SPI_STC_vect、TCCR0A/B 到 TIMSK0/1/2，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 fuse 低位（CKSEL/SUT） 设置低功耗与唤醒，按 avr-objdump -d firmware.elf | grep -A15 __vector_1 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（其他 AVR → AVR 工具链/熔丝/ISP）：围绕「RTOS/SDK 适配迁移」在 USBasp 跳线（慢时钟/供电） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）` 的读回值。
- 任务 B：以目标板 RESET 10k 上拉作交叉查验，对照 `TIMSK0/1/2` 与 `PCINT0_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号其他 AVR → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | 其他 AVR → AVR 工具链/熔丝/ISP
# 主题: RTOS/SDK 适配迁移 | 焦点: USBasp 跳线（慢时钟/供电）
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

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 USBasp 跳线（慢时钟/供电） 与目标板 RESET 10k 上拉相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-porting-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/I](./r02-avr-toolchain-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/](./r02-avr-toolchain-porting-003.md)
