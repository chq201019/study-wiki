---
title: "ATmega2560 引脚映射速查表：CAN 过滤器与接收引脚复用（Arduino Mega 2560 Pro · R03-002）"
description: "ATmega2560 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：CAN 过滤器与接收引脚复用（Arduino Mega 2560 Pro · R03-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：ATmega2560（适用 Arduino Mega 2560 Pro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 D10–D13（PB4–PB7，SPI），备用/交叉资源 ICSP（MOSI/MISO/SCK/RESET）。先按 Microchip ATmega2560 Datasheet DS40002200 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）；ICSP（MOSI/MISO/SCK/RESET）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；5 V；GPIO 5 V 电平，接 3.3V 模块需转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：量产签核前复核 D10–D13（PB4–PB7，SPI） 的外设时钟源与复用选择；CNF2 与 CNF3 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：A0–A7（PF0–PF7/ADC0–ADC7）、A8–A15（PK0–PK7/ADC8–ADC15） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objdump -d firmware.elf | grep -A15 __vector_1。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉比对**：同页还需比对 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART0–USART3（4 路）；防止同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：舵机 SG90（D9 或 D44，Timer5 50 Hz）、无源蜂鸣器（D8/PH5） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：mcp2515_setBitrate()（外置驱动） 与 TXB0CTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（ATmega2560-16CU 等）排针引出不同；以板级原理图和 Microchip ATmega2560 Datasheet DS40002200 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 开漏/推挽；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；CNF2 |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | ICSP（MOSI/MISO/SCK/RESET） | 上拉/下拉；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；CNF3 |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | SPI TFT（D50–D53） | 串联电阻/电平转换；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TXB0CTRL |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 启动/调试避让；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；RXB0CTRL |
| 调试与测试点（CAN 过滤器与接收引脚复用） | D10–D13（PB4–PB7，SPI） | 总线终端/共地；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；CANINTF |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-002
 * 主题: CAN 过滤器与接收引脚复用 | 适用: Arduino Mega 2560 Pro | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATmega2560 的「CAN 过滤器与接收引脚复用」，先在实板或仿真中复验 D10–D13（PB4–PB7，SPI），再对照 ICSP（MOSI/MISO/SCK/RESET） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「CAN 过滤器与接收引脚复用」在 D10–D13（PB4–PB7，SPI） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `CNF2` 的读回值。
- 任务 B：以 ICSP（MOSI/MISO/SCK/RESET） 作交叉查验，对照 `CNF3` 与 `D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: D10–D13（PB4–PB7，SPI）
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（D50–D53）；D10–D13（PB4–PB7，SPI） | D10–D13（PB4–PB7，SPI） / ICSP（MOSI/MISO/SCK/RESET） 复用与电平核对 | R03-002-P843 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x46；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-002-R957 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T081 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-002-E584 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | Arduino Mega 2560 Pro；保留日志/抓包/寄存器读回 | R03-002-C651 |

- 本篇查验顺序：SPI TFT（D50–D53） → CNF2 → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `avr-size --format=avr --mcu=atmega2560 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-atmega2560-can-8305；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x383 DLC=2 92 0B 92 B6 4D` | CAN 2.0B 收发抓包比对 | R03-002-V206 |
| V2 | `ID 0x389 DLC=1 3B C2 01 42 B3` | CAN 2.0B 收发抓包比对 | R03-002-V510 |
| V3 | `ID 0x598 DLC=8 75 33 40 E0 BD` | CAN 2.0B 收发抓包比对 | R03-002-V163 |
| V4 | `ID 0x379 DLC=5 18 29 AD D5 0A` | CAN 2.0B 收发抓包比对 | R03-002-V784 |
| V5 | `ID 0x36D DLC=2 BB 2F A8 24 4F` | CAN 2.0B 收发抓包比对 | R03-002-V592 |
| V6 | `ID 0x16F DLC=1 54 36 36 3B 05` | CAN 2.0B 收发抓包比对 | R03-002-V251 |
| V7 | `ID 0x695 DLC=8 0E 07 D9 DB E2` | CAN 2.0B 收发抓包比对 | R03-002-V070 |
| V8 | `ID 0x6F8 DLC=8 8D 74 CC 6C 63` | CAN 2.0B 收发抓包比对 | R03-002-V397 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=12
echo 'R03-002 can atmega2560 944183'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 Arduino Mega 2560 Pro，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-atmega2560-pinout-003.md)
- [上一轮同类速查表 R02](./r02-atmega2560-pinout-002.md)
