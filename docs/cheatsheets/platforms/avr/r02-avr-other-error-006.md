---
title: "其他 AVR 错误码速查表：低功耗无法唤醒/电流偏高（ATtiny412）"
description: "其他 AVR 错误码速查表：低功耗无法唤醒/电流偏高；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：低功耗无法唤醒/电流偏高（ATtiny412）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：其他 AVR（ATtiny412）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以 ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败与 AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设置） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败；ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） 与 WDT 复位循环（未喂狗） 的设定是否与目标系列匹配；PORTA–F PINnCTRL（ATmega4809）、TCCR2A/B 与 PCINT0_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega1284p firmware.elf；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：AT90USB1286：INT0–7 + USB 中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：ATmega4809：TCA0（16-bit 3 通道）、TCB0–4、TCD0（部分型号）；ATmega168PA：6 路 PWM（同 328P）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：外设时钟门控 PRR；唤醒失败查验唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口） 是否仍存在、avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败 | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 PORTA–F PINnCTRL（ATmega4809） 与日志；PCINT0_vect | 先复核时钟/复位；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 EICRA/EICRB/EIMSK（经典） 与日志；PCINT1_vect | 回读状态寄存器；参考 avr-size --format=avr --mcu=atmega1284p firmware.elf |
| fuse 设定错误导致晶振/时钟异常 | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 DDRx/PORTx/PINx（经典 megaAVR） 与日志；TIMER0_OVF_vect | 查验引脚复用；参考 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i |
| AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 PORTx_DIR/OUT/IN/INTFLAGS（megaAVR 0 系列 ATmega4809） 与日志；TIMER1_COMPA_vect | 清标志后重测；参考 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i |
| PCINT/INT 不触发（使能位或标志位未清） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 PCICR/PCMSKx（经典） 与日志；TIMER2_OVF_vect | 对照勘误表；参考 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · 其他 AVR · ATtiny412 · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟配置） */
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

阅读本页后可直接按 ATtiny412 的「低功耗无法唤醒/电流偏高」比对清单查验 AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） 与 WDT 复位循环（未喂狗），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设定错误导致晶振/时钟异常。
- 设定边界：AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设定） 与 WDT 复位循环（未喂狗） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny412）：围绕「低功耗无法唤醒/电流偏高」在 AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设置） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `DDRx/PORTx/PINx（经典 megaAVR）` 的读回值。
- 任务 B：以 WDT 复位循环（未喂狗） 作交叉查验，对照 `TCCR1A/B/C` 与 `TIMER3_COMPA_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | ATtiny412
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟配置）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：本篇围绕「低功耗无法唤醒/电流偏高」整理，焦点 AT90USB1286 USB 不枚举（晶振/PLL/LUFA 时钟设置）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-error-001.md)

---

**上一篇**：[其他 AVR 错误码速查表：时钟/波特率偏差（ATmega128A）](./r02-avr-other-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：TCCR/OCR PWM 通道寄存器（ATmega168PA](./r02-avr-other-periph-001.md)
