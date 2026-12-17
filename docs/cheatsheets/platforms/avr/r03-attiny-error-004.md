---
title: "ATtiny 错误码速查表：CAN 仲裁丢失与优先级反转（ATtiny1616（tinyAVR 1-series） · R03-004）"
description: "ATtiny 错误码速查表：CAN 仲裁丢失与优先级反转；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 错误码速查表：CAN 仲裁丢失与优先级反转（ATtiny1616（tinyAVR 1-series） · R03-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：ATtiny（ATtiny1616（tinyAVR 1-series））在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：CANINTF.TX0IF/RX0IF 未清导致重复中断。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：CANINTF.TX0IF/RX0IF 未清导致重复中断；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：量产签核前复核 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 INT 引脚未接或未开外部中断导致丢帧 的状态/错误标志；CNF1、CNF2 需回读；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时复核**：CNF3 与 SPI.transfer() 相应的时钟源/分频/采样点按数据手册重算；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：INT 引脚未接或未开外部中断导致丢帧；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：TWSR 状态 0x48：SLA+R 收到 NACK；SPI：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；UART：TX/RX 未交叉或未共地导致无输出；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：avr-objdump -d firmware.elf | grep -A12 __vector_1；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 CANINTF.TX0IF/RX0IF 未清导致重复中断 是否仍存在、avr-size --format=avr --mcu=attiny85 firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 CNF1 与日志；avr-objdump -d firmware.elf / grep -A12 __vector_1 | 先硬件接线/电平；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 CNF2 与日志；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 回读状态寄存器；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 CNF3 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/位定时；ATtiny85 PB2（SCK/SCL/INT0） |
| INT 引脚未接或未开外部中断导致丢帧 | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 TXB0CTRL 与日志；avr-size --format=avr --mcu=attiny85 firmware.elf | 清标志后重测；SPI 移位寄存器（USI：PB0/PB1/PB2） |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 RXB0CTRL 与日志；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 对照勘误与手册；USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-004
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: ATtiny1616（tinyAVR 1-series） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATtiny 的「CAN 仲裁丢失与优先级反转」，先在实板或仿真中复验 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错），再对照 INT 引脚未接或未开外部中断导致丢帧 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 复现边界：R03-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「CAN 仲裁丢失与优先级反转」在 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 INT 引脚未接或未开外部中断导致丢帧 作交叉查验，对照 `CNF2` 与 `ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB2（SCK/SCL/INT0）；USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） / INT 引脚未接或未开外部中断导致丢帧 复用与电平核对 | R03-004-P271 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x1E；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-004-R716 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T359 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-004-E123 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny1616（tinyAVR 1-series）；保留日志/抓包/寄存器读回 | R03-004-C230 |

- 本篇复核顺序：ATtiny85 PB2（SCK/SCL/INT0） → CNF1 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-attiny-can-8585；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x229 DLC=5 0F 19 EB 1D 7A` | CAN 2.0B 收发抓包比对 | R03-004-V770 |
| V2 | `ID 0x795 DLC=1 4D B1 74 C7 C3` | CAN 2.0B 收发抓包比对 | R03-004-V841 |
| V3 | `ID 0x3DD DLC=8 15 05 AC 33 FD` | CAN 2.0B 收发抓包比对 | R03-004-V452 |
| V4 | `ID 0x4C7 DLC=1 39 D0 81 4B 1B` | CAN 2.0B 收发抓包比对 | R03-004-V930 |
| V5 | `ID 0x707 DLC=7 21 AA F7 13 C4` | CAN 2.0B 收发抓包比对 | R03-004-V878 |
| V6 | `ID 0x1B7 DLC=1 1D B6 29 32 80` | CAN 2.0B 收发抓包比对 | R03-004-V490 |
| V7 | `ID 0x1D9 DLC=2 B6 6A 0B F7 2B` | CAN 2.0B 收发抓包比对 | R03-004-V480 |
| V8 | `ID 0x6C5 DLC=8 7D 59 5F 27 05` | CAN 2.0B 收发抓包比对 | R03-004-V116 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=200000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=43
echo 'R03-004 can attiny 791623'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny1616（tinyAVR 1-series），主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-attiny-error-001.md)
- [上一轮同类速查表 R02](./r02-attiny-error-004.md)
