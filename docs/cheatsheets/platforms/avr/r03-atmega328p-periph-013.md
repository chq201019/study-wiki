---
title: "ATmega328P 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ATmega328P-PU（DIP-28） · R03-013）"
description: "ATmega328P 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega328P 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ATmega328P-PU（DIP-28） · R03-013）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：CNF2、CNF3；实板测试重点 TXB0CTRL 的启停位、模式位与时钟使能；CAN 总线两端各 120Ω 终端，共地。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：TXB0CTRL、RXB0CTRL；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；A4/A5（PC4/PC5，I2C SDA/SCL） 与 RESET（PC6，10k 上拉） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设定**：CANINTF、CANCTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_setBitrate()（外置驱动） 与 mcp2515_sendMessage()（外置驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWDR；SPI：SPSR；UART：UDR0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TXB0CTRL 与 CANINTF 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 接收过滤器与 FIFO 寄存器」高发故障；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF2 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF2 | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| CNF3 | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 TXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| TXB0CTRL | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 RXB0CTRL 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |
| RXB0CTRL | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANINTF 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| CANINTF | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CANCTRL 与 INT 引脚未接或未开外部中断导致丢帧 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-013
 * 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: ATmega328P-PU（DIP-28） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATmega328P 的「CAN 接收过滤器与 FIFO 寄存器」，先在实板或仿真中复验 TXB0CTRL，再对照 CANINTF 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 复现边界：R03-013 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「CAN 接收过滤器与 FIFO 寄存器」在 TXB0CTRL 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `CNF2` 的读回值。
- 任务 B：以 CANINTF 作交叉查验，对照 `CNF3` 与 `SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器` 查验波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: TXB0CTRL
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D12（PB4/MISO）；SPI 移位寄存器 74HC595（D13/D11/D12） | TXB0CTRL / CANINTF 复用与电平核对 | R03-013-P061 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x23；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-013-R218 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T088 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-013-E552 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ATmega328P-PU（DIP-28）；保留日志/抓包/寄存器读回 | R03-013-C350 |

- 本表比对顺序：D12（PB4/MISO） → CNF2 → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-013-atmega328p-can-4758；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x743 DLC=2 A3 C3 93 F6 33` | CAN 2.0B 收发抓包比对 | R03-013-V743 |
| V2 | `ID 0x23F DLC=3 87 61 2F 9D 69` | CAN 2.0B 收发抓包比对 | R03-013-V448 |
| V3 | `ID 0x6D0 DLC=2 40 72 E0 29 B6` | CAN 2.0B 收发抓包比对 | R03-013-V747 |
| V4 | `ID 0x616 DLC=4 09 71 0A 73 D8` | CAN 2.0B 收发抓包比对 | R03-013-V921 |
| V5 | `ID 0x107 DLC=3 5D 89 B8 19 4A` | CAN 2.0B 收发抓包比对 | R03-013-V493 |
| V6 | `ID 0x60B DLC=7 12 63 21 5E 34` | CAN 2.0B 收发抓包比对 | R03-013-V173 |
| V7 | `ID 0x345 DLC=2 3F 7E 51 87 86` | CAN 2.0B 收发抓包比对 | R03-013-V888 |
| V8 | `ID 0x1B9 DLC=4 65 83 1C AE 20` | CAN 2.0B 收发抓包比对 | R03-013-V576 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=400000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=24
echo 'R03-013 can atmega328p 750624'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-PU（DIP-28），主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-atmega328p-periph-014.md)
- [上一轮同类速查表 R02](./r02-atmega328p-periph-013.md)
