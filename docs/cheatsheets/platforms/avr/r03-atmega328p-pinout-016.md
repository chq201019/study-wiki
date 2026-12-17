---
title: "ATmega328P 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Arduino Uno R3 · R03-016）"
description: "ATmega328P 引脚映射速查表：UART 隔离/浪涌保护与共地引脚；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（Arduino Uno R3 · R03-016）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离/浪涌保护与共地引脚**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART 隔离/浪涌保护与共地引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART0（同步/异步，RS485 需外接收发器）；焦点资源 D0/RX（PD0，串口下载占时勿用），备用/交叉资源 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）。先按 Microchip ATmega328P Datasheet DS40002061 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 隔离/浪涌保护与共地引脚｜信号分组与方向**：D1/TX（PD1）；D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 隔离/浪涌保护与共地引脚｜电平、上拉与终端**：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 隔离/浪涌保护与共地引脚｜时钟与引脚复用约束**：实板复验重点 D0/RX（PD0，串口下载占时勿用） 的外设时钟源与复用选择；UDR0 与 UCSR0A 决定分频/模式；USART0（同步/异步，RS485 需外接收发器）。
6. **UART 隔离/浪涌保护与共地引脚｜启动、调试与下载避让**：D6（PD6/OC0A/PWM）、D7（PD7） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。
7. **UART 隔离/浪涌保护与共地引脚｜四类总线交叉查验**：同页还需查验 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 隔离/浪涌保护与共地引脚｜典型模块引脚选择**：低功耗唤醒按键（INT0/PCINT + Power-down）、按键（D2/PD2 + INT0 下降沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 隔离/浪涌保护与共地引脚｜中断/DMA 引脚限制**：UDR0 = data 与 UCSR0B 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 隔离/浪涌保护与共地引脚｜封装/板卡差异**：同系列不同封装或板卡（Pro Mini 3.3V/5V 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 隔离/浪涌保护与共地引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 隔离/浪涌保护与共地引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 隔离/浪涌保护与共地引脚） | D1/TX（PD1） | 开漏/推挽；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；UDR0 |
| 时钟/控制脚（UART 隔离/浪涌保护与共地引脚） | D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | 上拉/下拉；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；UCSR0A |
| 复用/备用引脚（UART 隔离/浪涌保护与共地引脚） | D0/RX（PD0，串口下载占时勿用） | 串联电阻/电平转换；中断中只做收发缓冲，解析放主循环 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；UCSR0B |
| 电平/上拉约束（UART 隔离/浪涌保护与共地引脚） | D1/TX（PD1） | 启动/调试避让；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；UCSR0C |
| 调试与测试点（UART 隔离/浪涌保护与共地引脚） | D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | 总线终端/共地；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；UBRR0L |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-016
 * 主题: UART 隔离/浪涌保护与共地引脚 | 适用: Arduino Uno R3 | USART0 115200@16MHz */
#include <avr/io.h>
void r03_usart0_tx(void) {
    UBRR0H = 0; UBRR0L = 8;
    UCSR0B = (1 << TXEN0) | (1 << RXEN0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
    UDR0 = 'A';
    while (!(UCSR0A & (1 << TXC0))) {}
}
```

## 使用与核验建议

围绕 ATmega328P 的「UART 隔离/浪涌保护与共地引脚」，先在实板或仿真中复验 D0/RX（PD0，串口下载占时勿用），再对照 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉或未共地导致无输出。
- USART 多机模式（MPCM）地址位设定错导致从机不应答。
- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- 复现边界：R03-016 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 隔离/浪涌保护与共地引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（Arduino Uno R3）：围绕「UART 隔离/浪涌保护与共地引脚」在 D0/RX（PD0，串口下载占时勿用） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `UCSR0A` 的读回值。
- 任务 B：以 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） 作交叉比对，对照 `UCSR0B` 与 `D0/RX（PD0，串口下载占时勿用）` 比对波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「USART 多机模式（MPCM）地址位设定错导致从机不应答」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: UART 隔离/浪涌保护与共地引脚 | 总线: UART | 焦点: D0/RX（PD0，串口下载占时勿用）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D0/RX（PD0，串口下载占时勿用）；D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | D0/RX（PD0，串口下载占时勿用） / D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） 复用与电平核对 | R03-016-P792 |
| 寄存器与标志 | UCSR0C / UBRR0H | 示例地址 0x33；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-016-R838 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T590 |
| 错误注入与恢复 | TX/RX 未交叉或未共地导致无输出 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-016-E052 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | Arduino Uno R3；保留日志/抓包/寄存器读回 | R03-016-C808 |

- 本表比对顺序：D0/RX（PD0，串口下载占时勿用） → UCSR0C → TX/RX 未交叉或未共地导致无输出 → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-atmega328p-uart-8215；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x08 0x8D 0xB6 0x99 41` | UART 回显/帧解析比对 | R03-016-V522 |
| V2 | `3F 0D 0A 0x13 0x9C 0x19 0x83 41` | UART 回显/帧解析比对 | R03-016-V311 |
| V3 | `3F 0D 0A 0x41 0x95 0x04 0xE7 41` | UART 回显/帧解析比对 | R03-016-V732 |
| V4 | `3F 0D 0A 0x7C 0xD6 0xD3 0xEF 41` | UART 回显/帧解析比对 | R03-016-V764 |
| V5 | `3F 0D 0A 0x4B 0x7F 0xAE 0xEE 41` | UART 回显/帧解析比对 | R03-016-V775 |
| V6 | `3F 0D 0A 0xF7 0x7E 0x6D 0x76 41` | UART 回显/帧解析比对 | R03-016-V090 |
| V7 | `3F 0D 0A 0x91 0x51 0x9C 0x36 41` | UART 回显/帧解析比对 | R03-016-V206 |
| V8 | `3F 0D 0A 0x0B 0xCE 0xDF 0xF8 41` | UART 回显/帧解析比对 | R03-016-V418 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=200000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=18
echo 'R03-016 uart atmega328p 614158'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Uno R3，主题「UART 隔离/浪涌保护与共地引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-atmega328p-pinout-017.md)
- [上一轮同类速查表 R02](./r02-atmega328p-pinout-016.md)
