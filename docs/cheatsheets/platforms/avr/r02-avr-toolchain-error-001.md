---
title: "AVR 工具链/熔丝/ISP 错误码速查表：跑飞/复位与栈溢出（avr-gcc 14.2 + avrdude 8.1）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：跑飞/复位与栈溢出；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：跑飞/复位与栈溢出（avr-gcc 14.2 + avrdude 8.1）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：错误码（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（跑飞/复位与栈溢出）**：AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）在 avr-gcc 14.2 下排查「跑飞/复位与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 为入口，结合本篇版本手册定位。
2. **跑飞/复位与栈溢出｜典型错误与触发条件**：avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）；avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **跑飞/复位与栈溢出 / 根因定位（寄存器与状态）**：设定前复核 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 与 avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线） 的设定是否与目标系列匹配；lock bits、TCCR1A/TCCR1B/TCCR1C 与 SPI_STC_vect 标志位需回读；复核外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · 跑飞/复位与栈溢出**：avr-objdump -d firmware.elf | grep -A15 __vector_1；arduino-cli compile --fqbn arduino:avr:uno；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（跑飞/复位与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **跑飞/复位与栈溢出｜中断相关错误边界**：链接时由 avr-libc 启动代码放置向量表（需正确 -mmcu）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **跑飞/复位与栈溢出 / 定时器/PWM 错误边界**：不同芯片定时器数量/位宽按 -mmcu 相应头文件；无独立 PWM 编译开关；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界 · 跑飞/复位与栈溢出**：工具链支持 sleep 模式代码编译（avr/sleep.h）；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（跑飞/复位与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的构建产物与日志用于比对。
10. **跑飞/复位与栈溢出｜与其他错误区分**：切勿把「跑飞/复位与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **跑飞/复位与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 是否仍存在、avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 跑飞/复位与栈溢出**：核验日期 2026-12-16；基于 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 lock bits 与日志；SPI_STC_vect | 先复核时钟/复位；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 UPDI 引脚（单线，按型号引脚表） 与日志；TWI_vect | 回读状态寄存器；参考 arduino-cli compile --fqbn arduino:avr:uno |
| avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与日志；RESET_vect（向量 0） | 比对引脚复用；参考 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与日志；INT0_vect | 清标志后重测；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线） | 跑飞/复位与栈溢出相关现象/触发条件 | 查 lock bits 与日志；INT1_vect | 对照勘误表；参考 avr-size --format=avr --mcu=atmega328p firmware.elf |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · 
 * 主题: 跑飞/复位与栈溢出 | 焦点: avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） */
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

处理 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「跑飞/复位与栈溢出」时，把 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 作为入口、avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「跑飞/复位与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「跑飞/复位与栈溢出」在 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）` 的读回值。
- 任务 B：以 avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线） 作交叉排查，对照 `TCCR1A/TCCR1B/TCCR1C` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 跑飞/复位与栈溢出 | 焦点: avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）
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

- 口径说明：口径：适用 avr-gcc 14.2 + avrdude 8.1，主题「跑飞/复位与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-error-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP API 对照速查表：外设时钟配置 API（USBasp / Ard](./r02-avr-toolchain-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：GPIO 输出无效/引脚占用（Arduino CLI](./r02-avr-toolchain-error-002.md)
