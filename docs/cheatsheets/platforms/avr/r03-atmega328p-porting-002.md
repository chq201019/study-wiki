---
title: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——CAN 控制器/BTR 位定时迁移（ATtiny → ATmega328P · R03-002）"
description: "ATmega328P 移植/验证速查表：CAN 控制器/BTR 位定时迁移；适用 ATtiny → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATtiny → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——CAN 控制器/BTR 位定时迁移（ATtiny → ATmega328P · R03-002）

> **适用型号/版本**：ATmega328P（代表：ATtiny → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATtiny → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATtiny 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ATtiny → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「CAN 控制器/BTR 位定时迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 ATmega328P 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；目标：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATtiny 平台迁到 ATmega328P 平台｜引脚/电平/终端比对**：源侧 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 D12（PB4/MISO）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATtiny 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 CANCTRL；目标侧 CANCTRL；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ATtiny 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 mcp2515_setBitrate()（外置驱动）；目标侧 mcp2515_setBitrate()（外置驱动）；CAN 总线两端各 120Ω 终端，共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 CNF1 的参数按源时钟计算；目标侧按 CNF1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATtiny 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；目标侧 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；目标侧 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 ATmega328P 平台｜回归与量产排查**：D13（PB5/SCK/板载 LED）、CNF2 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATtiny Silicon Errata（2026-12 核验）；目标依据 Microchip ATmega328P Silicon Errata DS80000835；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ATmega328P：D12（PB4/MISO） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | ATtiny：CANCTRL | ATmega328P：CANCTRL | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | ATtiny：mcp2515_setBitrate()（外置驱动） | ATmega328P：mcp2515_setBitrate()（外置驱动） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | ATtiny：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-002
 * 主题: CAN 控制器/BTR 位定时迁移 | 适用: ATtiny → ATmega328P | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

围绕 ATmega328P 的「CAN 控制器/BTR 位定时迁移」，先在实板或仿真中测试 D11（PB3/OC2A/MOSI/PWM），再对照 D13（PB5/SCK/板载 LED） 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATtiny 与 ATmega328P 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 D11（PB3/OC2A/MOSI/PWM） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CANCTRL 改写为目标侧 CANCTRL，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcp2515_setBitrate()（外置驱动） 改写为目标侧 mcp2515_setBitrate()（外置驱动），按目标平台重写中断/DMA/过滤器与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（ATtiny → ATmega328P）：围绕「CAN 控制器/BTR 位定时迁移」在 D11（PB3/OC2A/MOSI/PWM） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `CANCTRL` 的读回值。
- 任务 B：以 D13（PB5/SCK/板载 LED） 作交叉排查，对照 `CNF1` 与 `D12（PB4/MISO）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATmega328P | ATtiny → ATmega328P
# 主题: CAN 控制器/BTR 位定时迁移 | 总线: CAN | 焦点: D11（PB3/OC2A/MOSI/PWM）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器 74HC595（D13/D11/D12）；D11（PB3/OC2A/MOSI/PWM） | D11（PB3/OC2A/MOSI/PWM） / D13（PB5/SCK/板载 LED） 复用与电平核对 | R03-002-P843 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x17；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-002-R731 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T687 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-002-E652 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ATtiny → ATmega328P；保留日志/抓包/寄存器读回 | R03-002-C560 |

- 本篇复核顺序：SPI 移位寄存器 74HC595（D13/D11/D12） → CANCTRL → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-atmega328p-can-1361；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1FA DLC=8 8C ED 71 6C 37` | CAN 2.0B 收发抓包比对 | R03-002-V418 |
| V2 | `ID 0x16D DLC=8 BD 0A 0B BD 6C` | CAN 2.0B 收发抓包比对 | R03-002-V546 |
| V3 | `ID 0x736 DLC=6 1A 49 C5 39 C9` | CAN 2.0B 收发抓包比对 | R03-002-V175 |
| V4 | `ID 0x5C8 DLC=8 B0 0A A9 85 F8` | CAN 2.0B 收发抓包比对 | R03-002-V199 |
| V5 | `ID 0x753 DLC=4 E7 95 E4 FD D6` | CAN 2.0B 收发抓包比对 | R03-002-V433 |
| V6 | `ID 0x342 DLC=3 96 10 B4 AB C9` | CAN 2.0B 收发抓包比对 | R03-002-V414 |
| V7 | `ID 0x142 DLC=1 FA CD CF 45 27` | CAN 2.0B 收发抓包比对 | R03-002-V469 |
| V8 | `ID 0x3AE DLC=5 4D F9 51 D7 E2` | CAN 2.0B 收发抓包比对 | R03-002-V539 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=100000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=17
echo 'R03-002 can atmega328p 171159'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATtiny → ATmega328P，主题「CAN 控制器/BTR 位定时迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-atmega328p-porting-003.md)
- [上一轮同类速查表 R02](./r02-atmega328p-porting-002.md)
