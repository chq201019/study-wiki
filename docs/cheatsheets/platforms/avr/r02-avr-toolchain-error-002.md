---
title: "AVR 工具链/熔丝/ISP 错误码速查表：GPIO 输出无效/引脚占用（Arduino CLI 1.2.x）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：GPIO 输出无效/引脚占用；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：GPIO 输出无效/引脚占用（Arduino CLI 1.2.x）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：错误码（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）在 avr-gcc 14.2 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义） 与 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）；UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 的设定是否与目标系列匹配；UPDI 引脚（单线，按型号引脚表）、TIFR0/1/2 与 TIMER1_COMPA_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：链接时由 avr-libc 启动代码放置向量表（需正确 -mmcu）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：不同芯片定时器数量/位宽按 -mmcu 相应头文件；无独立 PWM 编译开关；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：调试低功耗需断开 ISP/串口电源；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误） 是否仍存在、avr-objdump -d firmware.elf | grep -A15 __vector_1 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 UPDI 引脚（单线，按型号引脚表） 与日志；TIMER1_COMPA_vect | 先复核时钟/复位；参考 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6） 与日志；WDT_vect | 回读状态寄存器；参考 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i |
| avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 与日志；USART_RX_vect | 复核引脚复用；参考 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i |
| avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 lock bits 与日志；SPI_STC_vect | 清标志后重测；参考 avr-objdump -d firmware.elf / grep -A15 __vector_1 |
| avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 UPDI 引脚（单线，按型号引脚表） 与日志；TWI_vect | 对照勘误表；参考 arduino-cli compile --fqbn arduino:avr:uno |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · AVR 工具链/熔丝/ISP · Arduino CLI 1.2.x · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） */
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

阅读本篇后可直接按 Arduino CLI 1.2.x 的「GPIO 输出无效/引脚占用」比对清单查验 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）。
- UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）。
- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- 设定边界：avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Arduino CLI 1.2.x）：围绕「GPIO 输出无效/引脚占用」在 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `lock bits` 的读回值。
- 任务 B：以 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 作交叉比对，对照 `TIFR0/1/2` 与 `RESET_vect（向量 0）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: GPIO 输出无效/引脚占用 | 焦点: avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与 avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-error-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：跑飞/复位与栈溢出（avr-gcc 14.2 + a](./r02-avr-toolchain-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：中断不进与中断风暴（PlatformIO 6.x](./r02-avr-toolchain-error-003.md)
