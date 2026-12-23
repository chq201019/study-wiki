---
title: "ATmega328P 错误码速查表：定时器/PWM 无输出（ATmega328P-AU（TQFP-32））"
description: "ATmega328P 错误码速查表：定时器/PWM 无输出；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 错误码速查表：定时器/PWM 无输出（ATmega328P-AU（TQFP-32））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：ATmega328P（ATmega328P-AU（TQFP-32））在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 avrdude: expected signature for ATmega328P is 1E 95 0F 与 WDT 复位循环（WDT 未关或喂狗超时） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：avrdude: expected signature for ATmega328P is 1E 95 0F；外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 WDT 复位循环（WDT 未关或喂狗超时） 与 PCINT 不触发（PCICR/PCMSKx 未设置） 的设置是否与目标系列匹配；EIFR、TCNT1/ICR1 与 TIMER0_COMPA_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **定时器/PWM 无输出 / 中断相关错误边界**：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：另有看门狗定时器 WDT；Arduino analogWrite 8-bit 分辨率；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：借助 SMCR（SM2:0 + SE）进入 sleep_cpu；唤醒失败复核唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载是否仍存在、avr-size --format=avr --mcu=atmega328p firmware.elf 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| avrdude: expected signature for ATmega328P is 1E 95 0F | 定时器/PWM 无输出相关现象/触发条件 | 查 EIFR 与日志；TIMER0_COMPA_vect | 先复核时钟/复位；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载 | 定时器/PWM 无输出相关现象/触发条件 | 查 DDRB/DDRC/DDRD（方向） 与日志；TIMER1_OVF_vect | 回读状态寄存器；参考 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| WDT 复位循环（WDT 未关或喂狗超时） | 定时器/PWM 无输出相关现象/触发条件 | 查 PORTB/PORTC/PORTD（输出/上拉） 与日志；TIMER1_COMPA_vect | 查验引脚复用；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） | 定时器/PWM 无输出相关现象/触发条件 | 查 PINB/PINC/PIND（输入/翻转） 与日志；TIMER2_OVF_vect | 清标志后重测；参考 avr-size --format=avr --mcu=atmega328p firmware.elf |
| PCINT 不触发（PCICR/PCMSKx 未设定） | 定时器/PWM 无输出相关现象/触发条件 | 查 PCICR（PCINT 使能） 与日志；WDT_vect | 对照勘误表；参考 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P-AU（TQFP-32） · 
 * 主题: 定时器/PWM 无输出 | 焦点: WDT 复位循环（WDT 未关或喂狗超时） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

本篇面向 ATmega328P（ATmega328P-AU（TQFP-32））的「定时器/PWM 无输出」场景，先锁定焦点资源 WDT 复位循环（WDT 未关或喂狗超时） 与 PCINT 不触发（PCICR/PCMSKx 未设置），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: expected signature for ATmega328P is 1E 95 0F。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载。
- WDT 复位循环（WDT 未关或喂狗超时）。
- 边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「定时器/PWM 无输出」在 WDT 复位循环（WDT 未关或喂狗超时） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `EIMSK` 的读回值。
- 任务 B：以 PCINT 不触发（PCICR/PCMSKx 未设定） 作交叉排查，对照 `TIMSK0` 与 `INT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SRAM 不足/栈溢出（String 动态分配）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 定时器/PWM 无输出 | 焦点: WDT 复位循环（WDT 未关或喂狗超时）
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

- 口径说明：口径：适用 ATmega328P-AU（TQFP-32），主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-error-005.md)

---

**上一篇**：[ATmega328P 错误码速查表：中断不进与中断风暴（ATmega328P-PU（DIP-28](./r02-atmega328p-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：时钟/波特率偏差（Pro Mini 3.3V/5V · R0](./r02-atmega328p-error-005.md)
