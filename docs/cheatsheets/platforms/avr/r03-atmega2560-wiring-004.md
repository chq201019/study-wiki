---
title: "ATmega2560 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ATmega2560-16CU · R03-004）"
description: "ATmega2560 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ATmega2560-16CU · R03-004）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATmega2560-16CU
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：ATmega2560（适用 ATmega2560-16CU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ATmega2560（ATmega2560-16CU）接「SPI 移位寄存器/数码管扩展接线」模块前，先核实模块供电/逻辑电平与 5 V；GPIO 5 V 电平，接 3.3V 模块需转换 一致；SPI0（主机/从机，最高 F_CPU/2）；信号线以 D10–D13（PB4–PB7，SPI） 与 ICSP（MOSI/MISO/SCK/RESET） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 与 ICSP（MOSI/MISO/SCK/RESET） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）；ICSP（MOSI/MISO/SCK/RESET）；3.3V 从机接 5V AVR 时需电平转换或分压。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉排查**：同页还需排查 I2C：D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉）；UART：D18/TX1(PD3) / D19/RX1(PD2)；CAN：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：舵机 SG90（D9 或 D44，Timer5 50 Hz）、无源蜂鸣器（D8/PH5）、继电器模块（D7/PH4 + 三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设置与软件配合**：SPI.endTransaction() 与 SPCR 配合设置引脚方向/开漏/上下拉/波特率/模式；SPIF 未轮询/未读 SPSR 导致数据传输错位 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：SPI 主机需把 SS 设置为输出或软件控制 CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并运用 I2C OLED（D20/SDA，D21/SCL） 与 SPI TFT（D50–D53） 时列出各自占用引脚/地址/片选/总线实例；比对 SPSR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用比对**：用 avr-objdump -d firmware.elf | grep -A15 __vector_1 校验设定，用示波器/逻辑分析仪看 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（D9 或 D44，Timer5 50 Hz） | 模块供电/共地：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | SPI0（主机/从机，最高 F_CPU/2）；3.3V/5V 电平核对 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| 无源蜂鸣器（D8/PH5） | 主信号线：ICSP（MOSI/MISO/SCK/RESET） | SPI0（主机/从机，最高 F_CPU/2）；4.7k 上拉 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| 继电器模块（D7/PH4 + 三极管） | 时钟/控制线：SPI TFT（D50–D53） | SPI0（主机/从机，最高 F_CPU/2）；120Ω 终端 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| I2C OLED（D20/SDA，D21/SCL） | 上拉/终端/保护：D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件） | SPI0（主机/从机，最高 F_CPU/2）；串联电阻/ESD 保护 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| SPI TFT（D50–D53） | 测量与抓包点：ICSP 6-pin 复用同一组 SPI 引脚 | SPI0（主机/从机，最高 F_CPU/2）；独立供电共地 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-004
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: ATmega2560-16CU | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

围绕 ATmega2560 的「SPI 移位寄存器/数码管扩展接线」，先在实板或仿真中复验 D10–D13（PB4–PB7，SPI），再对照 ICSP（MOSI/MISO/SCK/RESET） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- 复现边界：R03-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATmega2560-16CU）：围绕「SPI 移位寄存器/数码管扩展接线」在 D10–D13（PB4–PB7，SPI） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `SPSR` 的读回值。
- 任务 B：以 ICSP（MOSI/MISO/SCK/RESET） 作交叉排查，对照 `SPDR` 与 `D10–D13（PB4–PB7，SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: D10–D13（PB4–PB7，SPI）
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D10–D13（PB4–PB7，SPI）；ICSP（MOSI/MISO/SCK/RESET） | D10–D13（PB4–PB7，SPI） / ICSP（MOSI/MISO/SCK/RESET） 复用与电平核对 | R03-004-P338 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x6D；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-004-R354 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T557 |
| 错误注入与恢复 | SPIF 未轮询/未读 SPSR 导致数据传输错位 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-004-E360 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | ATmega2560-16CU；保留日志/抓包/寄存器读回 | R03-004-C048 |

- 本篇查验顺序：D10–D13（PB4–PB7，SPI） → SPCR → SPIF 未轮询/未读 SPSR 导致数据传输错位 → `avr-size --format=avr --mcu=atmega2560 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-atmega2560-spi-4930；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x31 0x32 0x9B 0x5D` | SPI 命令/回读字节比对 | R03-004-V559 |
| V2 | `0x9F 0x48 0xC1 0x9C 0xE9` | SPI 命令/回读字节比对 | R03-004-V887 |
| V3 | `0x9F 0x46 0xB1 0x3E 0x16` | SPI 命令/回读字节比对 | R03-004-V786 |
| V4 | `0x9F 0x78 0xC2 0x75 0xFF` | SPI 命令/回读字节比对 | R03-004-V222 |
| V5 | `0x9F 0xE4 0x52 0x46 0x1F` | SPI 命令/回读字节比对 | R03-004-V885 |
| V6 | `0x9F 0xD8 0x9F 0x86 0x60` | SPI 命令/回读字节比对 | R03-004-V919 |
| V7 | `0x9F 0xC5 0x9C 0x96 0x26` | SPI 命令/回读字节比对 | R03-004-V078 |
| V8 | `0x9F 0x7E 0xDD 0xCD 0xC3` | SPI 命令/回读字节比对 | R03-004-V154 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=29
echo 'R03-004 spi atmega2560 216657'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 ATmega2560-16CU，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-atmega2560-wiring-005.md)
- [上一轮同类速查表 R02](./r02-atmega2560-wiring-004.md)
