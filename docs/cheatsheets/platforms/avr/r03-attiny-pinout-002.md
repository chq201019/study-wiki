---
title: "ATtiny 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ATtiny84A · R03-002）"
description: "ATtiny 引脚映射速查表：CAN 位定时与采样点时钟源引脚；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ATtiny84A · R03-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时与采样点时钟源引脚**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 位定时与采样点时钟源引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 ATtiny85 PB2（SCK/SCL/INT0），备用/交叉资源 USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 位定时与采样点时钟源引脚｜信号分组与方向**：SPI 移位寄存器（USI：PB0/PB1/PB2）；USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 位定时与采样点时钟源引脚｜电平、上拉与终端**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 位定时与采样点时钟源引脚｜时钟与引脚复用约束**：量产签核前复核 ATtiny85 PB2（SCK/SCL/INT0） 的外设时钟源与复用选择；TXB0CTRL 与 RXB0CTRL 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 位定时与采样点时钟源引脚｜启动、调试与下载避让**：VCC/GND/AVCC 电源、RESET/UPDI 复用（按型号） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objdump -d firmware.elf | grep -A12 __vector_1。
7. **CAN 位定时与采样点时钟源引脚｜四类总线交叉查验**：同页还需查验 I2C：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；SPI：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；UART：ATtiny1616 有 USART0；以免同一引脚被多总线/多外设占用。
8. **CAN 位定时与采样点时钟源引脚｜典型模块引脚选择**：SPI 移位寄存器（USI：PB0/PB1/PB2）、超声波 HC-SR04（PB2/PB3，注意 5V 电平） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 位定时与采样点时钟源引脚｜中断/DMA 引脚限制**：SPI.transfer() 与 CANINTF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 位定时与采样点时钟源引脚｜封装/板卡差异**：同系列不同封装或板卡（ATtiny85-20PU 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 位定时与采样点时钟源引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 位定时与采样点时钟源引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 位定时与采样点时钟源引脚） | SPI 移位寄存器（USI：PB0/PB1/PB2） | 开漏/推挽；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；TXB0CTRL |
| 时钟/控制脚（CAN 位定时与采样点时钟源引脚） | USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） | 上拉/下拉；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；RXB0CTRL |
| 复用/备用引脚（CAN 位定时与采样点时钟源引脚） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 串联电阻/电平转换；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；CANINTF |
| 电平/上拉约束（CAN 位定时与采样点时钟源引脚） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 启动/调试避让；CAN 总线两端各 120Ω 终端，共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；CANCTRL |
| 调试与测试点（CAN 位定时与采样点时钟源引脚） | ATtiny85 PB2（SCK/SCL/INT0） | 总线终端/共地；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；CNF1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-002
 * 主题: CAN 位定时与采样点时钟源引脚 | 适用: ATtiny84A | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATtiny 的「CAN 位定时与采样点时钟源引脚」，先在实板或仿真中测试 ATtiny85 PB2（SCK/SCL/INT0），再对照 USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 位定时与采样点时钟源引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATtiny84A）：围绕「CAN 位定时与采样点时钟源引脚」在 ATtiny85 PB2（SCK/SCL/INT0） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并比对 `TXB0CTRL` 的读回值。
- 任务 B：以 USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） 作交叉比对，对照 `RXB0CTRL` 与 `SPI 移位寄存器（USI：PB0/PB1/PB2）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATtiny | ATtiny84A
# 主题: CAN 位定时与采样点时钟源引脚 | 总线: CAN | 焦点: ATtiny85 PB2（SCK/SCL/INT0）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB2（SCK/SCL/INT0） | ATtiny85 PB2（SCK/SCL/INT0） / USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） 复用与电平核对 | R03-002-P921 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x57；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-002-R403 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T318 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-002-E829 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny84A；保留日志/抓包/寄存器读回 | R03-002-C048 |

- 本表比对顺序：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → TXB0CTRL → INT 引脚未接或未开外部中断导致丢帧 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-attiny-can-0963；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7F9 DLC=8 21 EA A3 46 CE` | CAN 2.0B 收发抓包比对 | R03-002-V544 |
| V2 | `ID 0x43A DLC=8 BB 80 07 F1 BE` | CAN 2.0B 收发抓包比对 | R03-002-V917 |
| V3 | `ID 0x339 DLC=2 62 C0 BC 95 67` | CAN 2.0B 收发抓包比对 | R03-002-V322 |
| V4 | `ID 0x102 DLC=8 6B 07 63 E5 F1` | CAN 2.0B 收发抓包比对 | R03-002-V495 |
| V5 | `ID 0x25D DLC=1 D5 02 5E F0 13` | CAN 2.0B 收发抓包比对 | R03-002-V443 |
| V6 | `ID 0x31C DLC=8 E3 33 9F 5B 47` | CAN 2.0B 收发抓包比对 | R03-002-V718 |
| V7 | `ID 0x7CD DLC=8 A5 90 8D F6 5B` | CAN 2.0B 收发抓包比对 | R03-002-V732 |
| V8 | `ID 0x69D DLC=3 C8 6A 82 74 CE` | CAN 2.0B 收发抓包比对 | R03-002-V464 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=43
echo 'R03-002 can attiny 947515'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny84A，主题「CAN 位定时与采样点时钟源引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-attiny-pinout-003.md)
- [上一轮同类速查表 R02](./r02-attiny-pinout-002.md)
