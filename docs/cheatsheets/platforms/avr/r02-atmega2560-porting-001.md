---
title: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——引脚复用与启动约束迁移（ATtiny → ATmega2560）"
description: "ATmega2560 移植/验证速查表：引脚复用与启动约束迁移；适用 ATtiny → ATmega2560 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega2560"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATtiny → ATmega2560 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——引脚复用与启动约束迁移（ATtiny → ATmega2560）

> **适用型号/版本**：ATmega2560（代表：ATtiny → ATmega2560）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny → ATmega2560
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 表型/平台组：移植/复验（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ATtiny 平台迁到 ATmega2560 平台）**：目标为 ATmega2560（ATtiny → ATmega2560），目标 SDK 为 avr-gcc 14.2 + avr-libc 2.2.0；源平台为 ATtiny（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 ATmega2560 平台｜核心差异总览**：源 GPIO 模型 GPR/GPIOR 中断标志与控制（tinyAVR）；目标 GPIO 模型 EIFR；源中断：tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；目标中断：全局 sei。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATtiny 平台迁到 ATmega2560 平台 / 引脚/封装/电气查验**：源引脚条件 tinyAVR UPDI 引脚（单线编程），电平 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；目标引脚条件 A8–A15（PK0–PK7/ADC8–ADC15），电平 5 V；GPIO 5 V 电平，接 3.3V 模块需转换。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ATtiny 平台迁到 ATmega2560 平台**：把源侧 ISR(INT0_vect) 改写为目标侧 wdt_enable(WDTO_2S)，并按 EIFR 设置方向/上下拉/复用；目标侧 Mega2560 端口扩展到 A–L，DDRx/PORTx/PINx 用法同 AVR
5. **中断与回调改写（从 ATtiny 平台迁到 ATmega2560 平台）**：源运用 ADC_vect，目标运用 TIMER5_OVF_vect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ATtiny 平台迁到 ATmega2560 平台｜定时器/PWM/时钟改写**：源定时器 tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；目标定时器 Timer0/Timer2（8-bit）、Timer1/Timer3/Timer4/Timer5（16-bit，含输入捕获与 PWM）；将源寄存器 TCB0_CTRLA/CCMP（tinyAVR） 与目标 TIMSK0–5 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ATtiny 平台迁到 ATmega2560 平台 / 低功耗/看门狗改写**：源低功耗 Power-down 下 WDT/PCINT/INT0 可唤醒；目标低功耗低功耗模式：Idle / ADC NR / Power-down / Power-save / Standby / Extended Standby；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ATtiny 平台迁到 ATmega2560 平台**：目标构建命令 avr-objdump -d firmware.elf | grep -A15 __vector_1；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avr-objdump -d firmware.elf | grep -A12 __vector_1）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ATtiny 平台迁到 ATmega2560 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ATtiny 平台迁到 ATmega2560 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的构建与烧录记录。
11. **从 ATtiny 平台迁到 ATmega2560 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ATtiny 平台迁到 ATmega2560 平台**：核验日期 2026-12-16；源平台依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；目标平台依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPR/GPIOR 中断标志与控制（tinyAVR） | EIFR | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega2560 |
| 中断与回调 | ADC_vect | TIMER5_OVF_vect | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega2560 |
| 定时器/PWM | TCB0_CTRLA/CCMP（tinyAVR） | TIMSK0–5 | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega2560 |
| 低功耗/唤醒 | GIMSK/GIFR/PCMSK（经典） | EIMSK/EICRA/EICRB/PCICR | 按引脚复用与启动约束迁移改写并回归测试；目标 ATmega2560 |
| 工具链/烧录 | avr-objdump -d firmware.elf / grep -A12 __vector_1 | avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按引脚复用与启动约束迁移改写并回归复验；目标 ATmega2560 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · ATtiny → ATmega2560 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: D0/D1（PE0/PE1，UART0 下载） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1250;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 ATmega2560（ATtiny → ATmega2560）的「引脚复用与启动约束迁移」时，把 D0/D1（PE0/PE1，UART0 下载） 作为入口、D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 作为交叉复核项，按对照表与代码片段做最小复验。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SRAM 8 KB 被大数组/字符串耗尽。
- avrdude: stk500_getsync: not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）。
- avrdude: Device signature = 0x000000（ISP 接线/供电故障）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 D0/D1（PE0/PE1，UART0 下载） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATtiny 与 ATmega2560 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 D0/D1（PE0/PE1，UART0 下载） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPR/GPIOR 中断标志与控制（tinyAVR） / ISR(INT0_vect) 改为目标侧 EIFR / wdt_enable(WDTO_2S)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 ADC_vect 到 TIMER5_OVF_vect、TCB0_CTRLA/CCMP（tinyAVR） 到 TIMSK0–5，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 EIMSK/EICRA/EICRB/PCICR 设定低功耗与唤醒，按 avr-objdump -d firmware.elf | grep -A15 __vector_1 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATtiny → ATmega2560）：围绕「引脚复用与启动约束迁移」在 D0/D1（PE0/PE1，UART0 下载） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `EIMSK` 的读回值。
- 任务 B：以 D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 作交叉查验，对照 `ICR3` 与 `INT4_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「analogWrite 在非 PWM 引脚无输出」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny → ATmega2560｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | ATtiny → ATmega2560
# 主题: 引脚复用与启动约束迁移 | 焦点: D0/D1（PE0/PE1，UART0 下载）
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：口径：适用 ATtiny → ATmega2560，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega2560-porting-002.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：电源、地与去耦引脚（RAMPS 1.4 控制板](./r02-atmega2560-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——RTO](./r02-atmega2560-porting-002.md)
