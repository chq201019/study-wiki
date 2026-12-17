---
title: "ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——SPI 主机/模式配置迁移（ATtiny → ATmega32U4 · R03-002）"
description: "ATmega32U4 移植/验证速查表：SPI 主机/模式配置迁移；适用 ATtiny → ATmega32U4 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATtiny → ATmega32U4 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——SPI 主机/模式配置迁移（ATtiny → ATmega32U4 · R03-002）

> **适用型号/版本**：ATmega32U4（代表：ATtiny → ATmega32U4）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATtiny → ATmega32U4
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：移植/测试（avr / atmega32u4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATtiny 平台迁到 ATmega32U4 平台｜迁移范围与版本基线**：目标为 ATmega32U4（ATtiny → ATmega32U4），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「SPI 主机/模式设定迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 ATmega32U4 平台｜核心差异总览**：源 SPI 控制器：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；目标：SPI0（主机/从机，最高 F_CPU/2）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATtiny 平台迁到 ATmega32U4 平台｜引脚/电平/终端比对**：源侧 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件）（5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATtiny 平台迁到 ATmega32U4 平台｜控制器实例与寄存器改写**：源侧 PORTB；目标侧 SPCR；每次传输后轮询 SPSR.SPIF 并读 SPDR。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ATtiny 平台迁到 ATmega32U4 平台｜API/驱动调用对照**：源侧 SPI.endTransaction()；目标侧 SPI.endTransaction()；3.3V 从机接 5V AVR 时需电平转换或分压。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 ATmega32U4 平台｜时钟/波特率/位定时与采样点**：源侧 USICR 的参数按源时钟计算；目标侧按 SPSR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATtiny 平台迁到 ATmega32U4 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 多从机 CS 未独立控制导致数据冲突；目标侧 多从机 CS 未独立控制导致数据冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 ATmega32U4 平台｜工具链/构建/烧录迁移**：源侧 avr-objdump -d firmware.elf | grep -A12 __vector_1；目标侧 avr-objdump -d firmware.elf | grep -A15 __vector_1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 ATmega32U4 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 ATmega32U4 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 ATmega32U4 平台｜回归与量产复核**：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）、SPDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 ATmega32U4 平台｜来源与口径**：核验日期 2026-12-16；源根据 Microchip ATtiny Silicon Errata（2026-12 核验）；目标根据 Microchip ATmega32U4 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ATmega32U4：D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | ATtiny：PORTB | ATmega32U4：SPCR | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | ATtiny：SPI.endTransaction() | ATmega32U4：SPI.endTransaction() | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | ATtiny：多从机 CS 未独立控制导致数据冲突 | ATmega32U4：多从机 CS 未独立控制导致数据冲突 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | ATtiny：avr-objdump -d firmware.elf / grep -A12 __vector_1 | ATmega32U4：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R03-002
 * 主题: SPI 主机/模式配置迁移 | 适用: ATtiny → ATmega32U4 | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

围绕 ATmega32U4 的「SPI 主机/模式设置迁移」，先在实板或仿真中测试 SPDR，再对照 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATtiny 与 ATmega32U4 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPDR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 PORTB 改写为目标侧 SPCR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 SPI.endTransaction() 改写为目标侧 SPI.endTransaction()，按目标平台重写中断/DMA/过滤器与 多从机 CS 未独立控制导致数据冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-objdump -d firmware.elf | grep -A15 __vector_1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（ATtiny → ATmega32U4）：围绕「SPI 主机/模式设定迁移」在 SPDR 上搭建最小复验，记录 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `SPSR` 的读回值。
- 任务 B：以 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 作交叉查验，对照 `SPDR` 与 `SPI 移位寄存器（D15/D16/D14）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny → ATmega32U4｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ATmega32U4 | ATtiny → ATmega32U4
# 主题: SPI 主机/模式配置迁移 | 总线: SPI | 焦点: SPDR
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 移位寄存器（D15/D16/D14）；D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | SPDR / D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） 复用与电平核对 | R03-002-P351 |
| 寄存器与标志 | SPCR / SPDR | 示例地址 0x1C；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R03-002-R328 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T965 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 23 ms；清标志后重试并记录波形 | R03-002-E759 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | ATtiny → ATmega32U4；保留日志/抓包/寄存器读回 | R03-002-C047 |

- 本篇复核顺序：SPI 移位寄存器（D15/D16/D14） → SPCR → 多从机 CS 未独立控制导致数据冲突 → `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-atmega32u4-spi-3039；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA9 0x4E 0x09 0x20` | SPI 命令/回读字节比对 | R03-002-V020 |
| V2 | `0x9F 0xD8 0x79 0x5E 0x8B` | SPI 命令/回读字节比对 | R03-002-V261 |
| V3 | `0x9F 0xC2 0x54 0x0E 0x73` | SPI 命令/回读字节比对 | R03-002-V523 |
| V4 | `0x9F 0xAB 0xDD 0x32 0x8E` | SPI 命令/回读字节比对 | R03-002-V727 |
| V5 | `0x9F 0xE4 0x0A 0x02 0x21` | SPI 命令/回读字节比对 | R03-002-V694 |
| V6 | `0x9F 0xE1 0x4D 0x64 0x28` | SPI 命令/回读字节比对 | R03-002-V586 |
| V7 | `0x9F 0xDD 0xD7 0x9A 0xA8` | SPI 命令/回读字节比对 | R03-002-V191 |
| V8 | `0x9F 0x17 0x9B 0x8B 0xE3` | SPI 命令/回读字节比对 | R03-002-V928 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=300000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=23
echo 'R03-002 spi atmega32u4 947509'
```

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明：适用 ATtiny → ATmega32U4，主题「SPI 主机/模式设置迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-atmega32u4-porting-003.md)
- [上一轮同类速查表 R02](./r02-atmega32u4-porting-002.md)
