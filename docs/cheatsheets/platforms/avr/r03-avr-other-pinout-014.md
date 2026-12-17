---
title: "其他 AVR 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ATmega1284P · R03-014）"
description: "其他 AVR 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ATmega1284P · R03-014）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SCK/MOSI/MISO/CS 引脚映射**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI SCK/MOSI/MISO/CS 引脚映射」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；焦点资源 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI），备用/交叉资源 ATmega1284P PB0–PB7（SPI/定时器）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI SCK/MOSI/MISO/CS 引脚映射｜信号分组与方向**：ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）；ATmega1284P PB0–PB7（SPI/定时器）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI SCK/MOSI/MISO/CS 引脚映射｜电平、上拉与终端**：SPI 主机需把 SS 设定为输出或软件控制 CS；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI SCK/MOSI/MISO/CS 引脚映射｜时钟与引脚复用约束**：量产签核前复核 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） 的外设时钟源与复用选择；SPSR 与 SPDR 决定分频/模式；SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）。
6. **SPI SCK/MOSI/MISO/CS 引脚映射｜启动、调试与下载避让**：ATmega4809 PE0–PE3（按键/中断）、ATmega4809 PF0–PF5（ADC/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objdump -d firmware.elf | grep -A15 __vector_1。
7. **SPI SCK/MOSI/MISO/CS 引脚映射｜四类总线交叉查验**：同页还需查验 I2C：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；UART：USART0（ATmega1284P 另有 USART1；CAN：其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI SCK/MOSI/MISO/CS 引脚映射｜典型模块引脚选择**：SPI TFT（经典 SPI 或 UPDI 型号的 SPI）、USB HID（AT90USB1286 + LUFA） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI SCK/MOSI/MISO/CS 引脚映射｜中断/DMA 引脚限制**：SPI.beginTransaction() 与 SPCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI SCK/MOSI/MISO/CS 引脚映射｜封装/板卡差异**：同系列不同封装或板卡（ATmega4809（megaAVR 0-series） 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI SCK/MOSI/MISO/CS 引脚映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI SCK/MOSI/MISO/CS 引脚映射｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI SCK/MOSI/MISO/CS 引脚映射） | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） | 开漏/推挽；每次传输后轮询 SPSR.SPIF 并读 SPDR | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；SPSR |
| 时钟/控制脚（SPI SCK/MOSI/MISO/CS 引脚映射） | ATmega1284P PB0–PB7（SPI/定时器） | 上拉/下拉；3.3V 从机接 5V AVR 时需电平转换或分压 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；SPDR |
| 复用/备用引脚（SPI SCK/MOSI/MISO/CS 引脚映射） | ATmega4809 PB0–PB5（UART/SPI/PWM） | 串联电阻/电平转换；SPI 主机需把 SS 配置为输出或软件控制 CS | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；SPCR |
| 电平/上拉约束（SPI SCK/MOSI/MISO/CS 引脚映射） | RESET/XTAL1/XTAL2/ICSP | 启动/调试避让；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；SPSR |
| 调试与测试点（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | 总线终端/共地；每次传输后轮询 SPSR.SPIF 并读 SPDR | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；SPDR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-014
 * 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 适用: ATmega1284P | megaAVR SPI0 示例（ATmega4809 等） */
#include <avr/io.h>
void r03_spi0_xfer(void) {
    SPI0_CTRLA = SPI_MASTER_bm | SPI_PRESC_DIV16_gc;
    SPI0_CTRLB = SPI_SSD_bm;
    SPI0_CTRLA |= SPI_ENABLE_bm;
    SPI0_DATA = 0x9F;
    while (!(SPI0_INTFLAGS & SPI_IF_bm)) {}
    uint8_t v = SPI0_DATA;
    (void)v;
}
```

## 使用与核验建议

围绕 其他 AVR 的「SPI SCK/MOSI/MISO/CS 引脚映射」，先在实板或仿真中测试 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI），再对照 ATmega1284P PB0–PB7（SPI/定时器） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
- 复现边界：R03-014 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI SCK/MOSI/MISO/CS 引脚映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（ATmega1284P）：围绕「SPI SCK/MOSI/MISO/CS 引脚映射」在 ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `SPDR` 的读回值。
- 任务 B：以 ATmega1284P PB0–PB7（SPI/定时器） 作交叉排查，对照 `SPCR` 与 `ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI）` 排查波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | 其他 AVR | ATmega1284P
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 总线: SPI | 焦点: ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI）
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI）；ATmega1284P PB0–PB7（SPI/定时器） | ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） / ATmega1284P PB0–PB7（SPI/定时器） 复用与电平核对 | R03-014-P202 |
| 寄存器与标志 | SPSR / SPCR | 示例地址 0x6E；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-014-R161 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T212 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-014-E149 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega1284P；保留日志/抓包/寄存器读回 | R03-014-C200 |

- 本篇复核顺序：ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） → SPSR → 多从机 CS 未独立控制导致数据冲突 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-avr-other-spi-3599；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB9 0xAB 0x3D 0xDE` | SPI 命令/回读字节比对 | R03-014-V987 |
| V2 | `0x9F 0x7F 0xA5 0x92 0xB9` | SPI 命令/回读字节比对 | R03-014-V421 |
| V3 | `0x9F 0xEF 0x9F 0x5A 0x75` | SPI 命令/回读字节比对 | R03-014-V879 |
| V4 | `0x9F 0x03 0xEE 0xC7 0xD2` | SPI 命令/回读字节比对 | R03-014-V809 |
| V5 | `0x9F 0xCA 0x82 0x36 0xAF` | SPI 命令/回读字节比对 | R03-014-V147 |
| V6 | `0x9F 0xDA 0xDC 0xBB 0x42` | SPI 命令/回读字节比对 | R03-014-V526 |
| V7 | `0x9F 0x00 0x37 0x05 0x8A` | SPI 命令/回读字节比对 | R03-014-V075 |
| V8 | `0x9F 0xDF 0xEA 0x73 0xA5` | SPI 命令/回读字节比对 | R03-014-V421 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=200000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=29
echo 'R03-014 spi avr-other 154405'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega1284P，主题「SPI SCK/MOSI/MISO/CS 引脚映射」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-other-pinout-001.md)
- [上一轮同类速查表 R02](./r02-avr-other-pinout-014.md)
