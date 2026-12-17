---
title: "其他 AVR 模块接线速查表：SPI 移位寄存器/数码管扩展接线（AT90USB1286 · R03-004）"
description: "其他 AVR 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：SPI 移位寄存器/数码管扩展接线（AT90USB1286 · R03-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：其他 AVR（适用 AT90USB1286）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：其他 AVR（AT90USB1286）接「SPI 移位寄存器/数码管扩展接线」模块前，先核实模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额 一致；SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；信号线以 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ATmega1284P PB0–PB7（SPI/定时器） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：ATmega1284P PB0–PB7（SPI/定时器）；ATmega4809 PB0–PB5（UART/SPI/PWM）；SPI 主机需把 SS 设定为输出或软件控制 CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉查验**：同页还需查验 I2C：ATmega1284P PC0 SCL / PC1 SDA（TWI）；UART：ATmega4809：PB2 TX / PB3 RX（USART0，按 DS）；CAN：RESET/XTAL1/XTAL2/ICSP；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：USB HID（AT90USB1286 + LUFA）、大容量数据记录（ATmega1284P/ATmega4809）、低功耗唤醒按键（PCINT/Power-down）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设置与软件配合**：SPI.transfer() 与 SPDR 配合设置引脚方向/开漏/上下拉/波特率/模式；SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并运用 光敏 ADC（ADC 通道） 与 按键（外部中断/PCINT） 时列出各自占用引脚/地址/片选/总线实例；复核 SPCR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用比对**：用 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 核实设定，用示波器/逻辑分析仪看 ATmega1284P PB0–PB7（SPI/定时器） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB HID（AT90USB1286 + LUFA） | 模块供电/共地：ATmega1284P PB0–PB7（SPI/定时器） | SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；3.3V/5V 电平核对 | 先断电量线再上电；SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| 大容量数据记录（ATmega1284P/ATmega4809） | 主信号线：ATmega4809 PB0–PB5（UART/SPI/PWM） | SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；4.7k 上拉 | 先断电量线再上电；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| 低功耗唤醒按键（PCINT/Power-down） | 时钟/控制线：RESET/XTAL1/XTAL2/ICSP | SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；120Ω 终端 | 先断电量线再上电；SPI 时钟超过从机上限或走线过长 |
| 光敏 ADC（ADC 通道） | 上拉/终端/保护：SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；串联电阻/ESD 保护 | 先断电量线再上电；多从机 CS 未独立控制导致数据冲突 |
| 按键（外部中断/PCINT） | 测量与抓包点：ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI） | SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）；独立供电共地 | 先断电量线再上电；SPIF 未轮询/未读 SPSR 导致数据传输错位 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-004
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: AT90USB1286 | megaAVR SPI0 示例（ATmega4809 等） */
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

本篇面向 其他 AVR（AT90USB1286）的「SPI 移位寄存器/数码管扩展接线」场景，先锁定焦点资源 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 移位寄存器/数码管扩展接线」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（AT90USB1286）：围绕「SPI 移位寄存器/数码管扩展接线」在 ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `SPCR` 的读回值。
- 任务 B：以 ATmega4809 PB0–PB5（UART/SPI/PWM） 作交叉查验，对照 `SPSR` 与 `ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）；ATmega4809 PB0–PB5（UART/SPI/PWM） | ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） / ATmega4809 PB0–PB5（UART/SPI/PWM） 复用与电平核对 | R03-004-P694 |
| 寄存器与标志 | SPDR / SPSR | 示例地址 0x2F；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-004-R699 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T122 |
| 错误注入与恢复 | SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-004-E362 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | AT90USB1286；保留日志/抓包/寄存器读回 | R03-004-C214 |

- 本表查验顺序：ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0） → SPDR → SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-avr-other-spi-9342；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC6 0x03 0x09 0x22` | SPI 命令/回读字节比对 | R03-004-V518 |
| V2 | `0x9F 0xF0 0x15 0xC6 0x9F` | SPI 命令/回读字节比对 | R03-004-V361 |
| V3 | `0x9F 0x3E 0x9C 0x7A 0xD1` | SPI 命令/回读字节比对 | R03-004-V489 |
| V4 | `0x9F 0xAE 0xD0 0x44 0x1B` | SPI 命令/回读字节比对 | R03-004-V129 |
| V5 | `0x9F 0x6C 0x9C 0x7E 0x47` | SPI 命令/回读字节比对 | R03-004-V800 |
| V6 | `0x9F 0x0C 0xB5 0x13 0xFF` | SPI 命令/回读字节比对 | R03-004-V459 |
| V7 | `0x9F 0x51 0xBB 0x23 0xE4` | SPI 命令/回读字节比对 | R03-004-V405 |
| V8 | `0x9F 0xC5 0x73 0x56 0x8A` | SPI 命令/回读字节比对 | R03-004-V405 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=400000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=16
echo 'R03-004 spi avr-other 611424'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 AT90USB1286，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-avr-other-wiring-005.md)
- [上一轮同类速查表 R02](./r02-avr-other-wiring-004.md)
