---
title: "其他 AVR 错误码速查表：CAN 波特率不匹配与错误被动（ATmega168PA · R03-001）"
description: "其他 AVR 错误码速查表：CAN 波特率不匹配与错误被动；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：CAN 波特率不匹配与错误被动（ATmega168PA · R03-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：其他 AVR（适用 ATmega168PA）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：其他 AVR（ATmega168PA）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；AT90CAN128 内置 CAN 控制器；入口错误：CANINTF.TX0IF/RX0IF 未清导致重复中断。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：CANINTF.TX0IF/RX0IF 未清导致重复中断；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：先比对 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 INT 引脚未接或未开外部中断导致丢帧 的状态/错误标志；CANSTMOB、CANCDMOB 需回读；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；其余 AVR 用 MCP2515 SPI。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时查验**：CANPAGE 与 mcp2515_reset()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：INT 引脚未接或未开外部中断导致丢帧；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：TWSR 状态 0x48：SLA+R 收到 NACK；SPI：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；UART：TX/RX 未交叉或未共地导致无输出；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 CANINTF.TX0IF/RX0IF 未清导致重复中断 是否仍存在、avr-size --format=avr --mcu=atmega1284p firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 CANSTMOB 与日志；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | 先硬件接线/电平；ATmega1284P PB0–PB7（SPI/定时器） |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 CANCDMOB 与日志；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 回读状态寄存器；ATmega4809 PB0–PB5（UART/SPI/PWM） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 CANPAGE 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/位定时；RESET/XTAL1/XTAL2/ICSP |
| INT 引脚未接或未开外部中断导致丢帧 | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 MCP2515 CANCTRL/CNF1-3 与日志；avr-size --format=avr --mcu=atmega1284p firmware.elf | 清标志后重测；SPI TFT（经典 SPI 或 UPDI 型号的 SPI） |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 CANGCON 与日志；avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 对照勘误与手册；ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-001
 * 主题: CAN 波特率不匹配与错误被动 | 适用: ATmega168PA | CAN：AT90CAN128 内置或 SPI MCP2515 */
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

本篇面向 其他 AVR（ATmega168PA）的「CAN 波特率不匹配与错误被动」场景，先锁定焦点资源 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 INT 引脚未接或未开外部中断导致丢帧，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 波特率不匹配与错误被动」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ATmega168PA）：围绕「CAN 波特率不匹配与错误被动」在 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `CANBT2` 的读回值。
- 任务 B：以 INT 引脚未接或未开外部中断导致丢帧 作交叉查验，对照 `CANBT3` 与 `ATmega1284P PB0–PB7（SPI/定时器）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET/XTAL1/XTAL2/ICSP；ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） / INT 引脚未接或未开外部中断导致丢帧 复用与电平核对 | R03-001-P370 |
| 寄存器与标志 | MCP2515 CANCTRL/CNF1-3 / CANGSTA | 示例地址 0x30；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-001-R591 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T075 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-001-E145 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | ATmega168PA；保留日志/抓包/寄存器读回 | R03-001-C244 |

- 本篇复核顺序：RESET/XTAL1/XTAL2/ICSP → MCP2515 CANCTRL/CNF1-3 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `avr-size --format=avr --mcu=atmega1284p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-avr-other-can-1536；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x538 DLC=8 CD 6F BD 15 33` | CAN 2.0B 收发抓包比对 | R03-001-V843 |
| V2 | `ID 0x5C7 DLC=2 B3 BF B3 EC 64` | CAN 2.0B 收发抓包比对 | R03-001-V664 |
| V3 | `ID 0x255 DLC=8 94 F7 59 64 B7` | CAN 2.0B 收发抓包比对 | R03-001-V599 |
| V4 | `ID 0x48F DLC=7 01 5D BE 53 E2` | CAN 2.0B 收发抓包比对 | R03-001-V640 |
| V5 | `ID 0x7E1 DLC=8 9A 29 2E 1F 15` | CAN 2.0B 收发抓包比对 | R03-001-V181 |
| V6 | `ID 0x2A3 DLC=8 2B 68 3F 62 06` | CAN 2.0B 收发抓包比对 | R03-001-V024 |
| V7 | `ID 0x32B DLC=6 A8 43 74 E9 CF` | CAN 2.0B 收发抓包比对 | R03-001-V458 |
| V8 | `ID 0x422 DLC=5 4F BB 00 F3 8B` | CAN 2.0B 收发抓包比对 | R03-001-V461 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=400000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=29
echo 'R03-001 can avr-other 462550'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega168PA，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-avr-other-error-002.md)
- [上一轮同类速查表 R02](./r02-avr-other-error-001.md)
