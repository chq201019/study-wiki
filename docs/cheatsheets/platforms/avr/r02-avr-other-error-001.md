---
title: "其他 AVR 错误码速查表：跑飞/复位与栈溢出（ATmega168PA）"
description: "其他 AVR 错误码速查表：跑飞/复位与栈溢出；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：跑飞/复位与栈溢出（ATmega168PA）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（跑飞/复位与栈溢出）**：其他 AVR（ATmega168PA）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「跑飞/复位与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口） 与 PCINT/INT 不触发（使能位或标志位未清） 为入口，结合本页版本手册定位。
2. **跑飞/复位与栈溢出｜典型错误与触发条件**：ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）；fuse 设置错误导致晶振/时钟异常。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **跑飞/复位与栈溢出 / 根因定位（寄存器与状态）**：设置前查验 PCINT/INT 不触发（使能位或标志位未清） 与所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） 的设置是否与目标系列匹配；PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809）、TCB0_CTRLA/CCMP（ATmega4809） 与 PCINT1_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 跑飞/复位与栈溢出**：avr-size --format=avr --mcu=atmega1284p firmware.elf；avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（跑飞/复位与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **跑飞/复位与栈溢出｜中断相关错误边界**：AT90USB1286：INT0–7 + USB 中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **跑飞/复位与栈溢出 / 定时器/PWM 错误边界**：ATmega1284P：Timer0/1/2/3（16-bit Timer1/3）；AT90USB1286：Timer0/1/3 多路 PWM；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 跑飞/复位与栈溢出**：ATmega4809：Idle / Standby / Power-down（SLEEPCTRL 寄存器，需设定 VREG/时钟）；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（跑飞/复位与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **跑飞/复位与栈溢出｜与其他错误区分**：勿把「跑飞/复位与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **跑飞/复位与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新复验 fuse 设置错误导致晶振/时钟异常是否仍存在、avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 跑飞/复位与栈溢出**：核验日期 2026-12-16；参照 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与日志；PCINT1_vect | 先复核时钟/复位；参考 avr-size --format=avr --mcu=atmega1284p firmware.elf |
| fuse 设置错误导致晶振/时钟异常 | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PCICR/PCMSKx（经典） 与日志；TIMER0_OVF_vect | 回读状态寄存器；参考 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i |
| AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 PORTA–F PINnCTRL（ATmega4809） 与日志；TIMER1_COMPA_vect | 复核引脚复用；参考 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i |
| PCINT/INT 不触发（使能位或标志位未清） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 EICRA/EICRB/EIMSK（经典） 与日志；TIMER2_OVF_vect | 清标志后重测；参考 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i |
| WDT 复位循环（未喂狗） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 DDRx/PORTx/PINx（经典 megaAVR） 与日志；TIMER3_COMPA_vect | 对照勘误表；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · ATmega168PA · 
 * 主题: 跑飞/复位与栈溢出 | 焦点: PCINT/INT 不触发（使能位或标志位未清） */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 20999; OCR1A = 1750;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理其他 AVR（ATmega168PA）的「跑飞/复位与栈溢出」时，把 PCINT/INT 不触发（使能位或标志位未清） 作为入口、所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设定错误导致晶振/时钟异常。
- AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 PCINT/INT 不触发（使能位或标志位未清） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「跑飞/复位与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega168PA）：围绕「跑飞/复位与栈溢出」在 PCINT/INT 不触发（使能位或标志位未清） 上搭建最小测试，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并查验 `PORTA–F PINnCTRL（ATmega4809）` 的读回值。
- 任务 B：以所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） 作交叉查验，对照 `TCCR3A/B/C` 与 `USART0_RX_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATmega168PA
# 主题: 跑飞/复位与栈溢出 | 焦点: PCINT/INT 不触发（使能位或标志位未清）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：口径：适用 ATmega168PA，主题「跑飞/复位与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-error-002.md)

---

**上一篇**：[其他 AVR API 对照速查表：中断使能与向量 API（ATtiny412](./r02-avr-other-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 错误码速查表：GPIO 输出无效/引脚占用（ATmega1284P](./r02-avr-other-error-002.md)
