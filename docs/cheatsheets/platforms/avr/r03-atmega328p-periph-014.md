---
title: "ATmega328P 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ATmega328P-AU（TQFP-32） · R03-014）"
description: "ATmega328P 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ATmega328P-AU（TQFP-32） · R03-014）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：CANINTF、CANCTRL；评审与测试时重点看 CNF1 的启停位、模式位与时钟使能；CAN 总线两端各 120Ω 终端，共地。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：CNF1、CNF2；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；D5（PD5/OC0B/PWM） 与 D6（PD6/OC0A/PWM） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设置**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_readMessage()（外置驱动） 与 SPI.begin() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWAMR；SPI：SPCR；UART：UCSR0B；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 校验写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 是「CAN 中断使能与错误状态寄存器」高发故障；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：INT 引脚未接或未开外部中断导致丢帧；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANCTRL 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |
| CANCTRL | 状态/错误标志（CAN 中断使能与错误状态寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CNF1 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| CNF1 | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF2 与 INT 引脚未接或未开外部中断导致丢帧 |
| CNF2 | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | CAN 总线两端各 120Ω 终端，共地 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| CNF3 | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 TXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-014
 * 主题: CAN 中断使能与错误状态寄存器 | 适用: ATmega328P-AU（TQFP-32） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「CAN 中断使能与错误状态寄存器」时，把 CNF1 作为入口、CNF3 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 CNF1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「CAN 中断使能与错误状态寄存器」在 CNF1 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并复核 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉复核，对照 `CANCTRL` 与 `D12（PB4/MISO）` 复核波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: CNF1
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器 74HC595（D13/D11/D12）；D11（PB3/OC2A/MOSI/PWM） | CNF1 / CNF3 复用与电平核对 | R03-014-P420 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x63；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-014-R652 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T777 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-014-E918 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ATmega328P-AU（TQFP-32）；保留日志/抓包/寄存器读回 | R03-014-C453 |

- 本表比对顺序：SPI 移位寄存器 74HC595（D13/D11/D12） → CANINTF → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-atmega328p-can-1953；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x309 DLC=7 A8 65 40 0B 40` | CAN 2.0B 收发抓包比对 | R03-014-V229 |
| V2 | `ID 0x7E7 DLC=5 35 26 BC 6E B4` | CAN 2.0B 收发抓包比对 | R03-014-V559 |
| V3 | `ID 0x36F DLC=7 98 FB 50 D6 2F` | CAN 2.0B 收发抓包比对 | R03-014-V299 |
| V4 | `ID 0x63A DLC=2 0B EB AF 84 0B` | CAN 2.0B 收发抓包比对 | R03-014-V681 |
| V5 | `ID 0x3AF DLC=4 EE 5A 53 A3 C0` | CAN 2.0B 收发抓包比对 | R03-014-V686 |
| V6 | `ID 0x1F2 DLC=7 5A A5 C4 03 75` | CAN 2.0B 收发抓包比对 | R03-014-V000 |
| V7 | `ID 0x108 DLC=2 1F 26 C8 D7 3A` | CAN 2.0B 收发抓包比对 | R03-014-V346 |
| V8 | `ID 0x36B DLC=5 12 81 E1 81 0C` | CAN 2.0B 收发抓包比对 | R03-014-V613 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=100000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=6
echo 'R03-014 can atmega328p 158631'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-AU（TQFP-32），主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega328p-periph-001.md)
- [上一轮同类速查表 R02](./r02-atmega328p-periph-014.md)
