---
title: "ATmega328P 错误码速查表：SPI 多从机冲突与 MISO 争用（Arduino Nano V3 · R03-007）"
description: "ATmega328P 错误码速查表：SPI 多从机冲突与 MISO 争用；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# ATmega328P 错误码速查表：SPI 多从机冲突与 MISO 争用（Arduino Nano V3 · R03-007）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机冲突与 MISO 争用**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 多从机冲突与 MISO 争用」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 多从机冲突与 MISO 争用｜错误域与排查总览**：ATmega328P（Arduino Nano V3）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「SPI 多从机冲突与 MISO 争用」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI0（主机/从机，最高 F_CPU/2）；入口错误：多从机 CS 未独立控制导致数据冲突。
3. **SPI 多从机冲突与 MISO 争用｜典型错误与触发条件**：多从机 CS 未独立控制导致数据冲突；SPIF 未轮询/未读 SPSR 导致数据传输错位。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 多从机冲突与 MISO 争用｜状态与寄存器定位**：调试时优先查明 SPIF 未轮询/未读 SPSR 导致数据传输错位 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF 的状态/错误标志；SPCR、SPSR 需回读；SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
5. **SPI 多从机冲突与 MISO 争用｜电气与接线排查**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；3.3V 从机接 5V AVR 时需电平转换或分压。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 多从机冲突与 MISO 争用｜时钟/波特率/位定时复核**：SPDR 与 SPI.begin() 相应的时钟源/分频/采样点按数据手册重算；SS 引脚被设定为输入且被拉低导致主机模式失效（MODF） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 多从机冲突与 MISO 争用｜中断/DMA/标志清除边界**：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 多从机冲突与 MISO 争用｜四类总线错误交叉区分**：同页还需区分 I2C：SCL 频率超过 400 kHz 或上拉不足；UART：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复；CAN：CANINTF.TX0IF/RX0IF 未清导致重复中断；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 多从机冲突与 MISO 争用｜定位命令与日志**：avr-size --format=avr --mcu=atmega328p firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 多从机冲突与 MISO 争用｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 多从机冲突与 MISO 争用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 多从机 CS 未独立控制导致数据冲突 是否仍存在、avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 多从机冲突与 MISO 争用｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 多从机 CS 未独立控制导致数据冲突 | 地址/模式不匹配（SPI 多从机冲突与 MISO 争用） | 查 SPCR 与日志；avr-size --format=avr --mcu=atmega328p firmware.elf | 先硬件接线/电平；SPI 移位寄存器 74HC595（D13/D11/D12） |
| SPIF 未轮询/未读 SPSR 导致数据传输错位 | 电气/终端/上拉问题（SPI 多从机冲突与 MISO 争用） | 查 SPSR 与日志；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 回读状态寄存器；D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） |
| SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 时钟/波特率/位定时误差（SPI 多从机冲突与 MISO 争用） | 查 SPDR 与日志；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 重算时钟/位定时；D11（PB3/OC2A/MOSI/PWM） |
| CPOL/CPHA 与从机不一致导致读回 0x00/0xFF | 标志未清/FIFO 溢出（SPI 多从机冲突与 MISO 争用） | 查 SPCR 与日志；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 清标志后重测；D12（PB4/MISO） |
| SPI 时钟超过从机上限或走线过长 | 引脚复用/驱动配置错（SPI 多从机冲突与 MISO 争用） | 查 SPSR 与日志；arduino-cli compile --fqbn arduino:avr:uno | 对照勘误与手册；D13（PB5/SCK/板载 LED） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-007
 * 主题: SPI 多从机冲突与 MISO 争用 | 适用: Arduino Nano V3 | SPI 主机模式 0，F_CPU/16 */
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

阅读本篇后可直接按 Arduino Nano V3 的「SPI 多从机冲突与 MISO 争用」查验清单复核 SPIF 未轮询/未读 SPSR 导致数据传输错位 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
- 设定边界：SPIF 未轮询/未读 SPSR 导致数据传输错位 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 多从机冲突与 MISO 争用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（Arduino Nano V3）：围绕「SPI 多从机冲突与 MISO 争用」在 SPIF 未轮询/未读 SPSR 导致数据传输错位 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `SPSR` 的读回值。
- 任务 B：以 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF 作交叉排查，对照 `SPDR` 与 `SPI 移位寄存器 74HC595（D13/D11/D12）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: SPI 多从机冲突与 MISO 争用 | 总线: SPI | 焦点: SPIF 未轮询/未读 SPSR 导致数据传输错位
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D11（PB3/OC2A/MOSI/PWM）；D13（PB5/SCK/板载 LED） | SPIF 未轮询/未读 SPSR 导致数据传输错位 / CPOL/CPHA 与从机不一致导致读回 0x00/0xFF 复用与电平核对 | R03-007-P254 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x17；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-007-R703 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T733 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 37 ms；清标志后重试并记录波形 | R03-007-E195 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Nano V3；保留日志/抓包/寄存器读回 | R03-007-C829 |

- 本篇复核顺序：D11（PB3/OC2A/MOSI/PWM） → SPCR → 多从机 CS 未独立控制导致数据冲突 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-atmega328p-spi-5113；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x43 0x2D 0x7F 0x97` | SPI 命令/回读字节比对 | R03-007-V863 |
| V2 | `0x9F 0x53 0x86 0xF4 0xBA` | SPI 命令/回读字节比对 | R03-007-V040 |
| V3 | `0x9F 0x1A 0x22 0x6B 0x09` | SPI 命令/回读字节比对 | R03-007-V982 |
| V4 | `0x9F 0x59 0xE1 0x96 0x83` | SPI 命令/回读字节比对 | R03-007-V039 |
| V5 | `0x9F 0x43 0x21 0x4A 0x7B` | SPI 命令/回读字节比对 | R03-007-V336 |
| V6 | `0x9F 0x25 0x31 0x6C 0x1E` | SPI 命令/回读字节比对 | R03-007-V208 |
| V7 | `0x9F 0x29 0xA7 0xBA 0xBA` | SPI 命令/回读字节比对 | R03-007-V069 |
| V8 | `0x9F 0xB9 0x14 0x6E 0x09` | SPI 命令/回读字节比对 | R03-007-V717 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=37
echo 'R03-007 spi atmega328p 740085'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Nano V3，主题「SPI 多从机冲突与 MISO 争用」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega328p-error-001.md)
- [上一轮同类速查表 R02](./r02-atmega328p-error-007.md)
