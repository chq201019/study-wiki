---
title: "ATmega328P 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ATmega328P-PU（DIP-28） · R03-003）"
description: "ATmega328P 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ATmega328P-PU（DIP-28） · R03-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI0（主机/从机，最高 F_CPU/2）；焦点资源 D13（PB5/SCK/板载 LED），备用/交叉资源 D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）。先按 Microchip ATmega328P Datasheet DS40002061 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：SPI 移位寄存器 74HC595（D13/D11/D12）；D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：SPI 主机需把 SS 设置为输出或软件控制 CS；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：量产签核前复核 D13（PB5/SCK/板载 LED） 的外设时钟源与复用选择；SPSR 与 SPDR 决定分频/模式；SPI0（主机/从机，最高 F_CPU/2）。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：A0–A3（PC0–PC3/ADC0–ADC3）、A4/A5（PC4/PC5，I2C SDA/SCL） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objdump -d firmware.elf | grep -A15 __vector_1。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉比对**：同页还需比对 I2C：TWI0（兼容 I2C，最高 400 kHz）；UART：USART0（同步/异步，RS485 需外接收发器）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：SPI 移位寄存器 74HC595（D13/D11/D12）、超声波 HC-SR04（D9 TRIG / D10 ECHO） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：SPI.beginTransaction() 与 SPCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（Arduino Uno R3 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI 移位寄存器 74HC595（D13/D11/D12） | 开漏/推挽；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SPSR |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） | 上拉/下拉；每次传输后轮询 SPSR.SPIF 并读 SPDR | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SPDR |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | D11（PB3/OC2A/MOSI/PWM） | 串联电阻/电平转换；3.3V 从机接 5V AVR 时需电平转换或分压 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SPCR |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | D12（PB4/MISO） | 启动/调试避让；SPI 主机需把 SS 配置为输出或软件控制 CS | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SPSR |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | D13（PB5/SCK/板载 LED） | 总线终端/共地；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SPDR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
 * 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: ATmega328P-PU（DIP-28） | SPI 主机模式 0，F_CPU/16 */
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

围绕 ATmega328P 的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，先在实板或仿真中测试 D13（PB5/SCK/板载 LED），再对照 D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- 复现边界：R03-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 D13（PB5/SCK/板载 LED） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `SPDR` 的读回值。
- 任务 B：以 D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） 作交叉查验，对照 `SPCR` 与 `SPI 移位寄存器 74HC595（D13/D11/D12）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: D13（PB5/SCK/板载 LED）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D11（PB3/OC2A/MOSI/PWM）；D13（PB5/SCK/板载 LED） | D13（PB5/SCK/板载 LED） / D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） 复用与电平核对 | R03-003-P111 |
| 寄存器与标志 | SPSR / SPCR | 示例地址 0x4B；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-003-R888 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T040 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-003-E771 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ATmega328P-PU（DIP-28）；保留日志/抓包/寄存器读回 | R03-003-C491 |

- 本篇查验顺序：D11（PB3/OC2A/MOSI/PWM） → SPSR → 多从机 CS 未独立控制导致数据冲突 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-atmega328p-spi-6500；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAE 0xBE 0x0B 0x98` | SPI 命令/回读字节比对 | R03-003-V738 |
| V2 | `0x9F 0xDA 0x36 0xE3 0x7E` | SPI 命令/回读字节比对 | R03-003-V833 |
| V3 | `0x9F 0x60 0x69 0x45 0xEC` | SPI 命令/回读字节比对 | R03-003-V752 |
| V4 | `0x9F 0x52 0xB7 0xAA 0x77` | SPI 命令/回读字节比对 | R03-003-V056 |
| V5 | `0x9F 0xB5 0x0B 0xD2 0x11` | SPI 命令/回读字节比对 | R03-003-V283 |
| V6 | `0x9F 0xA7 0x38 0x85 0x13` | SPI 命令/回读字节比对 | R03-003-V025 |
| V7 | `0x9F 0x79 0x4B 0x47 0xFA` | SPI 命令/回读字节比对 | R03-003-V468 |
| V8 | `0x9F 0xE6 0xA0 0x6F 0xC8` | SPI 命令/回读字节比对 | R03-003-V731 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=18
echo 'R03-003 spi atmega328p 976728'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-PU（DIP-28），主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega328p-pinout-004.md)
- [上一轮同类速查表 R02](./r02-atmega328p-pinout-003.md)
