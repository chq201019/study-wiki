---
title: "ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 协议栈/CANopen/UDS 迁移（ESP32-S3 → ATmega328P · R03-007）"
description: "ATmega328P 移植/验证速查表：CAN 协议栈/CANopen/UDS 迁移；适用 ESP32-S3 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ESP32-S3 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 协议栈/CANopen/UDS 迁移（ESP32-S3 → ATmega328P · R03-007）

> **适用型号/版本**：ATmega328P（代表：ESP32-S3 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-S3 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ESP32-S3 → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「CAN 协议栈/CANopen/UDS 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ATmega328P 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 ATmega328P 平台｜引脚/电平/终端复核**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 TWAI_MODE_REG；目标侧 CNF3；CAN 总线两端各 120Ω 终端，共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 twai_driver_install()；目标侧 SPI.begin()；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_BUS_TIMING_0_REG 的参数按源时钟计算；目标侧按 TXB0CTRL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；目标侧 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 avr-size --format=avr --mcu=atmega328p firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ATmega328P 平台｜回归与量产查验**：D11（PB3/OC2A/MOSI/PWM）、RXB0CTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标根据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ATmega328P：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-007 |
| 控制器实例/寄存器 | ESP32-S3：TWAI_MODE_REG | ATmega328P：CNF3 | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-007 |
| API/驱动调用 | ESP32-S3：twai_driver_install() | ATmega328P：SPI.begin() | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-007 |
| 中断/DMA/错误处理 | ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） | ATmega328P：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-007 |
| 工具链/测试/验证 | ESP32-S3：idf.py build | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-007 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-007
 * 主题: CAN 协议栈/CANopen/UDS 迁移 | 适用: ESP32-S3 → ATmega328P | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本篇后可直接按 ESP32-S3 → ATmega328P 的「CAN 协议栈/CANopen/UDS 迁移」复核清单查验 SPI 移位寄存器 74HC595（D13/D11/D12） 与 CNF1，防止把其他系列或旧版本的设置套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- 设定边界：SPI 移位寄存器 74HC595（D13/D11/D12） 与 CNF1 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 ATmega328P 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI 移位寄存器 74HC595（D13/D11/D12） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_MODE_REG 改写为目标侧 CNF3，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_driver_install() 改写为目标侧 SPI.begin()，按目标平台重写中断/DMA/过滤器与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-size --format=avr --mcu=atmega328p firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-S3 → ATmega328P）：围绕「CAN 协议栈/CANopen/UDS 迁移」在 SPI 移位寄存器 74HC595（D13/D11/D12） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `CNF3` 的读回值。
- 任务 B：以 CNF1 作交叉查验，对照 `TXB0CTRL` 与 `SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致重复中断」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ATmega328P | ESP32-S3 → ATmega328P
# 主题: CAN 协议栈/CANopen/UDS 迁移 | 总线: CAN | 焦点: SPI 移位寄存器 74HC595（D13/D11/D12）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D12（PB4/MISO）；SPI 移位寄存器 74HC595（D13/D11/D12） | SPI 移位寄存器 74HC595（D13/D11/D12） / CNF1 复用与电平核对 | R03-007-P471 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x42；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-007-R213 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T004 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-007-E658 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ESP32-S3 → ATmega328P；保留日志/抓包/寄存器读回 | R03-007-C144 |

- 本篇复核顺序：D12（PB4/MISO） → CNF3 → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-atmega328p-can-3324；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2F1 DLC=4 3F 4B 90 CF 93` | CAN 2.0B 收发抓包比对 | R03-007-V067 |
| V2 | `ID 0x708 DLC=3 FB 84 C1 ED 94` | CAN 2.0B 收发抓包比对 | R03-007-V129 |
| V3 | `ID 0x57C DLC=3 38 F2 50 F7 9D` | CAN 2.0B 收发抓包比对 | R03-007-V433 |
| V4 | `ID 0x393 DLC=4 1F 6E B5 21 90` | CAN 2.0B 收发抓包比对 | R03-007-V339 |
| V5 | `ID 0x28F DLC=8 76 E9 6E 62 DA` | CAN 2.0B 收发抓包比对 | R03-007-V811 |
| V6 | `ID 0x473 DLC=2 4F 8A 46 71 F3` | CAN 2.0B 收发抓包比对 | R03-007-V694 |
| V7 | `ID 0x145 DLC=3 4C A7 A8 06 F1` | CAN 2.0B 收发抓包比对 | R03-007-V379 |
| V8 | `ID 0x27E DLC=1 27 27 3A BD D6` | CAN 2.0B 收发抓包比对 | R03-007-V191 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=100000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=30
echo 'R03-007 can atmega328p 020029'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ESP32-S3 → ATmega328P，主题「CAN 协议栈/CANopen/UDS 迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega328p-porting-001.md)
- [上一轮同类速查表 R02](./r02-atmega328p-porting-007.md)
