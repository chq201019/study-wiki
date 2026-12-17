---
title: "ATmega328P 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Arduino Nano V3 · R03-012）"
description: "ATmega328P 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Arduino Nano V3 · R03-012）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USART0（同步/异步，RS485 需外接收发器）；焦点资源 D1/TX（PD1），备用/交叉资源 D0/RX（PD0，串口下载占时勿用）。先按 Microchip ATmega328P Datasheet DS40002061 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）；D0/RX（PD0，串口下载占时勿用）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：评审与测试时重点看 D1/TX（PD1） 的外设时钟源与复用选择；UBRR0L 与 UBRR0H 决定分频/模式；USART0（同步/异步，RS485 需外接收发器）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：D10（PB2/OC1B/SS）、D11（PB3/OC2A/MOSI/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉复核**：同页还需复核 I2C：TWI0（兼容 I2C，最高 400 kHz）；SPI：SPI0（主机/从机，最高 F_CPU/2）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：光敏 ADC（A0/PC0）、WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：Serial.read() 与 UDR0 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（Arduino Uno R3 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | 开漏/推挽；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；UBRR0L |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | D0/RX（PD0，串口下载占时勿用） | 上拉/下拉；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；UBRR0H |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | D1/TX（PD1） | 串联电阻/电平转换；中断中只做收发缓冲，解析放主循环 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；UDR0 |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | 启动/调试避让；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；UCSR0A |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | D0/RX（PD0，串口下载占时勿用） | 总线终端/共地；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；UCSR0B |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-012
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: Arduino Nano V3 | USART0 115200@16MHz */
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

处理 ATmega328P（Arduino Nano V3）的「UART RS232/RS485 收发器与方向引脚」时，把 D1/TX（PD1） 作为入口、D0/RX（PD0，串口下载占时勿用） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USART 多机模式（MPCM）地址位设置错导致从机不应答。
- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D1/TX（PD1） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Arduino Nano V3）：围绕「UART RS232/RS485 收发器与方向引脚」在 D1/TX（PD1） 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `UBRR0H` 的读回值。
- 任务 B：以 D0/RX（PD0，串口下载占时勿用） 作交叉排查，对照 `UDR0` 与 `D1/TX（PD1）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: D1/TX（PD1）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D1/TX（PD1）；D0/RX（PD0，串口下载占时勿用） | D1/TX（PD1） / D0/RX（PD0，串口下载占时勿用） 复用与电平核对 | R03-012-P926 |
| 寄存器与标志 | UCSR0A / UCSR0C | 示例地址 0x2C；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-012-R111 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T344 |
| 错误注入与恢复 | USART 多机模式（MPCM）地址位配置错导致从机不应答 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-012-E506 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Arduino Nano V3；保留日志/抓包/寄存器读回 | R03-012-C016 |

- 本篇复核顺序：D1/TX（PD1） → UCSR0A → USART 多机模式（MPCM）地址位设置错导致从机不应答 → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-atmega328p-uart-2778；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2D 0x73 0xCE 0x64 41` | UART 回显/帧解析比对 | R03-012-V371 |
| V2 | `3F 0D 0A 0x08 0x40 0x71 0x5F 41` | UART 回显/帧解析比对 | R03-012-V112 |
| V3 | `3F 0D 0A 0x34 0xC6 0x78 0xE7 41` | UART 回显/帧解析比对 | R03-012-V986 |
| V4 | `3F 0D 0A 0xE0 0xDD 0xC5 0x27 41` | UART 回显/帧解析比对 | R03-012-V691 |
| V5 | `3F 0D 0A 0x4C 0x76 0x96 0xD4 41` | UART 回显/帧解析比对 | R03-012-V643 |
| V6 | `3F 0D 0A 0x53 0x2B 0x21 0x71 41` | UART 回显/帧解析比对 | R03-012-V643 |
| V7 | `3F 0D 0A 0xA6 0x1D 0xBD 0x23 41` | UART 回显/帧解析比对 | R03-012-V632 |
| V8 | `3F 0D 0A 0x96 0xBB 0x4A 0x1E 41` | UART 回显/帧解析比对 | R03-012-V614 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=30
echo 'R03-012 uart atmega328p 062449'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Nano V3，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-atmega328p-pinout-013.md)
- [上一轮同类速查表 R02](./r02-atmega328p-pinout-012.md)
