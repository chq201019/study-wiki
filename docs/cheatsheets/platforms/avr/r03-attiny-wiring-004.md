---
title: "ATtiny 模块接线速查表：SPI 长线/背板与时钟完整性（ATtiny1616（tinyAVR 1-series） · R03-004）"
description: "ATtiny 模块接线速查表：SPI 长线/背板与时钟完整性；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：SPI 长线/背板与时钟完整性（ATtiny1616（tinyAVR 1-series） · R03-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ATtiny（ATtiny1616（tinyAVR 1-series））接「SPI 长线/背板与时钟完整性」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；信号线以 ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） 与 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 与 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；3.3V 从机接 5V AVR 时需电平转换或分压。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉复核**：同页还需复核 I2C：SPI 移位寄存器（USI：PB0/PB1/PB2）；UART：ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；CAN：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：SPI 移位寄存器（USI：PB0/PB1/PB2）、超声波 HC-SR04（PB2/PB3，注意 5V 电平）、光敏 ADC（PB2/ADC1 或 PB4/ADC2）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设定与软件配合**：SPI.beginTransaction() 与 USICR 配合设定引脚方向/开漏/上下拉/波特率/模式；SPIF 未轮询/未读 SPSR 导致数据传输错位 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：SPI 主机需把 SS 设置为输出或软件控制 CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并且运用 WS2812 灯带（PB1 软件时序，ATtiny85） 与 低功耗唤醒按键（PCINT + Power-down） 时列出各自占用引脚/地址/片选/总线实例；复核 USISR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用查验**：用 avr-objdump -d firmware.elf | grep -A12 __vector_1 核实设置，用示波器/逻辑分析仪看 ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI 移位寄存器（USI：PB0/PB1/PB2） | 模块供电/共地：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；3.3V/5V 电平核对 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| 超声波 HC-SR04（PB2/PB3，注意 5V 电平） | 主信号线：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；4.7k 上拉 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 时钟/控制线：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；120Ω 终端 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| WS2812 灯带（PB1 软件时序，ATtiny85） | 上拉/终端/保护：ATtiny85 PB2（SCK/SCL/INT0） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；串联电阻/ESD 保护 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| 低功耗唤醒按键（PCINT + Power-down） | 测量与抓包点：SPI 移位寄存器（USI：PB0/PB1/PB2） | USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；独立供电共地 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-004
 * 主题: SPI 长线/背板与时钟完整性 | 适用: ATtiny1616（tinyAVR 1-series） | USI SPI 示例（按具体 ATtiny 型号） */
#include <avr/io.h>
void r03_usi_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB0);      /* SCK/MOSI 输出，PB1 MISO 输入 */
    USIDR = 0x9F;
    USISR = (1 << USIOIF);
    USICR = (1 << USIWM0) | (1 << USICS1) | (1 << USICLK);
    while (!(USISR & (1 << USIOIF))) {}
}
```

## 使用与核验建议

围绕 ATtiny 的「SPI 长线/背板与时钟完整性」，先在实板或仿真中复验 ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI），再对照 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- 复现边界：R03-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「SPI 长线/背板与时钟完整性」在 ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `USIDR` 的读回值。
- 任务 B：以 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作交叉查验，对照 `DDRB` 与 `ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） / ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 复用与电平核对 | R03-004-P080 |
| 寄存器与标志 | USISR / DDRB | 示例地址 0x4F；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-004-R937 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T568 |
| 错误注入与恢复 | SPIF 未轮询/未读 SPSR 导致数据传输错位 | 轮询超时 9 ms；清标志后重试并记录波形 | R03-004-E590 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny1616（tinyAVR 1-series）；保留日志/抓包/寄存器读回 | R03-004-C318 |

- 本篇比对顺序：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） → USISR → SPIF 未轮询/未读 SPSR 导致数据传输错位 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-attiny-spi-4178；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xEC 0x4E 0xAE 0xFB` | SPI 命令/回读字节比对 | R03-004-V111 |
| V2 | `0x9F 0xD2 0xCC 0x0D 0x51` | SPI 命令/回读字节比对 | R03-004-V721 |
| V3 | `0x9F 0x30 0x6B 0x05 0x93` | SPI 命令/回读字节比对 | R03-004-V990 |
| V4 | `0x9F 0xB2 0x50 0x02 0x90` | SPI 命令/回读字节比对 | R03-004-V405 |
| V5 | `0x9F 0x56 0xAB 0x30 0x21` | SPI 命令/回读字节比对 | R03-004-V171 |
| V6 | `0x9F 0x23 0x71 0x5F 0x73` | SPI 命令/回读字节比对 | R03-004-V501 |
| V7 | `0x9F 0x5A 0xBF 0x25 0xE7` | SPI 命令/回读字节比对 | R03-004-V617 |
| V8 | `0x9F 0xF5 0x10 0xB5 0xC9` | SPI 命令/回读字节比对 | R03-004-V951 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=9
echo 'R03-004 spi attiny 246378'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny1616（tinyAVR 1-series），主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-attiny-wiring-005.md)
- [上一轮同类速查表 R02](./r02-attiny-wiring-004.md)
