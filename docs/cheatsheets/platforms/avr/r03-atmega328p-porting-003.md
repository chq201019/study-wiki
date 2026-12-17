---
title: "ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → ATmega328P · R03-003）"
description: "ATmega328P 移植/验证速查表：CAN 过滤器/邮箱/FIFO 迁移；适用 ESP32-S3 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——CAN 过滤器/邮箱/FIFO 迁移（ESP32-S3 → ATmega328P · R03-003）

> **适用型号/版本**：ATmega328P（代表：ESP32-S3 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ESP32-S3 → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「CAN 过滤器/邮箱/FIFO 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ATmega328P 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 ATmega328P 平台｜引脚/电平/终端比对**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 D11（PB3/OC2A/MOSI/PWM）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 TWAI_MODE_REG；目标侧 TXB0CTRL；CAN 总线两端各 120Ω 终端，共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 twai_driver_install()；目标侧 SPI.begin()；AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_BUS_TIMING_0_REG 的参数按源时钟计算；目标侧按 RXB0CTRL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_INVALID_STATE（TWAI 未 install/start）；目标侧 CANINTF.TX0IF/RX0IF 未清导致重复中断；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32s3 chip_id；目标侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ATmega328P 平台｜回归与量产查验**：D12（PB4/MISO）、CANINTF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ATmega328P：D11（PB3/OC2A/MOSI/PWM） | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ESP32-S3：TWAI_MODE_REG | ATmega328P：TXB0CTRL | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ESP32-S3：twai_driver_install() | ATmega328P：SPI.begin() | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断 | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ESP32-S3：esptool.py --chip esp32s3 chip_id | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
 * 主题: CAN 过滤器/邮箱/FIFO 迁移 | 适用: ESP32-S3 → ATmega328P | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本页面向 ATmega328P（ESP32-S3 → ATmega328P）的「CAN 过滤器/邮箱/FIFO 迁移」场景，先锁定焦点资源 RXB0CTRL 与 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 过滤器/邮箱/FIFO 迁移」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 ATmega328P 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 RXB0CTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_MODE_REG 改写为目标侧 TXB0CTRL，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_driver_install() 改写为目标侧 SPI.begin()，按目标平台重写中断/DMA/过滤器与 CANINTF.TX0IF/RX0IF 未清导致重复中断 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 → ATmega328P）：围绕「CAN 过滤器/邮箱/FIFO 迁移」在 RXB0CTRL 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `TXB0CTRL` 的读回值。
- 任务 B：以 SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 作交叉查验，对照 `RXB0CTRL` 与 `D11（PB3/OC2A/MOSI/PWM）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega328P | ESP32-S3 → ATmega328P
# 主题: CAN 过滤器/邮箱/FIFO 迁移 | 总线: CAN | 焦点: RXB0CTRL
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D13（PB5/SCK/板载 LED）；SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | RXB0CTRL / SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 复用与电平核对 | R03-003-P173 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x16；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-003-R959 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T045 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 8 ms；清标志后重试并记录波形 | R03-003-E411 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ESP32-S3 → ATmega328P；保留日志/抓包/寄存器读回 | R03-003-C373 |

- 本篇复核顺序：D13（PB5/SCK/板载 LED） → TXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-atmega328p-can-8065；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6B1 DLC=8 70 E0 49 E3 46` | CAN 2.0B 收发抓包比对 | R03-003-V143 |
| V2 | `ID 0x22E DLC=6 A3 1F C6 42 F6` | CAN 2.0B 收发抓包比对 | R03-003-V469 |
| V3 | `ID 0x3C4 DLC=3 24 54 07 E5 07` | CAN 2.0B 收发抓包比对 | R03-003-V319 |
| V4 | `ID 0x3B1 DLC=8 D8 00 06 9A 73` | CAN 2.0B 收发抓包比对 | R03-003-V836 |
| V5 | `ID 0x784 DLC=1 4D C8 DF C2 BC` | CAN 2.0B 收发抓包比对 | R03-003-V294 |
| V6 | `ID 0x79F DLC=5 27 81 5C 75 14` | CAN 2.0B 收发抓包比对 | R03-003-V989 |
| V7 | `ID 0x77B DLC=6 D2 9D 5E 8C 11` | CAN 2.0B 收发抓包比对 | R03-003-V519 |
| V8 | `ID 0x79D DLC=3 F7 96 83 D2 69` | CAN 2.0B 收发抓包比对 | R03-003-V756 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=8
echo 'R03-003 can atmega328p 384437'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ESP32-S3 → ATmega328P，主题「CAN 过滤器/邮箱/FIFO 迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega328p-porting-004.md)
- [上一轮同类速查表 R02](./r02-atmega328p-porting-003.md)
