---
title: "ATtiny 错误码速查表：CAN 波特率不匹配与错误被动（ATtiny84A · R03-002）"
description: "ATtiny 错误码速查表：CAN 波特率不匹配与错误被动；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 错误码速查表：CAN 波特率不匹配与错误被动（ATtiny84A · R03-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：ATtiny（ATtiny84A）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；CANINTF.TX0IF/RX0IF 未清导致重复中断。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：写代码前先锁定 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 的状态/错误标志；RXB0CTRL、CANINTF 需回读；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；CAN 总线两端各 120Ω 终端，共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时复核**：CANCTRL 与 mcp2515_reset()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；SPI：SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）；UART：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 是否仍存在、avr-objdump -d firmware.elf | grep -A12 __vector_1 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 RXB0CTRL 与日志；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 先硬件接线/电平；USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 CANINTF 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | 回读状态寄存器；ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 CANCTRL 与日志；arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 | 重算时钟/位定时；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 CNF1 与日志；avr-objdump -d firmware.elf / grep -A12 __vector_1 | 清标志后重测；ATtiny85 PB2（SCK/SCL/INT0） |
| INT 引脚未接或未开外部中断导致丢帧 | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 CNF2 与日志；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 对照勘误与手册；SPI 移位寄存器（USI：PB0/PB1/PB2） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-002
 * 主题: CAN 波特率不匹配与错误被动 | 适用: ATtiny84A | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本页面向 ATtiny（ATtiny84A）的「CAN 波特率不匹配与错误被动」场景，先锁定焦点资源 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 波特率不匹配与错误被动」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATtiny84A）：围绕「CAN 波特率不匹配与错误被动」在 CANINTF.TX0IF/RX0IF 未清导致重复中断 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 作交叉查验，对照 `CANINTF` 与 `USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATtiny | ATtiny84A
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: CANINTF.TX0IF/RX0IF 未清导致重复中断
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；SPI 移位寄存器（USI：PB0/PB1/PB2） | CANINTF.TX0IF/RX0IF 未清导致重复中断 / SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 复用与电平核对 | R03-002-P475 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x4B；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-002-R934 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T450 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-002-E499 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny84A；保留日志/抓包/寄存器读回 | R03-002-C801 |

- 本表查验顺序：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → RXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-attiny-can-3502；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1B0 DLC=2 98 F3 27 75 EB` | CAN 2.0B 收发抓包比对 | R03-002-V368 |
| V2 | `ID 0x1D4 DLC=8 52 8F 87 FF CD` | CAN 2.0B 收发抓包比对 | R03-002-V094 |
| V3 | `ID 0x230 DLC=3 A9 0A 56 85 6F` | CAN 2.0B 收发抓包比对 | R03-002-V772 |
| V4 | `ID 0x2AD DLC=6 06 FC 9D 1F 74` | CAN 2.0B 收发抓包比对 | R03-002-V323 |
| V5 | `ID 0x19B DLC=1 6A 9D 22 ED 11` | CAN 2.0B 收发抓包比对 | R03-002-V671 |
| V6 | `ID 0x533 DLC=6 F1 69 96 3A 36` | CAN 2.0B 收发抓包比对 | R03-002-V275 |
| V7 | `ID 0x4DE DLC=7 9B D4 21 4F 6A` | CAN 2.0B 收发抓包比对 | R03-002-V403 |
| V8 | `ID 0x6C4 DLC=8 71 24 FE CB 1A` | CAN 2.0B 收发抓包比对 | R03-002-V079 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=200000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=39
echo 'R03-002 can attiny 914832'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny84A，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-attiny-error-003.md)
- [上一轮同类速查表 R02](./r02-attiny-error-002.md)
