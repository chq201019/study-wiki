---
title: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——调试引脚与烧录接口迁移（ATtiny → ATmega328P）"
description: "ATmega328P 移植/验证速查表：调试引脚与烧录接口迁移；适用 ATtiny → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATtiny → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——调试引脚与烧录接口迁移（ATtiny → ATmega328P）

> **适用型号/版本**：ATmega328P（代表：ATtiny → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATtiny 平台迁到 ATmega328P 平台 / 迁移范围与版本基线**：目标为 ATmega328P（ATtiny → ATmega328P），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ATtiny（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 ATtiny 平台迁到 ATmega328P 平台**：源 GPIO 模型 GPR/GPIOR 中断标志与控制（tinyAVR）；目标 GPIO 模型 EIFR；源中断：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；目标中断：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 ATtiny 平台迁到 ATmega328P 平台）**：源引脚条件 ATtiny1616 PB0–PB5（PWM/串口），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；目标引脚条件 D9（PB1/OC1A/PWM），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ATtiny 平台迁到 ATmega328P 平台｜GPIO 初始化改写**：把源侧 ISR(PCINT0_vect) 改写为目标侧 set_sleep_mode(SLEEP_MODE_PWR_DOWN)，并且按 EIFR 设定方向/上下拉/复用；目标侧写 PINx 的 1 可翻转相应 PORTx 位
5. **从 ATtiny 平台迁到 ATmega328P 平台 / 中断与回调改写**：源使用 INT0_vect，目标使用 INT0_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写 · 从 ATtiny 平台迁到 ATmega328P 平台**：源定时器 tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；目标定时器另有看门狗定时器 WDT；将源寄存器 TCB0_CTRLA/CCMP（tinyAVR） 与目标 TCCR0A/TCCR0B 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 ATtiny 平台迁到 ATmega328P 平台）**：源低功耗 Power-down 下 WDT/PCINT/INT0 可唤醒；目标低功耗 Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ATtiny 平台迁到 ATmega328P 平台｜工具链/构建改写**：目标构建命令 avr-objdump -d firmware.elf | grep -A15 __vector_1；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avr-objdump -d firmware.elf | grep -A12 __vector_1）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 ATtiny 平台迁到 ATmega328P 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 ATtiny 平台迁到 ATmega328P 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的构建与烧录记录。
11. **易错边界与回滚（从 ATtiny 平台迁到 ATmega328P 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ATtiny 平台迁到 ATmega328P 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；目标平台基于 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPR/GPIOR 中断标志与控制（tinyAVR） | EIFR | 按调试引脚与烧录接口迁移改写并回归测试；目标 ATmega328P |
| 中断与回调 | INT0_vect | INT0_vect | 按调试引脚与烧录接口迁移改写并回归测试；目标 ATmega328P |
| 定时器/PWM | TCB0_CTRLA/CCMP（tinyAVR） | TCCR0A/TCCR0B | 按调试引脚与烧录接口迁移改写并回归复验；目标 ATmega328P |
| 低功耗/唤醒 | GIMSK/GIFR/PCMSK（经典） | EIMSK/EICRA/PCICR | 按调试引脚与烧录接口迁移改写并回归测试；目标 ATmega328P |
| 工具链/烧录 | avr-objdump -d firmware.elf / grep -A12 __vector_1 | avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 ATmega328P |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATmega328P · ATtiny → ATmega328P · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: D8（PB0/ICP1） */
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

围绕 ATmega328P 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 D8（PB0/ICP1），再对照 D10（PB2/OC1B/SS） 与下方表格完成设定复核。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F。
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATtiny 与 ATmega328P 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 D8（PB0/ICP1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPR/GPIOR 中断标志与控制（tinyAVR） / ISR(PCINT0_vect) 改为目标侧 EIFR / set_sleep_mode(SLEEP_MODE_PWR_DOWN)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 INT0_vect 到 INT0_vect、TCB0_CTRLA/CCMP（tinyAVR） 到 TCCR0A/TCCR0B，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 EIMSK/EICRA/PCICR 设定低功耗与唤醒，按 avr-objdump -d firmware.elf | grep -A15 __vector_1 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATtiny → ATmega328P）：围绕「调试引脚与烧录接口迁移」在 D8（PB0/ICP1） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `EIMSK` 的读回值。
- 任务 B：以 D10（PB2/OC1B/SS） 作交叉查验，对照 `TIMSK1` 与 `TIMER0_OVF_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PCINT 不触发（PCICR/PCMSKx 未设置）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATtiny → ATmega328P
# 主题: 调试引脚与烧录接口迁移 | 焦点: D8（PB0/ICP1）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 D8（PB0/ICP1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-porting-004.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P—](./r02-atmega328p-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P—](./r02-atmega328p-porting-004.md)
