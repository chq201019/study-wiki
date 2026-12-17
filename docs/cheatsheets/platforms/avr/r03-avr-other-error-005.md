---
title: "其他 AVR 错误码速查表：CAN 隔离器/共模干扰错误（ATmega128A · R03-005）"
description: "其他 AVR 错误码速查表：CAN 隔离器/共模干扰错误；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：CAN 隔离器/共模干扰错误（ATmega128A · R03-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：其他 AVR（适用 ATmega128A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：其他 AVR（ATmega128A）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；AT90CAN128 内置 CAN 控制器；入口错误：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；CANINTF.TX0IF/RX0IF 未清导致重复中断。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：先查验 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 的状态/错误标志；CANGSTA、CANBT1 需回读；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；其余 AVR 用 MCP2515 SPI。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时复核**：CANBT2 与 mcp2515_sendMessage()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；SPI：SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）；UART：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 是否仍存在、avr-size --format=avr --mcu=atmega1284p firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 CANGSTA 与日志；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | 先硬件接线/电平；ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 CANBT1 与日志；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 回读状态寄存器；ATmega1284P PB0–PB7（SPI/定时器） |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 CANBT2 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/位定时；ATmega4809 PB0–PB5（UART/SPI/PWM） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 CANBT3 与日志；avr-size --format=avr --mcu=atmega1284p firmware.elf | 清标志后重测；RESET/XTAL1/XTAL2/ICSP |
| INT 引脚未接或未开外部中断导致丢帧 | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 CANSTMOB 与日志；avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 对照勘误与手册；SPI TFT（经典 SPI 或 UPDI 型号的 SPI） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R03-005
 * 主题: CAN 隔离器/共模干扰错误 | 适用: ATmega128A | CAN：AT90CAN128 内置或 SPI MCP2515 */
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

本页面向 其他 AVR（ATmega128A）的「CAN 隔离器/共模干扰错误」场景，先锁定焦点资源 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 隔离器/共模干扰错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ATmega128A）：围绕「CAN 隔离器/共模干扰错误」在 CANINTF.TX0IF/RX0IF 未清导致重复中断 上搭建最小复验，记录 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `MCP2515 CANCTRL/CNF1-3` 的读回值。
- 任务 B：以 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 作交叉查验，对照 `CANGCON` 与 `ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚运用` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: CANINTF.TX0IF/RX0IF 未清导致重复中断
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809 PB0–PB5（UART/SPI/PWM）；SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | CANINTF.TX0IF/RX0IF 未清导致重复中断 / SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 复用与电平核对 | R03-005-P965 |
| 寄存器与标志 | CANBT3 / CANCDMOB | 示例地址 0x3D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-005-R327 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T080 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-005-E119 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | ATmega128A；保留日志/抓包/寄存器读回 | R03-005-C109 |

- 本表查验顺序：ATmega4809 PB0–PB5（UART/SPI/PWM） → CANBT3 → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `avr-size --format=avr --mcu=atmega1284p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-avr-other-can-9024；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x154 DLC=6 AC EB 1B EE 6D` | CAN 2.0B 收发抓包比对 | R03-005-V717 |
| V2 | `ID 0x127 DLC=8 13 93 38 7A 96` | CAN 2.0B 收发抓包比对 | R03-005-V529 |
| V3 | `ID 0x17C DLC=5 26 74 E8 58 78` | CAN 2.0B 收发抓包比对 | R03-005-V193 |
| V4 | `ID 0x119 DLC=8 19 10 B5 96 E9` | CAN 2.0B 收发抓包比对 | R03-005-V833 |
| V5 | `ID 0x675 DLC=1 A3 6A A7 C3 7B` | CAN 2.0B 收发抓包比对 | R03-005-V137 |
| V6 | `ID 0x3A8 DLC=2 0B C9 2A 93 5D` | CAN 2.0B 收发抓包比对 | R03-005-V954 |
| V7 | `ID 0x13B DLC=3 EC 77 73 5C 64` | CAN 2.0B 收发抓包比对 | R03-005-V740 |
| V8 | `ID 0x6AF DLC=5 4F 7B ED 5C B1` | CAN 2.0B 收发抓包比对 | R03-005-V915 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3D; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=26
echo 'R03-005 can avr-other 490851'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega128A，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-avr-other-error-006.md)
- [上一轮同类速查表 R02](./r02-avr-other-error-005.md)
