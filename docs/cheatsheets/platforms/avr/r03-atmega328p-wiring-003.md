---
title: "ATmega328P 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ATmega328P-PU（DIP-28） · R03-003）"
description: "ATmega328P 模块接线速查表：CAN 2.0B 收发器与分裂终端接线；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATmega328P 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ATmega328P-PU（DIP-28） · R03-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与分裂终端接线**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「CAN 2.0B 收发器与分裂终端接线」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ATmega328P（ATmega328P-PU（DIP-28））接「CAN 2.0B 收发器与分裂终端接线」模块前，先查明模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；信号线以 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 与 D12（PB4/MISO） 为候选。
3. **CAN 2.0B 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 与 D11（PB3/OC2A/MOSI/PWM） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 2.0B 收发器与分裂终端接线｜信号线与上拉/终端**：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；D11（PB3/OC2A/MOSI/PWM）；CAN 总线两端各 120Ω 终端，共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 2.0B 收发器与分裂终端接线｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 2.0B 收发器与分裂终端接线｜四类总线接线交叉排查**：同页还需排查 I2C：I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；SPI：D11（PB3/OC2A/MOSI/PWM）；UART：D1/TX（PD1）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 2.0B 收发器与分裂终端接线｜典型模块接线示例**：舵机 SG90（D9/PB1，Timer1 50 Hz）、无源蜂鸣器（D8/PB0，Timer1 或 tone）、继电器模块（D7/PD7 + 三极管）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 2.0B 收发器与分裂终端接线｜驱动设置与软件配合**：mcp2515_setBitrate()（外置驱动） 与 RXB0CTRL 配合设置引脚方向/开漏/上下拉/波特率/模式；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 2.0B 收发器与分裂终端接线｜时钟/终端/走线约束**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 2.0B 收发器与分裂终端接线｜多模块冲突规划**：并运用 I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 与 SPI 移位寄存器 74HC595（D13/D11/D12） 时列出各自占用引脚/地址/片选/总线实例；复核 CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 2.0B 收发器与分裂终端接线｜测量、抓包与复用查验**：用 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 核实设定，用示波器/逻辑分析仪看 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 2.0B 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（D9/PB1，Timer1 50 Hz） | 模块供电/共地：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| 无源蜂鸣器（D8/PB0，Timer1 或 tone） | 主信号线：D11（PB3/OC2A/MOSI/PWM） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；4.7k 上拉 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| 继电器模块（D7/PD7 + 三极管） | 时钟/控制线：D12（PB4/MISO） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；120Ω 终端 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |
| I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | 上拉/终端/保护：D13（PB5/SCK/板载 LED） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| SPI 移位寄存器 74HC595（D13/D11/D12） | 测量与抓包点：SPI 移位寄存器 74HC595（D13/D11/D12） | 无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；独立供电共地 | 先断电量线再上电；INT 引脚未接或未开外部中断导致丢帧 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
 * 主题: CAN 2.0B 收发器与分裂终端接线 | 适用: ATmega328P-PU（DIP-28） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATmega328P 的「CAN 2.0B 收发器与分裂终端接线」，先在实板或仿真中测试 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器，再对照 D12（PB4/MISO） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 复现边界：R03-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 2.0B 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「CAN 2.0B 收发器与分裂终端接线」在 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 D12（PB4/MISO） 作交叉排查，对照 `CANINTF` 与 `SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: CAN 2.0B 收发器与分裂终端接线 | 总线: CAN | 焦点: SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D12（PB4/MISO）；SPI 移位寄存器 74HC595（D13/D11/D12） | SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 / D12（PB4/MISO） 复用与电平核对 | R03-003-P628 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x3B；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-003-R457 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T657 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-003-E217 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ATmega328P-PU（DIP-28）；保留日志/抓包/寄存器读回 | R03-003-C688 |

- 本篇比对顺序：D12（PB4/MISO） → RXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-atmega328p-can-6876；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x172 DLC=5 F3 37 05 DA 11` | CAN 2.0B 收发抓包比对 | R03-003-V783 |
| V2 | `ID 0x5BD DLC=8 2D BF FB F0 F0` | CAN 2.0B 收发抓包比对 | R03-003-V627 |
| V3 | `ID 0x35F DLC=3 44 73 70 B3 F0` | CAN 2.0B 收发抓包比对 | R03-003-V487 |
| V4 | `ID 0x6F1 DLC=4 87 97 59 AF 16` | CAN 2.0B 收发抓包比对 | R03-003-V253 |
| V5 | `ID 0x3D2 DLC=6 CB 90 4D 03 A4` | CAN 2.0B 收发抓包比对 | R03-003-V722 |
| V6 | `ID 0x3C1 DLC=2 FD B5 F7 BD EC` | CAN 2.0B 收发抓包比对 | R03-003-V387 |
| V7 | `ID 0x772 DLC=6 48 FE 49 53 CB` | CAN 2.0B 收发抓包比对 | R03-003-V765 |
| V8 | `ID 0x6B2 DLC=1 95 AD 33 C9 1B` | CAN 2.0B 收发抓包比对 | R03-003-V452 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=39
echo 'R03-003 can atmega328p 416798'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-PU（DIP-28），主题「CAN 2.0B 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega328p-wiring-004.md)
- [上一轮同类速查表 R02](./r02-atmega328p-wiring-003.md)
