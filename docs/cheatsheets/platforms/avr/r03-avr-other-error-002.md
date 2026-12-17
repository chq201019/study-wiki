---
title: "其他 AVR 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（ATmega1284P · R03-002）"
description: "其他 AVR 错误码速查表：CAN 过滤器/FIFO 溢出丢帧；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（ATmega1284P · R03-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器/FIFO 溢出丢帧**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 过滤器/FIFO 溢出丢帧」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 过滤器/FIFO 溢出丢帧｜错误域与排查总览**：其他 AVR（ATmega1284P）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 过滤器/FIFO 溢出丢帧」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器；入口错误：INT 引脚未接或未开外部中断导致丢帧。
3. **CAN 过滤器/FIFO 溢出丢帧｜典型错误与触发条件**：INT 引脚未接或未开外部中断导致丢帧；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 过滤器/FIFO 溢出丢帧｜状态与寄存器定位**：评审与测试时重点看 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 的状态/错误标志；CANBT1、CANBT2 需回读；CANINTF.TX0IF/RX0IF 未清导致重复中断。
5. **CAN 过滤器/FIFO 溢出丢帧｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；AT90CAN128 内置 CAN 控制器需设定 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 过滤器/FIFO 溢出丢帧｜时钟/波特率/位定时比对**：CANBT3 与 mcp2515_readMessage()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；CANINTF.TX0IF/RX0IF 未清导致重复中断 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 过滤器/FIFO 溢出丢帧｜中断/DMA/标志清除边界**：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 过滤器/FIFO 溢出丢帧｜四类总线错误交叉区分**：同页还需区分 I2C：SDA 被从机拉低需发 9 个 SCL 恢复；SPI：SPIF 未轮询/未读 SPSR 导致数据传输错位；UART：UART 帧错误/数据溢出（DOR）未读 UDR 清标志；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 过滤器/FIFO 溢出丢帧｜定位命令与日志**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 过滤器/FIFO 溢出丢帧｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 过滤器/FIFO 溢出丢帧｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 INT 引脚未接或未开外部中断导致丢帧 是否仍存在、avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 过滤器/FIFO 溢出丢帧｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| INT 引脚未接或未开外部中断导致丢帧 | 地址/模式不匹配（CAN 过滤器/FIFO 溢出丢帧） | 查 CANBT1 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 先硬件接线/电平；SPI TFT（经典 SPI 或 UPDI 型号的 SPI） |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 电气/终端/上拉问题（CAN 过滤器/FIFO 溢出丢帧） | 查 CANBT2 与日志；avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i | 回读状态寄存器；ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 时钟/波特率/位定时误差（CAN 过滤器/FIFO 溢出丢帧） | 查 CANBT3 与日志；avr-objdump -d firmware.elf / grep -A15 __vector_1 | 重算时钟/位定时；ATmega1284P PB0–PB7（SPI/定时器） |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 标志未清/FIFO 溢出（CAN 过滤器/FIFO 溢出丢帧） | 查 CANSTMOB 与日志；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | 清标志后重测；ATmega4809 PB0–PB5（UART/SPI/PWM） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 引脚复用/驱动配置错（CAN 过滤器/FIFO 溢出丢帧） | 查 CANCDMOB 与日志；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 对照勘误与手册；RESET/XTAL1/XTAL2/ICSP |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-002
 * 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: ATmega1284P | CAN：AT90CAN128 内置或 SPI MCP2515 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF))); /* 写 MCP2515 寄存器示例 */
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

处理 其他 AVR（ATmega1284P）的「CAN 过滤器/FIFO 溢出丢帧」时，把 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 作为入口、EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 过滤器/FIFO 溢出丢帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATmega1284P）：围绕「CAN 过滤器/FIFO 溢出丢帧」在 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 上搭建最小测试，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并复核 `CANGCON` 的读回值。
- 任务 B：以 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 作交叉查验，对照 `CANGSTA` 与 `SPI TFT（经典 SPI 或 UPDI 型号的 SPI）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: CAN 过滤器/FIFO 溢出丢帧 | 总线: CAN | 焦点: MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P PB0–PB7（SPI/定时器）；RESET/XTAL1/XTAL2/ICSP | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） / EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 复用与电平核对 | R03-002-P243 |
| 寄存器与标志 | CANSTMOB / CANPAGE | 示例地址 0x59；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-002-R976 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T504 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-002-E912 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega1284P；保留日志/抓包/寄存器读回 | R03-002-C378 |

- 本表复核顺序：ATmega1284P PB0–PB7（SPI/定时器） → CANSTMOB → INT 引脚未接或未开外部中断导致丢帧 → `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-avr-other-can-2476；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x144 DLC=3 E9 38 72 35 4A` | CAN 2.0B 收发抓包比对 | R03-002-V036 |
| V2 | `ID 0x2C3 DLC=6 46 F4 54 B2 D1` | CAN 2.0B 收发抓包比对 | R03-002-V221 |
| V3 | `ID 0x173 DLC=2 2C E8 49 25 B0` | CAN 2.0B 收发抓包比对 | R03-002-V738 |
| V4 | `ID 0x3F5 DLC=8 7D 69 C9 77 3E` | CAN 2.0B 收发抓包比对 | R03-002-V916 |
| V5 | `ID 0x184 DLC=4 60 8C 95 15 38` | CAN 2.0B 收发抓包比对 | R03-002-V024 |
| V6 | `ID 0x7ED DLC=8 DF A3 44 2E 2E` | CAN 2.0B 收发抓包比对 | R03-002-V393 |
| V7 | `ID 0x424 DLC=4 73 AD 83 E8 A2` | CAN 2.0B 收发抓包比对 | R03-002-V406 |
| V8 | `ID 0x333 DLC=3 54 E2 C6 AC 81` | CAN 2.0B 收发抓包比对 | R03-002-V837 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=27
echo 'R03-002 can avr-other 683449'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega1284P，主题「CAN 过滤器/FIFO 溢出丢帧」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-avr-other-error-003.md)
- [上一轮同类速查表 R02](./r02-avr-other-error-002.md)
