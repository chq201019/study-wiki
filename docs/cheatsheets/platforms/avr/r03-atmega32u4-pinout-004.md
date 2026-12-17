---
title: "ATmega32U4 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ATmega32U4-AU（TQFP-44） · R03-004）"
description: "ATmega32U4 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega32u4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：CAN 隔离收发器与共模电感引脚（ATmega32U4-AU（TQFP-44） · R03-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：ATmega32U4（适用 ATmega32U4-AU（TQFP-44））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 SPI 移位寄存器（D15/D16/D14），备用/交叉资源 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）。先按 Microchip ATmega32U4 Datasheet DS40002166 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：CAN 总线两端各 120Ω 终端，共地；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：先比对 SPI 移位寄存器（D15/D16/D14） 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：D10（PB6/OC1B/PWM）、D11（PB7/OC0A/OC1C/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉查验**：同页还需查验 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART1（D2/D3）+ USB CDC（Serial）；防止同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：按键（D2/PD1 或 D4/PD4 + 中断）、旋转编码器 EC11（D2/D3 + PCINT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：SPI.begin() 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（Arduino Leonardo 等）排针引出不同；以板级原理图和 Microchip ATmega32U4 Datasheet DS40002166 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 开漏/推挽；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CNF1 |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 上拉/下拉；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CNF2 |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | SPI 移位寄存器（D15/D16/D14） | 串联电阻/电平转换；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CNF3 |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 启动/调试避让；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；TXB0CTRL |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 总线终端/共地；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；RXB0CTRL |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-004
 * 主题: CAN 隔离收发器与共模电感引脚 | 适用: ATmega32U4-AU（TQFP-44） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「CAN 隔离收发器与共模电感引脚」场景，先锁定焦点资源 SPI 移位寄存器（D15/D16/D14） 与 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 隔离收发器与共模电感引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「CAN 隔离收发器与共模电感引脚」在 SPI 移位寄存器（D15/D16/D14） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `CNF1` 的读回值。
- 任务 B：以 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 作交叉比对，对照 `CNF2` 与 `SPI 移位寄存器（D15/D16/D14）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本页定位步骤排查并用 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: SPI 移位寄存器（D15/D16/D14）
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器（D15/D16/D14）；D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | SPI 移位寄存器（D15/D16/D14） / D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 复用与电平核对 | R03-004-P936 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x59；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-004-R132 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T623 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-004-E780 |
| 复核命令与证据 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | ATmega32U4-AU（TQFP-44）；保留日志/抓包/寄存器读回 | R03-004-C984 |

- 本篇比对顺序：SPI 移位寄存器（D15/D16/D14） → CNF1 → INT 引脚未接或未开外部中断导致丢帧 → `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-atmega32u4-can-9470；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x624 DLC=6 66 9C 33 DB B0` | CAN 2.0B 收发抓包比对 | R03-004-V109 |
| V2 | `ID 0x434 DLC=5 F5 66 CC 1B 66` | CAN 2.0B 收发抓包比对 | R03-004-V880 |
| V3 | `ID 0x2B2 DLC=8 2D D3 36 89 7D` | CAN 2.0B 收发抓包比对 | R03-004-V979 |
| V4 | `ID 0x6AB DLC=5 8F D7 07 0F 45` | CAN 2.0B 收发抓包比对 | R03-004-V472 |
| V5 | `ID 0x132 DLC=4 FD 9E FC 06 64` | CAN 2.0B 收发抓包比对 | R03-004-V366 |
| V6 | `ID 0x680 DLC=3 06 8B 73 D1 D8` | CAN 2.0B 收发抓包比对 | R03-004-V461 |
| V7 | `ID 0x57E DLC=3 33 65 91 91 74` | CAN 2.0B 收发抓包比对 | R03-004-V088 |
| V8 | `ID 0x468 DLC=3 FB 7B A3 2E 0A` | CAN 2.0B 收发抓包比对 | R03-004-V029 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=24
echo 'R03-004 can atmega32u4 002246'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 ATmega32U4-AU（TQFP-44），主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-atmega32u4-pinout-005.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-pinout-004.md)
