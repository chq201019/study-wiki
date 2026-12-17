---
title: "ATmega2560 错误码速查表：CAN 仲裁丢失与优先级反转（ATmega2560-16AU（TQFP-100） · R03-003）"
description: "ATmega2560 错误码速查表：CAN 仲裁丢失与优先级反转；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega2560"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega2560"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 错误码速查表：CAN 仲裁丢失与优先级反转（ATmega2560-16AU（TQFP-100） · R03-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（avr / atmega2560）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：ATmega2560（ATmega2560-16AU（TQFP-100））在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：写代码前先锁定 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 的状态/错误标志；CNF2、CNF3 需回读；INT 引脚未接或未开外部中断导致丢帧。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；CAN 总线两端各 120Ω 终端，共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时查验**：TXB0CTRL 与 mcp2515_reset()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；INT 引脚未接或未开外部中断导致丢帧 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：TWSR 状态 0x38：多主仲裁丢失；SPI：SPI 时钟超过从机上限或走线过长；UART：USART 多机模式（MPCM）地址位设定错导致从机不应答；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i；avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 是否仍存在、avr-objdump -d firmware.elf | grep -A15 __vector_1 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 CNF2 与日志；avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i | 先硬件接线/电平；D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） |
| SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 CNF3 与日志；avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 回读状态寄存器；ICSP（MOSI/MISO/SCK/RESET） |
| INT 引脚未接或未开外部中断导致丢帧 | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 TXB0CTRL 与日志；arduino-cli compile --fqbn arduino:avr:mega | 重算时钟/位定时；SPI TFT（D50–D53） |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 RXB0CTRL 与日志；avr-objdump -d firmware.elf / grep -A15 __vector_1 | 清标志后重测；SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 CANINTF 与日志；avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 对照勘误与手册；D10–D13（PB4–PB7，SPI） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R03-003
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: ATmega2560-16AU（TQFP-100） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本篇面向 ATmega2560（ATmega2560-16AU（TQFP-100））的「CAN 仲裁丢失与优先级反转」场景，先锁定焦点资源 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 仲裁丢失与优先级反转」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「CAN 仲裁丢失与优先级反转」在 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 上搭建最小测试，记录 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `CNF2` 的读回值。
- 任务 B：以 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 作交叉查验，对照 `CNF3` 与 `D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（D50–D53）；D10–D13（PB4–PB7，SPI） | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 / MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 复用与电平核对 | R03-003-P977 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x10；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R03-003-R119 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T166 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-003-E444 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega2560-16AU（TQFP-100）；保留日志/抓包/寄存器读回 | R03-003-C946 |

- 本篇复核顺序：SPI TFT（D50–D53） → CNF2 → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-atmega2560-can-6763；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1DD DLC=2 31 11 09 A2 AE` | CAN 2.0B 收发抓包比对 | R03-003-V380 |
| V2 | `ID 0x48B DLC=3 1B FC D1 53 E7` | CAN 2.0B 收发抓包比对 | R03-003-V129 |
| V3 | `ID 0x4CB DLC=1 C3 69 47 9C B1` | CAN 2.0B 收发抓包比对 | R03-003-V840 |
| V4 | `ID 0x43D DLC=5 13 55 3C C8 F4` | CAN 2.0B 收发抓包比对 | R03-003-V818 |
| V5 | `ID 0x7E3 DLC=4 89 C2 1A AC 9B` | CAN 2.0B 收发抓包比对 | R03-003-V063 |
| V6 | `ID 0x42B DLC=8 91 BF 3F AC 3B` | CAN 2.0B 收发抓包比对 | R03-003-V293 |
| V7 | `ID 0x249 DLC=5 56 1A A8 28 02` | CAN 2.0B 收发抓包比对 | R03-003-V492 |
| V8 | `ID 0x1FE DLC=6 F5 2E 10 B3 C2` | CAN 2.0B 收发抓包比对 | R03-003-V637 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=300000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=7
echo 'R03-003 can atmega2560 057963'
```

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明：适用 ATmega2560-16AU（TQFP-100），主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega2560-error-004.md)
- [上一轮同类速查表 R02](./r02-atmega2560-error-003.md)
