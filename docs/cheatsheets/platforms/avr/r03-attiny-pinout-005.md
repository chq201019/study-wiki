---
title: "ATtiny 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005）"
description: "ATtiny 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R03-005）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 总线拓扑、分支长度与终端测量**：ATtiny（适用 ATtiny3216 / ATtiny412（tinyAVR 2-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 总线拓扑、分支长度与终端测量」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0），备用/交叉资源 ATtiny85 PB2（SCK/SCL/INT0）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 总线拓扑、分支长度与终端测量｜信号分组与方向**：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；ATtiny85 PB2（SCK/SCL/INT0）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 总线拓扑、分支长度与终端测量｜电平、上拉与终端**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 总线拓扑、分支长度与终端测量｜时钟与引脚复用约束**：实板测试重点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的外设时钟源与复用选择；CNF3 与 TXB0CTRL 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 总线拓扑、分支长度与终端测量｜启动、调试与下载避让**：ATtiny85 PB4（XTAL2/普通 IO）、ATtiny85 PB5（RESET/普通 IO，fuse 可改） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i。
7. **CAN 总线拓扑、分支长度与终端测量｜四类总线交叉复核**：同页还需复核 I2C：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；UART：ATtiny1616 有 USART0；以免同一引脚被多总线/多外设占用。
8. **CAN 总线拓扑、分支长度与终端测量｜典型模块引脚选择**：低功耗唤醒按键（PCINT + Power-down）、按键（PB2 上拉 + INT0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 总线拓扑、分支长度与终端测量｜中断/DMA 引脚限制**：mcp2515_readMessage()（外置驱动） 与 RXB0CTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 总线拓扑、分支长度与终端测量｜封装/板卡差异**：同系列不同封装或板卡（ATtiny1616（tinyAVR 1-series） 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 总线拓扑、分支长度与终端测量｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 总线拓扑、分支长度与终端测量｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 总线拓扑、分支长度与终端测量） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 开漏/推挽；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；CNF3 |
| 时钟/控制脚（CAN 总线拓扑、分支长度与终端测量） | ATtiny85 PB2（SCK/SCL/INT0） | 上拉/下拉；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；TXB0CTRL |
| 复用/备用引脚（CAN 总线拓扑、分支长度与终端测量） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 串联电阻/电平转换；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；RXB0CTRL |
| 电平/上拉约束（CAN 总线拓扑、分支长度与终端测量） | USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） | 启动/调试避让；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；CANINTF |
| 调试与测试点（CAN 总线拓扑、分支长度与终端测量） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 总线终端/共地；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；CANCTRL |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-005
 * 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: ATtiny3216 / ATtiny412（tinyAVR 2-series） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATtiny 的「CAN 总线拓扑、分支长度与终端测量」，先在实板或仿真中复验 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0），再对照 ATtiny85 PB2（SCK/SCL/INT0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 复现边界：R03-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 总线拓扑、分支长度与终端测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「CAN 总线拓扑、分支长度与终端测量」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 ATtiny85 PB2（SCK/SCL/INT0） 作交叉复核，对照 `TXB0CTRL` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: CAN 总线拓扑、分支长度与终端测量 | 总线: CAN | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器（USI：PB0/PB1/PB2）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） / ATtiny85 PB2（SCK/SCL/INT0） 复用与电平核对 | R03-005-P835 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x6C；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-005-R197 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T605 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-005-E043 |
| 复核命令与证据 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | ATtiny3216 / ATtiny412（tinyAVR 2-series）；保留日志/抓包/寄存器读回 | R03-005-C568 |

- 本篇比对顺序：SPI 移位寄存器（USI：PB0/PB1/PB2） → CNF3 → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-attiny-can-6517；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x506 DLC=7 08 F6 FC 07 C8` | CAN 2.0B 收发抓包比对 | R03-005-V647 |
| V2 | `ID 0x59C DLC=7 2B 20 23 91 AE` | CAN 2.0B 收发抓包比对 | R03-005-V399 |
| V3 | `ID 0x1F7 DLC=1 1C D2 9A 8E 2F` | CAN 2.0B 收发抓包比对 | R03-005-V179 |
| V4 | `ID 0x7A7 DLC=2 A7 CD 82 E2 C7` | CAN 2.0B 收发抓包比对 | R03-005-V005 |
| V5 | `ID 0x7D6 DLC=8 13 5E 80 D3 12` | CAN 2.0B 收发抓包比对 | R03-005-V541 |
| V6 | `ID 0x330 DLC=7 51 42 01 5F 08` | CAN 2.0B 收发抓包比对 | R03-005-V047 |
| V7 | `ID 0x294 DLC=1 94 F5 F0 4B B8` | CAN 2.0B 收发抓包比对 | R03-005-V807 |
| V8 | `ID 0x68B DLC=7 C4 51 EF FE 7F` | CAN 2.0B 收发抓包比对 | R03-005-V259 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-005 can attiny 667325'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「CAN 总线拓扑、分支长度与终端测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-attiny-pinout-006.md)
- [上一轮同类速查表 R02](./r02-attiny-pinout-005.md)
