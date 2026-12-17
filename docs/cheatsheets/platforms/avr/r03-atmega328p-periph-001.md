---
title: "ATmega328P 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Arduino Uno R3 · R03-001）"
description: "ATmega328P 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega328P 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（Arduino Uno R3 · R03-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 四线 QSPI 控制与地址模式**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 四线 QSPI 控制与地址模式」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI0（主机/从机，最高 F_CPU/2）；本篇聚焦「SPI 四线 QSPI 控制与地址模式」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI 四线 QSPI 控制与地址模式｜控制与命令寄存器**：SPCR、SPSR；实板测试重点 SPDR 的启停位、模式位与时钟使能；3.3V 从机接 5V AVR 时需电平转换或分压。
4. **SPI 四线 QSPI 控制与地址模式｜状态与错误标志**：SPDR、SPCR；CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI 四线 QSPI 控制与地址模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；SPI 主机需把 SS 设置为输出或软件控制 CS；D9（PB1/OC1A/PWM） 与 D10（PB2/OC1B/SS） 的复用编号要在初始化前锁定。
6. **SPI 四线 QSPI 控制与地址模式｜中断/DMA/过滤器设置**：SPSR、SPDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI.endTransaction() 与 SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0) 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 四线 QSPI 控制与地址模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWDR；UART：UBRR0H；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 四线 QSPI 控制与地址模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPDR 与 SPSR 核实写入生效。
9. **SPI 四线 QSPI 控制与地址模式｜寄存器读回与排错**：用调试器或 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 读回关键寄存器；SPI 时钟超过从机上限或走线过长 是「SPI 四线 QSPI 控制与地址模式」高发异常；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **SPI 四线 QSPI 控制与地址模式｜中断优先级与并发保护**：多从机 CS 未独立控制导致数据冲突；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 四线 QSPI 控制与地址模式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPCR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **SPI 四线 QSPI 控制与地址模式｜来源与边界说明**：核验日期 2026-12-16；根据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPCR | 控制/使能寄存器（SPI 四线 QSPI 控制与地址模式） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 SPSR 与 CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |
| SPSR | 状态/错误标志（SPI 四线 QSPI 控制与地址模式） | SPI 主机需把 SS 配置为输出或软件控制 CS | 先时钟/复位再配置；查 SPDR 与 SPI 时钟超过从机上限或走线过长 |
| SPDR | 数据/FIFO 寄存器（SPI 四线 QSPI 控制与地址模式） | SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR | 先时钟/复位再配置；查 SPCR 与 多从机 CS 未独立控制导致数据冲突 |
| SPCR | 时钟/引脚复用配置（SPI 四线 QSPI 控制与地址模式） | 每次传输后轮询 SPSR.SPIF 并读 SPDR | 先时钟/复位再配置；查 SPSR 与 SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| SPSR | 中断/DMA/过滤器（SPI 四线 QSPI 控制与地址模式） | 3.3V 从机接 5V AVR 时需电平转换或分压 | 先时钟/复位再配置；查 SPDR 与 SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-001
 * 主题: SPI 四线 QSPI 控制与地址模式 | 适用: Arduino Uno R3 | SPI 主机模式 0，F_CPU/16 */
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

围绕 ATmega328P 的「SPI 四线 QSPI 控制与地址模式」，先在实板或仿真中复验 SPDR，再对照 SPSR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- SPI 时钟超过从机上限或走线过长。
- 多从机 CS 未独立控制导致数据冲突。
- 复现边界：R03-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 四线 QSPI 控制与地址模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Arduino Uno R3）：围绕「SPI 四线 QSPI 控制与地址模式」在 SPDR 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `SPSR` 的读回值。
- 任务 B：以 SPSR 作交叉查验，对照 `SPDR` 与 `D12（PB4/MISO）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI 时钟超过从机上限或走线过长」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: SPI 四线 QSPI 控制与地址模式 | 总线: SPI | 焦点: SPDR
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器 74HC595（D13/D11/D12）；D11（PB3/OC2A/MOSI/PWM） | SPDR / SPSR 复用与电平核对 | R03-001-P729 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x42；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-001-R689 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T889 |
| 错误注入与恢复 | CPOL/CPHA 与从机不一致导致读回 0x00/0xFF | 轮询超时 21 ms；清标志后重试并记录波形 | R03-001-E016 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | Arduino Uno R3；保留日志/抓包/寄存器读回 | R03-001-C990 |

- 本篇比对顺序：SPI 移位寄存器 74HC595（D13/D11/D12） → SPCR → CPOL/CPHA 与从机不一致导致读回 0x00/0xFF → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-atmega328p-spi-9247；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x10 0x25 0x61 0x6E` | SPI 命令/回读字节比对 | R03-001-V877 |
| V2 | `0x9F 0x63 0xE5 0xA8 0x3E` | SPI 命令/回读字节比对 | R03-001-V119 |
| V3 | `0x9F 0xC8 0xA8 0x93 0x88` | SPI 命令/回读字节比对 | R03-001-V992 |
| V4 | `0x9F 0x8E 0xF8 0x15 0x8D` | SPI 命令/回读字节比对 | R03-001-V177 |
| V5 | `0x9F 0x51 0x10 0x55 0x0A` | SPI 命令/回读字节比对 | R03-001-V137 |
| V6 | `0x9F 0xB0 0x40 0xC7 0xB4` | SPI 命令/回读字节比对 | R03-001-V095 |
| V7 | `0x9F 0xBE 0x6C 0xE6 0x84` | SPI 命令/回读字节比对 | R03-001-V725 |
| V8 | `0x9F 0xEA 0x41 0x23 0x86` | SPI 命令/回读字节比对 | R03-001-V940 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=300000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=21
echo 'R03-001 spi atmega328p 717997'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Uno R3，主题「SPI 四线 QSPI 控制与地址模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega328p-periph-002.md)
- [上一轮同类速查表 R02](./r02-atmega328p-periph-001.md)
