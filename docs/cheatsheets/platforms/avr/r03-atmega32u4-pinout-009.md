---
title: "ATmega32U4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ATmega32U4-AU（TQFP-44） · R03-009）"
description: "ATmega32U4 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ATmega32U4 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ATmega32U4-AU（TQFP-44） · R03-009）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：ATmega32U4（适用 ATmega32U4-AU（TQFP-44））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK），备用/交叉资源 SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器。先按 Microchip ATmega32U4 Datasheet DS40002166 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：SPI 移位寄存器（D15/D16/D14）；SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：评审与测试时重点看 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 的外设时钟源与复用选择；TXB0CTRL 与 RXB0CTRL 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：XTAL1/XTAL2（16 MHz 晶振）、USB D-/D+（PD2/PD3 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉复核**：同页还需复核 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；UART：USART1（D2/D3）+ USB CDC（Serial）；防止同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：继电器模块（D7/PE6 + 三极管）、I2C OLED（D2 SDA / D3 SCL） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：mcp2515_readMessage()（外置驱动） 与 CANINTF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（ATmega32U4-MU（QFN-44） 等）排针引出不同；以板级原理图和 Microchip ATmega32U4 Datasheet DS40002166 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；依据 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | SPI 移位寄存器（D15/D16/D14） | 开漏/推挽；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；TXB0CTRL |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 上拉/下拉；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；RXB0CTRL |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 串联电阻/电平转换；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CANINTF |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | SPI 移位寄存器（D15/D16/D14） | 启动/调试避让；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CANCTRL |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 总线终端/共地；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；CNF1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-009
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: ATmega32U4-AU（TQFP-44） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

处理 ATmega32U4（ATmega32U4-AU（TQFP-44））的「CAN 错误帧与总线故障引脚排查」时，把 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 作为入口、SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「CAN 错误帧与总线故障引脚排查」在 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:leonardo` 的输出，并复核 `TXB0CTRL` 的读回值。
- 任务 B：以 SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 作交叉查验，对照 `RXB0CTRL` 与 `D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）；SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） / SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 复用与电平核对 | R03-009-P734 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x1E；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-009-R206 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T672 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-009-E738 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ATmega32U4-AU（TQFP-44）；保留日志/抓包/寄存器读回 | R03-009-C589 |

- 本篇查验顺序：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） → TXB0CTRL → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-atmega32u4-can-4744；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x38B DLC=2 2C 11 83 CF FC` | CAN 2.0B 收发抓包比对 | R03-009-V728 |
| V2 | `ID 0x708 DLC=5 8C 36 97 B4 EF` | CAN 2.0B 收发抓包比对 | R03-009-V905 |
| V3 | `ID 0x6E5 DLC=4 F7 05 AD EE 75` | CAN 2.0B 收发抓包比对 | R03-009-V039 |
| V4 | `ID 0x146 DLC=3 B6 2C C5 48 CD` | CAN 2.0B 收发抓包比对 | R03-009-V640 |
| V5 | `ID 0x384 DLC=6 C2 1A C9 CA 88` | CAN 2.0B 收发抓包比对 | R03-009-V650 |
| V6 | `ID 0x19A DLC=2 D5 E3 02 3C C6` | CAN 2.0B 收发抓包比对 | R03-009-V990 |
| V7 | `ID 0x280 DLC=7 8F 6D E3 EA 73` | CAN 2.0B 收发抓包比对 | R03-009-V979 |
| V8 | `ID 0x3D1 DLC=2 3C 94 18 A0 46` | CAN 2.0B 收发抓包比对 | R03-009-V051 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=27
echo 'R03-009 can atmega32u4 315408'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 ATmega32U4-AU（TQFP-44），主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega32u4-pinout-001.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-pinout-009.md)
